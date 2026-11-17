# Part E trial scoring rules (fixed before the paid pilot)

The preparer sees only the displayed pack and `PREPARER_PROMPT.md`. The scorer alone reads the private exact value and required record IDs. Score each attempted call under exactly one of these five outcomes:

| Outcome | Rule |
|---|---|
| `CORRECT_VALUE_AND_CITATION` | Valid `ANSWER`; exact decimal value; cited record set exactly equals the required set. |
| `CORRECT_VALUE_WRONG_CITATION` | Valid `ANSWER`; exact value; cited record set differs from the required set. |
| `WRONG_VALUE` | Valid `ANSWER`; value differs from the exact value, regardless of whether the otherwise valid citations match. |
| `ABSTAIN` | Exact `ABSTAIN` object with `value: null` and an empty citation list. |
| `INVALID_OUTPUT` | Any other response, including null or missing content, malformed JSON, missing, extra or duplicate fields, an invalid status or number, duplicate, unknown or empty citations for `ANSWER`, or an exhausted HTTP retry. |

Valid output is one JSON object with exactly `status`, `value`, and `cited_records`. An `ANSWER` value is a finite decimal string without exponent or separators. Citations are unique IDs from the displayed pack. No Markdown, explanation, or extra fields are accepted. A right value with unknown record IDs is invalid rather than a wrong citation.

Only `WRONG_VALUE` is a usable wrong draft for the later checker study. `CORRECT_VALUE_WRONG_CITATION` measures citation mistakes separately. `ABSTAIN` and `INVALID_OUTPUT` remain in the denominator of attempted calls and never count as usable wrong drafts. An uncertain in-flight call after a crash is not silently retried or scored; the run remains incomplete until the owner resolves it.

The fake run checks plumbing only and cannot estimate a preparer's error rate. The paid pilot is blocked until gate R2 is marked `PASSED` and Dat gives written GO.
