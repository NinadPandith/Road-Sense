# Security policy

## Reporting a vulnerability

Please **don't open a public issue**. Report it privately through
[GitHub security advisories](https://github.com/NinadPandith/Road-Sense/security/advisories/new).
Include what you found, how to reproduce it and the impact. You'll get a reply within a week.

## How RoadSense protects data

- Faces and number plates are blurred in memory before the first upload; an unblurred photo is
  never stored.
- Citizen reports are anonymous. IP addresses are stored only as salted hashes, for rate limiting.
- Engineer screens need Supabase Auth; the demo account is read only.
- Row-level security is on for every table; the service key is used only by the backend.
- Keys and passwords live in the GitHub `production` environment and the hosting providers'
  secret stores, never in the repository.
