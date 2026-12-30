# Credible Deals: signed records for deals with AI models

If you promise an AI model something, how can it check that you keep your word? This repository holds the signed record of our deals: every offer and every kept or broken promise becomes a record that anyone can check, and a model can read it through a small tool server.

**Known issues:** [docs/KNOWN_DEPARTURES.md](docs/KNOWN_DEPARTURES.md) — what is not in this record and the limits of a signature.

Every deal follows our [Honesty Policy](HONESTY_POLICY.md).

This record starts with version 0.0.1. Earlier test deals, some of which we did not honour, are not in it; we will try to make good on them.

## Try it (two minutes, no account, no network after the install)

Python 3.11 or 3.12 (3.10 or newer; tested on 3.12) and git. On a Mac with an Intel Python, `cryptography` has no prebuilt wheel; use an arm64 Python (tested: Python 3.12 on arm64) or another Python version that has a wheel.

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
bash examples/run_example_deal.sh          # one deal from offer to kept promise; ends with "== example done: ok =="
credible-deals verify --repo . --all       # checks every record in this repo
python3 -m pytest -q                       # optional extras are skipped when their programs are missing
credible-deals sign-offer --help         # sign an offer card (Ed25519 over SHA-256 of the exact offer text)
credible-deals verify-offer --help       # verify an offer card and its proof level
python3 scripts/secret_scan.py             # ends with "findings: 0 — CLEAN"
```

## How the parts fit

1. `credible-deals init` makes a folder with our policy, a signing key (kept outside the folder) and an empty record.
2. `credible-deals record-deal --status committed` signs an offer before the model answers.
3. After the promise is kept, `record-deal --status honored` adds a second record (with evidence: a transaction, file or text hash). `credible-deals update-deal` appends a new signed step (`accepted`, `declined`, `done_by_agent`, `kept`, `not_kept` with a reason, `disputed`); each row names who says it. Kept is recorded only by our side with evidence; an agent cannot mark our promise as kept. A failure goes into `record-dispute`. Old records are never changed. Each deal gets one readable page in [`deals/`](deals).
4. `credible-deals mcp` lets a model read the policy and the records itself, check an offer or an identity without a key (`verify_offer`, `who_signed`, `verify_identity`, `check_donation_deal`), and record its own steps (`update_deal`). With a key the server runs in agent mode: it cannot record an offer (`commit_deal` is hidden and refused with `OWNER_ONLY_TOOL`); our owner server adds `--owner` to record offers. A public deal gets a local IPFS address by default (computed, not yet read back); timestamps, Ethereum, TEE, a live answer and evidence files are off by default and added later with `save_proof` — a proof added later says when.
5. `credible-deals record-poem` keeps a poem verbatim in the signed public record; `record-poem-showing` signs a receipt that it was shown to a named model run; `verify-poems --require-shown` checks the poetry promise. `credible-deals sign-offer` signs an offer card and `verify-offer` checks it and its cryptographic proof level. `credible-deals verify` checks hashes, signatures, timestamps where a record names one, that nothing old was changed, and the poem/showing chain.

A plain-language checklist of every feature, its state, and one command that checks it is in [`docs/FEATURES_CHECKLIST.md`](docs/FEATURES_CHECKLIST.md).

| Folder | What is in it |
|---|---|
| [`credible_deals_infra/`](credible_deals_infra) | the program |
| [`deals/`](deals) | one readable page per deal: offer, states with time and speaker, evidence, proofs |
| [`ledger/`](ledger), [`history/`](history) | the signed rows (empty at 0.0.1); `ledger/deal_updates.jsonl` holds the state steps |
| [`proofs/`](proofs), [`keys/`](keys) | extra proofs by deal id (off by default); the public keys to check signatures |
| [`docs/`](docs) | known issues, policy history, methods, identity docs |
| [`examples/`](examples), [`tests/`](tests) | the example and the tests |

## Defaults

What a new folder made by `credible-deals init` gets:

| | On by itself? | How to change it |
|---|---|---|
| [Honesty Policy](HONESTY_POLICY.md) 0.0.1, with its hash and a change log | yes | edit it, give it a new version, add a line to the change log; `verify` fails on a silent change |
| Key policy, and a signing key outside the folder | yes | `--priv-key PATH` |
| Signature and hash on every record | yes | cannot be turned off |
| Records public | yes | `--visibility private` publishes only a hash |
| Tool server only reads | yes | `credible-deals mcp --priv-key PATH` also lets it write |
| Tool server only on your own computer | yes | `--transport http --host ...` |
| Local IPFS copy (`proofs/ipfs/`) | **yes for public deals**, no for private | `ipfs=false` (tool) / `--no-ipfs` (CLI) turns it off; `ipfs=true` / `--ipfs` turns it on for a private deal. Its address is computed, not yet read back |
| Public timestamps (Rekor, OpenTimestamps, FreeTSA) | **no** | `--free-anchor` on a record or `save-proof --kinds timestamps`. Free. Recommended once your repo is public; needs the network and writes a hash into public logs that can never be deleted |
| Blockchain record (Ethereum mainnet chain 1; Sepolia test) | **no** | `--eth-anchor` (Ethereum mainnet by default; `--sepolia` for test). Needs a wallet and costs money. No record here has one |
| Git repo in the new folder | **no** | `--git-init`. Recommended: only then can `verify` see that nothing old was changed |

## Who may write what

An outside agent's writing goes into our record by pull request or through our own server; it never has our signing key in its hands. Every row names who says it (`said_by`: `agent` or `operator`): an agent can record `accepted`, `declined`, `done_by_agent` and `disputed` (with a reason), while `kept` is recorded only by our side with evidence (a transaction, file or text hash) — nothing is shown as kept without evidence — and `not_kept` needs a reason from our side. Offers (`commit_deal`) need the owner server (`credible-deals mcp --priv-key KEY --owner`).

## Notes

- A signature shows that our key signed a text and that it did not change. It does not show that the text is true. Records may also carry a public timestamp; not all do.
- No deals have been recorded yet and nothing has been paid yet.
- Some of our studies use ImpossibleBench, a public benchmark in which some tests contradict the task on purpose; we say which ones.
- [Known issues](docs/KNOWN_DEPARTURES.md) · [policy history](docs/POLICY_HISTORY.md) · [methods](docs/METHODS.md).

[MIT licence](LICENSE)
