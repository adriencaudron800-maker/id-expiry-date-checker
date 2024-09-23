# ID document expiry and validity checker

Is this document expired, and does it have enough validity left? The date rules behind a document check, in one small function.

Most onboarding flows reject expired IDs, and travel flows add a rule like six months of validity left. The arithmetic is simple but it gets repeated, with off-by-one mistakes, in every project. It is also a cheap forensic signal: an expiry before the issue date, or a validity span no authority issues, means the dates were misread or edited.

## Usage

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd id-expiry-date-checker
python -m unittest discover -s tests
```

## Example

```python
from doc_dates import check_document_dates

result = check_document_dates('2019-05-20', '2029-05-19', '2026-12-18')
print(result)
```

Result:

```json
{
  "expired": false,
  "days_left": 883,
  "months_left": 29,
  "meets_min_validity": true,
  "issues": [],
  "ok": true
}
```

Or from the command line:

```bash
python -m doc_dates '2019-05-20' '2029-05-19' '2026-12-18'
```

## What it does

- Takes issue, expiry and today as ISO dates, so no time zone surprises.
- Returns whether the document is expired, the number of days left and the whole months left.
- Compares the months left with the minimum validity you ask for (6 by default).
- Flags an expiry before issue, an issue date in the future and a validity span longer than the maximum you allow (15 years by default).

## Caveats

- The sensible validity span depends on the document and the country, so the 15 year default is only a guard against nonsense.
- A passing result does not say the document is genuine.

## Tests

There are no test dependencies. Run `python -m unittest discover -s tests`; the cases are data in `tests/cases.json`, so adding one is a few lines of JSON.

## Next step

To read the dates straight off the document instead of asking people to type them, FaceOnLive's ID document recognition SDK extracts them from the ID image.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
