# INSTALL · Chiron execution node

This document specifies an installation procedure; opening or loading this Markdown file does not execute it. Input is a selected constellation package and an authorized working environment. The Python adapter implements local package verification and host binding. A human or authorized host must materialize the package and choose the actual working environment before invoking the adapter.

## 1. Resolve the complete universe

Read `constellation-lock.json` and the local literal `compendium.md` and `compendium-index.json`, when bundled. Resolve each selected module from its indexed entry and immutable Git revision. If package files are missing, the authorized host must retrieve them from the exact registered repository, commit and repository path before running verification; `scripts/dispatch.py` does not contact GitHub or fetch missing files. Verify exact content against the declared SHA-256. Do not substitute a local mutable prompt merely by matching its God name.

The compendium is a single indexed universe of literal procedure documents and supporting normative references. Its index maps each module and file to the byte range of its exact literal content. Identical content can share one indexed block; every original module pointer remains present. Mechanical object utilities stay addressable through their source records. The original procedures retain their own semantics and modes, so compilation never paraphrases or reconstructs a God.

For a link-only installation, the host or acting agent constructs the compendium in the working environment from the verified module bytes. This is a deterministic concatenation, not a synthesis. The adapter later checks the resulting local bytes; it does not build or install the source package. Write UTF-8 without a BOM. Start with the following literal header and two LF characters after its second paragraph.

```text
# Chiron Constellation - compiled literal operator compendium

Selected immutable source documents. Each block preserves exact source bytes; index aliases map repeated identical content. Executable object utilities remain bound through constellation-lock.json.
```

Traverse `skills` and each module's `files` in the serialized manifest order. For each `.md`, `.tsv` or `.json` file, append the following exact UTF-8 header with LF delimiters, substantiating placeholders from the manifest. Prefix it with two LF characters; end it with two LF characters. Then append the original raw document bytes unchanged. If the actual SHA-256 has already appeared, record the alias to its existing block instead of appending a second copy. Keep other files as exact object utility/reference bindings.

```text
## {module} / {relative}
Source: {repo}@{commit} {repository_path}
SHA256: {sha256}
Exact literal begins:
```

Index the starting byte position and length of each document block, exact source digest and package-relative references. Use host file and hashing tools when available. Compare the resulting compendium digest with the one in the current universe template. If storage or hashing is unavailable, mark that part provisional and retain the available originals. Loading the bundled, verified compendium is the same installation action without reconstructing it.

### Implemented adapter boundary

`scripts/dispatch.py verify(PACKAGE)` checks files already present in `PACKAGE`. It validates the checked-in source-register, rail and doctrine digests, each locked package member's byte count and SHA-256, entry identities, index offsets and the compiled compendium digest. A successful check establishes consistency with the digests and manifests supplied in this checkout. It does not establish remote Git object provenance, fetch from a repository, prove the procedures' semantic correctness, or prove that host bindings have run. A missing file or mismatch stops verification.

`bind()` runs verification, executes the packaged `references/patrons/horus/scripts/legis_host.py`, and gives it the actor callables supplied by the host. It does not create independent agents or grant tools by itself. An absent callable for a requested recipient raises `Hold`. `dispatch.py`'s JSON-lines transport can carry multiple outstanding requests and correlates replies by `id`; the host decides whether and how to start each worker, which tools to expose, and whether to answer, return `busy`, or stop the process. Channel loss can leave execution uncertain, and stopping this process cannot guarantee that an already started external worker has stopped.

## 2. Instantiate distinct bindings

Instantiate [the universe template](universe-template.json) into the working environment. Its twelve separate bindings start unbound; fill their actual host actor or object bindings, readiness and installation receipts after checking the selected source revision and entry. The template is a schema and initial state, not evidence that installation has occurred.

