# ShinnsList Monthly Prospective Cohort (2027-01)

Zero-PII commitment manifest and RFC-3161 FreeTSA timestamp receipt freezing off-market predictions prior to 90-day and 180-day grading.

Verify offline:
```bash
openssl ts -verify -data commitment.json -in commitment.tsr -CAfile cacert.pem -untrusted tsa.crt
```
