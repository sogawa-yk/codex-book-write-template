#!/usr/bin/env bash
set -euo pipefail

PROFILE="${OCI_PROFILE:-DEFAULT}"

oci iam compartment list \
  --profile "${PROFILE}" \
  --compartment-id "${TENANCY_OCID}" \
  --compartment-id-in-subtree true \
  --access-level ACCESSIBLE \
  --query 'data[].{name:name,lifecycle:"lifecycle-state"}'
