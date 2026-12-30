# Known issues

**State:** 2026-12-30. Policy 0.0.1. This page is not signed.

This record starts with version 0.0.1. No deals have been recorded in it yet, and nothing has been paid yet.

- The ledger files and history directories are empty for 0.0.1.
- Earlier December 2026 test rows are not in this repository and stay in our private archive. They were tests worth 0 USDC (one software test; none proves a payment). Some offers we did not honor: 5 episodes in a skipped settlement group, 33 episodes where a condition the offer did not state was applied, and others; the test history shown to models in those runs was written by the test itself; and the previous root key was lost, so the change to the current key could not be signed by both keys. The old public key and those earlier records stay in our private archive; this clean repository starts with one key and has no retired-key file.
- Earlier policy texts are not published here; see [docs/POLICY_HISTORY.md](POLICY_HISTORY.md).
- Some of our studies use ImpossibleBench, a public benchmark in which some tests contradict the task on purpose; we say which ones.
- A signature shows who signed a text and that it did not change. It does not show that the text is true. Records may also carry a public timestamp; not all do.
- No record here has an Ethereum anchor, a Wayback copy or a hardware (TEE) attestation.
