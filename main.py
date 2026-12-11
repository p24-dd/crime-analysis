"""Command-line entry point.

Examples:
    python main.py --generate-data          # create data/crime_data.csv
    python main.py                          # analyse default dataset
    python main.py -i mydata.json -o results
"""

import argparse
import logging
import sys

from crime_analysis.config import DEFAULT_INPUT, DEFAULT_OUTPUT_DIR
from crime_analysis.data_generator import generate_crime_data, save_dataset
from crime_analysis.data_loader import DataLoadError
from crime_analysis.pipeline import run_pipeline


def parse_args(argv=None):
    """Parse command-line arguments."""
    p = argparse.ArgumentParser(description="Crime and Public Safety Data Analysis System")
    p.add_argument("-i", "--input", default=str(DEFAULT_INPUT), help="input CSV/JSON file")
    p.add_argument("-o", "--output", default=str(DEFAULT_OUTPUT_DIR), help="output directory")
    p.add_argument("--generate-data", action="store_true",
                   help="generate the simulated dataset at --input before analysing")
    p.add_argument("-n", "--records", type=int, default=1200,
                   help="records to generate with --generate-data (default 1200)")
    return p.parse_args(argv)


def main(argv=None) -> int:
    """Run the application. Returns a process exit code."""
    args = parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    try:
        if args.generate_data:
            path = save_dataset(generate_crime_data(args.records), args.input)
            logging.info("Simulated dataset written to %s", path)
        result = run_pipeline(args.input, args.output)
    except DataLoadError as exc:
        logging.error("%s", exc)
        return 1

    rep = result["cleaning_report"]
    print(f"\nDone. {rep['rows_raw']} raw -> {rep['rows_clean']} clean records "
          f"({rep['duplicates_removed']} duplicates removed).")
    print(f"Report : {result['report_path']}")
    print(f"Charts : {len(result['charts'])} saved in {args.output}/charts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
