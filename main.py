#!/usr/bin/env python3
import argparse
import logging
import fitparse
from typing import Any
import json
import datetime

FIT_EPOCH = datetime.datetime(1989, 12, 31, tzinfo=datetime.timezone.utc)


def to_fit_timestamp(val: Any) -> int | None:
    """Convert datetime → FIT epoch seconds, otherwise pass through."""
    if isinstance(val, datetime.datetime):
        return int(
            (val.replace(tzinfo=datetime.timezone.utc) - FIT_EPOCH).total_seconds()
        )
    return val


def main(args: argparse.Namespace) -> None:
    logging.info("Opening FIT file: %s", args.input)
    fitfile = fitparse.FitFile(args.input)

    previous_values: dict[str, Any] = {}
    records = []

    for record in fitfile.get_messages("record"):
        rec = {}

        for field in record:
            val = field.value

            # Convert timestamp → seconds since FIT epoch (field number 253)
            if field.name == "timestamp":
                rec["timestamp"] = to_fit_timestamp(val)
                previous_values["timestamp"] = rec["timestamp"]
                continue

            # Generic handling for other fields
            if val is not None:
                previous_values[field.name] = val
                rec[field.name] = val
            elif args.interpolate and field.name in previous_values:
                rec[field.name] = previous_values[field.name]
            else:
                rec[field.name] = None

        # Ensure all required fields exist
        for k in (
            "timestamp",
            "distance",
            "enhanced_altitude",
            "enhanced_speed",
            "gps_accuracy",
            "heart_rate",
            "position_lat",
            "position_long",
            "power",
            "speed",
        ):
            rec.setdefault(k, 0)

        records.append(rec)

    with open(args.output, "w") as f:
        json.dump(records, f, indent=2)

    logging.info("Wrote %d records to %s", len(records), args.output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert FIT -> JSON with correct timestamps."
    )
    parser.add_argument("input", help="Input FIT")
    parser.add_argument("output", help="Output JSON")
    parser.add_argument("--interpolate", action="store_true")
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    level = logging.DEBUG if args.debug else logging.INFO
    logging.basicConfig(level=level, format="%(message)s")

    main(args)
