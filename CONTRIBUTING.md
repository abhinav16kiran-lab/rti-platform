# Contributing

Thanks for helping. This guide is short on purpose.

## Get it running

Easiest: `make up` (needs Docker), then open http://localhost:5173.

Without Docker, see [Run it locally](README.md#run-it-without-docker) in the README.

## Before you open a PR

- Run `make test`
- If you touch `backend/pii.py`, add a test for the new case in `backend/tests/test_pii.py`
- If you add or change an API route, update [`docs/API.md`](docs/API.md)
- Keep PRs small: one fix or feature each

## Good first issues

- Add a regex for PAN numbers (`ABCDE1234F`)
- Add a regex for Indian landline numbers (`080-2345 6789`)
- Add a state filter to `/api/search`

## One hard rule

**Never commit real personal data.** No real RTI files, Aadhaar numbers or phone numbers in code, tests, issues or screenshots. Use made-up values like the ones in `samples/sample_rti.pdf`.
