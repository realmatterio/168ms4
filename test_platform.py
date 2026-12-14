"""Offline synthetic ROM-read generator and descriptive CSV analyzer."""

import argparse
import csv
import json
import math
import random
import re
import sys
from collections import defaultdict
from pathlib import Path


FIELDS = ("origin", "run_id", "sample_id", "cell_id", "bias_v", "read_index", "bit")
SIMULATED_BIASES = (0.80, 0.85, 0.90)


def positive_int(value):
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a positive integer") from exc
    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def simulate(output, seed, samples, cells, reads):
    """Write fabricated-in-software data, never hardware measurements."""
    rng = random.Random(seed)
    with output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        for sample in range(samples):
            for cell in range(cells):
                threshold = rng.gauss(0.85, 0.025)
                for bias in SIMULATED_BIASES:
                    for read_index in range(reads):
                        bit = int(bias > threshold + rng.gauss(0.0, 0.006))
                        writer.writerow({
                            "origin": "simulated",
                            "run_id": f"synthetic-seed-{seed}",
                            "sample_id": f"sim-{sample:03d}",
                            "cell_id": f"cell-{cell:04d}",
                            "bias_v": f"{bias:.2f}",
                            "read_index": read_index,
                            "bit": bit,
                        })


def load_observations(path):
    groups = defaultdict(lambda: defaultdict(list))
    seen = set()
    origins_by_run = {}
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        header = reader.fieldnames
        if header is None or len(header) != len(FIELDS) or set(header) != set(FIELDS):
            raise ValueError(f"CSV header must contain exactly: {', '.join(FIELDS)}")
        for row in reader:
            line = reader.line_num
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"line {line}: incorrect number of fields")
            for name in ("origin", "run_id", "sample_id", "cell_id"):
                if not row[name] or row[name] != row[name].strip():
                    raise ValueError(f"line {line}: {name} must be nonempty without surrounding whitespace")
            origin = row["origin"]
            if origin not in ("simulated", "measured"):
                raise ValueError(f"line {line}: origin must be simulated or measured")
            run = row["run_id"]
            if run in origins_by_run and origins_by_run[run] != origin:
                raise ValueError(f"line {line}: a run cannot mix measured and simulated origins")
            origins_by_run[run] = origin
            try:
                bias = float(row["bias_v"])
            except ValueError as exc:
                raise ValueError(f"line {line}: bias_v must be a finite number") from exc
            if not math.isfinite(bias):
                raise ValueError(f"line {line}: bias_v must be a finite number")
            if not re.fullmatch(r"[0-9]+", row["read_index"]):
                raise ValueError(f"line {line}: read_index must be a nonnegative integer")
            read_index = int(row["read_index"])
            if row["bit"] not in ("0", "1"):
                raise ValueError(f"line {line}: bit must be 0 or 1")
            group = (origin, run, row["sample_id"], bias)
            identity = (group, row["cell_id"], read_index)
            if identity in seen:
                raise ValueError(f"line {line}: duplicate observation")
            seen.add(identity)
            groups[group][row["cell_id"]].append((read_index, int(row["bit"])))
    if not seen:
        raise ValueError("CSV contains no observations")
    return groups


def summarize(groups):
    results = []
    for (origin, run, sample, bias), cells in sorted(groups.items()):
        first_ones = 0
        comparisons = 0
        mismatches = 0
        observations = 0
        for reads in cells.values():
            reads.sort()
            first = reads[0][1]
            first_ones += first
            observations += len(reads)
            comparisons += len(reads) - 1
            mismatches += sum(bit != first for _, bit in reads[1:])
        fraction = first_ones / len(cells)
        results.append({
            "origin": origin,
            "run_id": run,
            "sample_id": sample,
            "bias_v": bias,
            "cell_count": len(cells),
            "observation_count": observations,
            "first_read_one_fraction": fraction,
            "marginal_bias_bits_descriptive_only": -math.log2(max(fraction, 1 - fraction)),
            "repeat_comparison_count": comparisons,
            "repeat_mismatch_count": mismatches,
            "repeat_mismatch_fraction": mismatches / comparisons if comparisons else None,
        })
    return {
        "schema_version": 1,
        "interpretation": (
            "Descriptive statistics only; origin is supplied by the input. "
            "Not a security, entropy-source, NIST, or pass/fail assessment."
        ),
        "groups": results,
    }


def make_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    simulation = commands.add_parser("simulate", help="generate explicitly simulated data")
    simulation.add_argument("--output", type=Path, required=True)
    simulation.add_argument("--seed", type=int, default=42)
    simulation.add_argument("--samples", type=positive_int, default=2)
    simulation.add_argument("--cells", type=positive_int, default=16)
    simulation.add_argument("--reads", type=positive_int, default=4)
    analysis = commands.add_parser("analyze", help="summarize an existing observations CSV")
    analysis.add_argument("--input", type=Path, required=True)
    analysis.add_argument("--output", type=Path, required=True)
    return parser


def main(argv=None):
    args = make_parser().parse_args(argv)
    try:
        if args.command == "simulate":
            simulate(args.output, args.seed, args.samples, args.cells, args.reads)
            print(f"SIMULATED data written to {args.output}")
        else:
            result = summarize(load_observations(args.input))
            with args.output.open("x", encoding="utf-8", newline="\n") as stream:
                json.dump(result, stream, indent=2, allow_nan=False)
                stream.write("\n")
            print(f"Descriptive analysis written to {args.output}; no pass/fail decision.")
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
