"""Command line entry point: python -m doc_dates ..."""
import argparse
import json
import sys

from . import check_document_dates


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="doc-dates", description='ID document expiry and validity checker')
    parser.add_argument('issue')
    parser.add_argument('expiry')
    parser.add_argument('today')
    args = parser.parse_args(argv)

    result = check_document_dates(_text(args.issue), _text(args.expiry), _text(args.today))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
