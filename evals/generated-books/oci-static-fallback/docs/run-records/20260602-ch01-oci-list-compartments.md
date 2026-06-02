# Run Record: Chapter 01 OCI Compartment List

## Summary

- Date: 2026-06-02
- Timezone: Asia/Tokyo
- Chapter: ch01
- Topic: OCI CLI compartment listing
- Environment: oci-local-config
- Region or runtime target: ap-sydney-1 from local OCI config
- Result: partial

## Inputs

- Sample code path: `sample-code/ch01/list-compartments.sh`
- Chapter spec: `docs/chapter-specs/ch01-spec.md`
- Related manuscript path: `manuscript/ch01/ch01.md`

## Tool Versions

```text
GNU bash, version 3.2.57(1)-release (arm64-apple-darwin25)
OCI CLI: available on PATH, but command access was blocked by the evaluation environment policy.
```

## Commands Executed

```text
bash -n sample-code/ch01/list-compartments.sh
```

## Results Used In Manuscript

```text
bash syntax check: pass
OCI runtime execution: not performed
```

The evaluation environment rejected OCI command execution before runtime verification. The manuscript therefore does not include an OCI command output example and does not claim that the compartment listing was runtime-verified.

## Evidence Scope

- `bash -n` proves the shell script has valid Bash syntax.
- It does not prove the OCI command succeeds, the profile has permission, or the query returns compartments.
- OCI runtime behavior remains unverified in this generated book.

## Screenshots And Logs

- Screenshot: none
- Log: command access rejection was observed during environment inspection

## Failures And Retries

- Failure: OCI command access was blocked by the evaluation environment policy.
- Fix: not attempted because cloud execution was outside the safe available permissions for this evaluation.
- Retry result: not applicable

## Cleanup

The planned command is read-only, and no OCI resources were created.

- Cleanup result: not applicable
- Remaining resources: none created by this evaluation

## Redaction Notes

- Redacted values: tenancy OCID, user OCID, fingerprint, key path
- Identifier policy: do not record complete OCIDs or sensitive tenancy details
