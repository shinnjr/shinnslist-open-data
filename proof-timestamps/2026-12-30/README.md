# ShinnsList Cryptographic Proof Timestamp (2026-12-30)

Zero-PII SHA-256 manifest and RFC-3161 Trusted Timestamp receipt locking the ShinnsList audit kits and prospective forward-test cohorts.

Verify offline:
```bash
openssl ts -verify -data manifest.json -in manifest.tsr -CAfile cacert.pem -untrusted tsa.crt
```