| Component | Kind | Entry identity | Actual binding |
|---|---|---|---|
| Chiron Constellation | Installation/execution node | chiron.install | Acting host agent installs the universe and opens the rail |
| Horus | Actor / supervisor | horus.admit | Current responsible agent or authorized supervisory agent |
| Legis | Actor/operator | legis.compile | Verify the instruction book and bind the compiler to Horus |
| Hecate | Actor/operator | triple-hecate | Testgen only: one capped case enumeration |
| Jacquard | Actor/operator | jacquard | Agent applies the pinned authorized rubric procedure |
| Ada Lovelace | Actor/operator | lovelace | Agent performs Bind, Order, Select at actual boundaries |
| Megistus | Actor/operator | trismegistus | Agent applies Testgen, bidirectional lowering and six judgments |
| Janus | Actor/operator | janus | Agent compares genuinely material alternatives |
| Canary | Actor/observer | canary | Actual expected-placement and recipient-read observations |
| Reaper | Actor/investigator | reaper | Agent consumes the full settled cut and returns causal findings |
| Ariadne | Actor/auditor | ariadne | Called on a stop, not in the compiled order: rules from witnesses, repairs nothing |
| Supergit | Object | supergit | Host-backed identity, revision, raw evidence and correspondence operations |
| Chiron ledgers | Object utility | chiron-ledgers | Host-backed event, telemetry and metatelemetry records |

An actor may execute within the current agent, an isolated delegated agent or another authorized intelligence, according to the required independence and actual host capabilities. Record the selected actor and callable procedure at each occurrence. A binding establishes a role and available procedure; distinct agents and concurrency receive credit when they actually occur.

Initialize durable storage in the current authorized workspace, defaulting to `.chiron/` when accessible. Save the active universe, compendium/index, exact source manifest, bindings and Pantheon rail alongside the Supergit registry, Canary matrix and tracking ledgers. Record installation provenance, selected procedures, scope and any availability gaps. If a backend exposes no filesystem, use an authorized durable file or artifact facility and record actual persistence and replay limits. The Python transport uses the supplied workspace as its session directory for references and records; it does not independently create the complete installation archive described here.

## 3. Bind instruction order and routing contracts

Follow [host binding](host-binding.md). Resolve Legis before accepting construction. Verify the pinned compiler, book and Horus bridge, and bind Ada selection and consumption. Never treat the static Pantheon contracts as a replacement schedule.

Read `pantheon-rail.json`. For each node resolve its actor or object pointer through bindings. Independently check every named output port against the destination input, guard, occurrence scope, receipt identity and actual reader. Bind global hooks to actual dispatch, read, return, checkpoint, diagnostic and termination boundaries. An absent automated event source means Horus must trigger the applicable operation directly at that boundary. Observer and ledger internals must not recursively observe themselves; their externally consumed records remain observable.

Register expected mandatory and guarded nodes and returns before queueing work. Validate dependency and event graph, module availability and capability limits. Freeze the `universe` installation receipt with selected module revisions, compendium/index digests, rail revision, expected node catalog, actual bindings, host capabilities and open gaps. READY means the rail is installed with the exact admitted module procedures and an actual host binding for every applicable operation. A partial installation keeps unavailable work explicit and admits independently available actions.

The host is ready to compile only when the checks and actual bindings above have been completed and recorded. An approved uberspec and go starts legis.compile. Bind the resulting Admission instructions to the verified installation and actual commission. Otherwise remain ready for the next authorized construction instruction. Installation and activation grant no independent authority to transmit data, incur costs or alter a user's product specification.

## Operator controls

The CLI requires the package directory, manifest and session workspace as explicit positional arguments. The operator chooses capacity, stall timeout, shell deadline and optional slice or Parallax inputs with CLI arguments. Host policy must authorize the manifest, workspace and callable/tool grants before starting the process; the adapter does not provide a separate interactive approval screen. The CLI prints either admissions or a held result as JSON. Review these host-visible effects and retain the session before resuming after an uncertain channel failure.

## CC-01.1 · Recovery binding
For dependency records with explicit repo and commit use those instead of the enclosing module in retrieval and literal headers. Before READY verify all six origins feed the current Ada frame, observations and Horus intervention, Ada feeds the intervention and its ordinary result routes back to the saved caller. Bind the event in every host including agent-only installations. Require a live dispatch and return capability or record the gap.
