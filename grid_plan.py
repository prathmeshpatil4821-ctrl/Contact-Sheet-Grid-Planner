import argparse
import csv
import sys


def main():
    parser = argparse.ArgumentParser(description="Assign filenames to grid cells.")
    parser.add_argument("columns", type=int)
    parser.add_argument("names", nargs="*")
    args = parser.parse_args()
    if not 1 <= args.columns <= 100:
        parser.error("columns must be 1-100")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["filename", "row", "column"])
    for index, name in enumerate(args.names):
        row, column = divmod(index, args.columns)
        writer.writerow([name, row + 1, column + 1])


if __name__ == "__main__":
    main()
