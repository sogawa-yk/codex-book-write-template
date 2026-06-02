# Verification Environments

## Environment: local-python

- Purpose: Python CLI examples for chapter 1.
- Runtime target: local shell.
- Required CLI/tools: `python3`.
- Static verification commands: `python3 -m py_compile sample-code/ch01/log_summary.py`.
- Runtime verification commands: `python3 sample-code/ch01/log_summary.py sample-code/ch01/access.log --status 500`.
- Cleanup method: none.
- Prohibited actions: network access and external file writes.
