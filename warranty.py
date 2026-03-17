#!/usr/bin/env python3
"""
warranty-checker

Fetch and normalize warranty data for hardware assets.
"""
import argparse
import sys
import json
import csv
from pathlib import Path

from lib.collector import collect_warranty_data
from lib.parser import normalize_warranty_data, format_output


def main():
    parser = argparse.ArgumentParser(
        description="Fetch warranty data for hardware assets"
    )
    
    # Input options
    parser.add_argument(
        "--serial",
        help="Single serial number to look up"
    )
    parser.add_argument(
        "--input",
        help="CSV file with asset list (columns: serial, hostname, asset_id)"
    )
    
    # Output options
    parser.add_argument(
        "--output",
        help="Write results to file instead of stdout"
    )
    parser.add_argument(
        "--format",
        choices=["json", "csv"],
        default="json",
        help="Output format (default: json)"
    )
    
    # Data source
    parser.add_argument(
        "--source",
        default="built-in",
        help="Data source to query (default: built-in)"
    )
    
    args = parser.parse_args()
    
    # Determine input
    assets = []
    if args.serial:
        assets = [{"serial": args.serial}]
    elif args.input:
        with open(args.input, "r") as f:
            reader = csv.DictReader(f)
            assets = list(reader)
    else:
        parser.print_help()
        sys.exit(1)
    
    # Collect warranty data
    results = []
    for asset in assets:
        raw_data = collect_warranty_data(asset, source=args.source)
        normalized = normalize_warranty_data(raw_data, asset)
        results.append(normalized)
    
    # Format output
    output = format_output(results, args.format)
    
    # Write output
    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Results written to {args.output}")
        print(f"({len(results)} assets)")
    else:
        print(output)


if __name__ == "__main__":
    main()
