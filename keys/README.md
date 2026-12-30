# keys/

The public keys to check our signatures. Nothing secret lives here.

- `deals_ed25519.pub` — our public root key. Every record is signed with it (or with a helper key it certified).
- `certificates.jsonl` — helper keys our root key certified for one purpose each (`offers`, `git-commits`, `server`).

The private key is kept outside this repository (mode 0600) and never committed. `verify_identity`, `who_signed`
and `who-signed` show how a key leads back to the root key.
