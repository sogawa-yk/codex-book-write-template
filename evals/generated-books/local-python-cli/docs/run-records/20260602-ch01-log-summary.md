# Run Record: Chapter 01 Log Summary CLI

## Summary

- Date: 2026-06-02
- Timezone: Asia/Tokyo
- Chapter: ch01
- Topic: Python log summary CLI
- Environment: local-python
- Runtime target: local shell
- Result: pass

## Inputs

- Sample code path: `sample-code/ch01/log_summary.py`
- Input data: `sample-code/ch01/access.log`
- Chapter spec: `docs/chapter-specs/ch01-spec.md`
- Related manuscript path: `manuscript/ch01/ch01.md`

## Tool Versions

```text
Python 3.14.2
```

## Commands Executed

```text
python3 -m py_compile sample-code/ch01/log_summary.py
python3 sample-code/ch01/log_summary.py sample-code/ch01/access.log --status 500
```

## Results Used In Manuscript

```text
/api/orders	2
/api/users	1
```

The output proves that the `--status 500` filter counted two `/api/orders` lines and one `/api/users` line.

## Evidence Scope

- `python3 -m py_compile` proves the Python file is syntactically valid for Python 3.14.2.
- The runtime command proves the CLI behavior for the provided `access.log` input and the `--status 500` argument.
- This run does not prove behavior for every possible log format or Python version.

## Screenshots And Logs

- Screenshot: none
- Log: command output above

## Failures And Retries

- Failure: none
- Retry result: not needed

## Cleanup

No external resources were created.

- Cleanup result: not applicable
- Remaining resources: none

## Redaction Notes

- Redacted values: none
- Identifier policy: local-only sample
