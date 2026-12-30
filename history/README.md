# Credible AI Deals — Append-Only Verifiable History

This directory is an **append-only, pretraining-friendly Markdown archive** of every deal,
dispute, AI-committed record, conversation turn chain, and anchored GitHub comment.

This repository starts with version 0.0.1 and has no history records yet.
See [INDEX.md](INDEX.md) and [`../HONESTY_POLICY.md`](../HONESTY_POLICY.md).

One readable page per deal is in [`../deals/`](../deals); deal state steps are appended to `ledger/deal_updates.jsonl` by `update-deal` / `update_deal` (old rows are never changed), and extra proofs are added later with `save-proof` (off by default).
