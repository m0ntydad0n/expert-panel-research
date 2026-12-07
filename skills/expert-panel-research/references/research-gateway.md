# Optional Research Gateway adapter

Use this only when the host already has a compatible Research Gateway CLI and authority for the intended sources. The core skill works without it. Do not install a service, discover credentials or initiate remote-host access on the user's behalf.

The separately maintained [Research Gateway project](https://github.com/m0ntydad0n/research-gateway) provides retrieval, citation ledgers and report generation. It is not vendored here. This recipe targets its 0.1.0 CLI surface; verify installed help before use:

```sh
rgw --help
rgw-init --help
rgw-citations --help
shasum --version
```

From your chosen research output parent, create a new, unused run directory:

```sh
rgw-init storage-choice --topic "Choose storage for a bounded application" --streams 2 --out-dir storage-research
```

The following recipe requires Bash and `shasum`; if either is unavailable, stop rather than execute an unchecked script. Before dispatch, retain a SHA-256 of the generated `finalize.sh` outside worker-writable paths and inspect it. From the same output parent, create a new host-only directory (do not reuse an existing record):

```sh
mkdir storage-host-checks && shasum -a 256 storage-research/finalize.sh > storage-host-checks/finalize.sha256
```

The host must keep that directory outside worker write permissions. Restrict worker writes to their lane artifacts, not run scripts or executable dependencies, using host permissions when available. Before execution, the host must compare the script to that retained digest and refuse a mismatch; an agent's statement that it is unchanged is not a check. This is an operator requirement, not enforcement supplied by this pack.

Supply this skill's completed brief to the workers; an initialized folder is not research. Each worker writes its own ledger, captures and first-pass notes. Across separate lane processes in one logical run, share the same `RGW_RUN_ID` and `RGW_STATE_DIR` when metered calls are authorized so daemon routing and run-budget limits stay intact. Public retrieval example (network access required):

```sh
rgw read https://www.sqlite.org/wal.html --ledger storage-research/streams/A/ledger.json --format json
```

Use the returned source ID and actual saved capture, not the sample ID or an invented quote. Replace all uppercase placeholders before executing this shape:

```sh
rgw-citations --ledger storage-research/streams/A/ledger.json quote SOURCE_ID --text "EXACT PASSAGE FROM CAPTURE" --from CAPTURE_PATH
```

Quote shell arguments safely; do not interpolate a retrieved title or passage into a shell command. Prefer your tool's structured argument list. A public URL read is not permission to send private query terms. Metered calls remain subject to the user's authorization and the Gateway's own controls.

Write `SYNTHESIS.tokens.md` with ledger tokens such as `{A1}` for actual registered sources, complete `PLAN.md`, then stop all workers, exclude concurrent writers, and inspect the generated finalizer. From the same output parent, require a successful comparison before execution:

```sh
shasum -a 256 -c storage-host-checks/finalize.sha256 && bash storage-research/finalize.sh
```

A digest comparison followed by execution is not atomic against concurrent hostile writers. Stopping workers and host-controlled write boundaries are preconditions; this pack cannot enforce them. The digest also does not attest the installed Gateway dependencies.

The finalizer merges ledgers, renders `SYNTHESIS.md` against `cited.ledger.json`, validates `PLAN.md` against `master.ledger.json` (allowing plan-only citations), checks stored evidence and renders a report. It points to the installation that created it (`PYTHON_BIN` can override Python; moving or deleting that installation requires regenerating the scaffold). In Gateway 0.1.0, HTTP 200 / successful retrieval does not guarantee non-empty or useful extracted text—inspect actual saved captures before citing—and source-level body hashes track the first body capture while quotes are unioned rather than full per-quote capture lineage. The finalizer does not judge truth, inspect plan quality, run this panel or grant approval. Preserve semantic source checks and the decision record independently. Ledger format, command availability and cost accounting belong to the installed Gateway version; report incompatibility rather than guessing an alternative command. The Bash finalizer requires a Bash-capable host.
