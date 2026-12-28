# convertor.py / sfranks / 28 décembre 2026
import sys
import argparse
from tokenizer import tokenize
from helper import *

# argument parser
def build_parser():
    parser = argparse.ArgumentParser(description="Autom to Powershell")
    parser.add_argument("path", type=str, help="Path to the Autom file")
    parser.add_argument("-s", "--skip-warnings", action="store_true", help="Skip compiler warning")
    return parser

def check_flags(args):
    if args.skip_warnings:
        warning("Warnings are turned off.")
    else:
        info("Warnings are turned on.")

def main(argv = None):
    args = build_parser().parse_args(argv)
    check_flags(args)
    print("Path: ", args.path)
    print("")

    with open(args.path, "r") as file:
        code = file.read()
        info("File content: ")
        print(code)
        tokens = tokenize(code)
    info("Tokens:")
    print(tokens)
    return 0

if __name__ == "__main__":
    sys.exit(main())