# Highlighted Parcels Cohort 2026-12-31 Receipt Kit

Cryptographic pre-registration receipt kit for shinnslist. Highlighted Parcels Cohort `2026-12-31` (published on https://shinnslist.com/tracked).

## Commitment Summary

- **Cohort ID:** `2026-12-31`
- **Cohort Type:** `highlighted_parcels_cohort_b`
- **Model Version:** `v1.0.1`
- **Episodes:** `10`
- **Frozen At (UTC):** `2026-12-31T00:30:21Z`
- **FreeTSA Timestamp (UTC):** `2026-12-31T00:30:24.164Z` (Serial `0x0B4527D7`, FreeTSA RFC 3161 TSA)
- **Merkle Root (SHA-256):** `0edd62c9ca2e5b5d79a087c2c336a490479355dc60983f69039e6d49ce00e49b`
- **`hashes.csv` SHA-256:** `f4d12154f906f2e46b0b0591ce6d67daf3eb6621a35ea2c53c1a1a7dda998aea`
- **`commitment.json` SHA-256:** `0cd1962edc6cdc739bc74c12d0ff0827a31e47428b2c17ca44a60dd6aaa36745`

## Privacy Guarantee

Zero personal PII, zero street addresses, zero owner names, zero cryptographic salts, and zero database binaries. `hashes.csv` contains only salted HMAC-SHA256 parcel digests with the salt retained offline (`0600`), plus cohort metadata (`episode_id`, `series_slug`, `track_class`, `state`, `fips5`, `frozen_date`, `model_version`). Fail-closed Virginia held localities are excluded.

## Independent Verification

Run from this directory (`highlighted-parcels/2026-12-31/`):

```bash
openssl ts -verify \
  -data commitment.json \
  -in commitment.tsr \
  -CAfile cacert.pem \
  -untrusted tsa.crt
```

Expected output: `Verification: OK`
