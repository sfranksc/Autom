# convertor.py / sfranks / 28 décembre 2026
import sys
import argparse

def error(msg):
    print(f"\033[41;97m ERROR \033[0m {msg}")

def warning(msg):
    print(f"\033[43;30m WARNING \033[0m {msg}")

def info(msg):
    print(f"\033[44;97m INFO \033[0m {msg}")

def build_parser():
    parser = argparse.ArgumentParser(description="Autom to Powershell")
    parser.add_argument("path", type=str, help="Path to the Autom file")
    parser.add_argument("-s", "--skip-warnings", action="store_true", help="Skip compiler warning")
    return parser

def check_flags(args):
    if args.skip_warnings:
        warning("Compiler warnings are turned off.")
    else:
        info("Compiler warnings are turned on.")

def main(argv = None):
    args = build_parser().parse_args(argv)
    check_flags(args)

    print("Path: ", args.path)
    return 0

if __name__ == "__main__":
    sys.exit(main())