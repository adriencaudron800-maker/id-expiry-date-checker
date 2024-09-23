import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from doc_dates import check_document_dates

result = check_document_dates('2019-05-20', '2029-05-19', '2026-12-18')
print(result)
