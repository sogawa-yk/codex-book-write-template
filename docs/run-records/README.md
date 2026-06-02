# Run Records

Run records are the evidence trail for executable examples used in the manuscript.

Create one record for each meaningful verification run:

```text
docs/run-records/YYYYMMDD-chNN-topic.md
```

Use `template.md` as the starting format.

## Rules

- Record the actual commands and summarized outputs used in the manuscript.
- Link screenshots and logs by path.
- Include cleanup status.
- Redact secrets, tokens, full OCIDs, private keys, personal data, and irrelevant identifiers.
- If verification failed, record the failure and the fix or the reason it remains out of scope.
- If only static verification was possible, say so clearly.

The manuscript should reference the verified behavior, not the raw record file unless the book format calls for it.
