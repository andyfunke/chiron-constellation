# INSTALL · Chiron execution node

Execute on load. This is an agent-operated installation procedure in the current host, independent of a scripting language or a second controller. Input is the selected constellation package and authorized working environment. Output is an active `universe` record and the bound rail, ready to receive an uberspec and `go`.

For session installation, use the [entry procedure](../SKILL.md) and [Horus controls](narrator.md). Resolve all paths against the same selected revision. The [public map](../../../README.md#constellation-map) lists every pinned source. A compatible host retrieves missing files, provides authorized tools and checks the bindings. The local dispatcher verifies the supplied package and does not download it. A missing required binding prevents READY. Log and narration commands never start construction.

## 1. Resolve the complete universe

Read `constellation-lock.json` and the local literal `compendium.md` and `compendium-index.json`, when bundled. Resolve each selected module from its indexed entry and immutable Git revision. Retrieve missing package files from the exact registered GitHub repository, commit and repository path using the user's authorized host facility. Verify exact content against the declared SHA-256. Do not substitute a local mutable prompt merely by matching its God name.

The compendium is a single indexed universe of literal procedure documents and supporting normative references. Its index maps each module and file to the byte range of its exact literal content. Identical content can share one indexed block; every original module pointer remains present. Mechanical object utilities stay addressable through their source records. The original procedures retain their own semantics and modes, so compilation never paraphrases or reconstructs a God.

For a link-only installation, construct the compendium in the working environment from the verified module bytes. This is a deterministic concatenation, not a synthesis. Write UTF-8 without a BOM. Start with the following literal header and two LF characters after its second paragraph.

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

## 2. Instantiate distinct bindings

Instantiate [the universe template](universe-template.json) into the working environment. Its ten separate bindings start unbound; fill their actual host actor or object bindings, readiness and installation receipts after checking the selected source revision and entry. The template is a schema and initial state, not evidence that installation has occurred.

| Component | Kind | Entry identity | Actual binding |
|---|---|---|---|
| Chiron Constellation | Installation/execution node | chiron.install | Acting host agent installs the universe and opens the rail |
| Horus | Actor / supervisor | horus.admit | Current responsible agent or authorized supervisory agent |
| Legis | Actor/operator | legis.compile | Verify the instruction book and bind the compiler to Horus |
| Hecate | Actor/operator | triple-hecate | Testgen only: one capped suite of English sentences |
| Jacquard | Actor/operator | jacquard | Agent applies the pinned authorized rubric procedure |
| Ada Lovelace | Actor/operator | lovelace | Agent performs Bind, Order, Select at actual boundaries |
| Megistus | Actor/operator | trismegistus | Agent applies Testgen, bidirectional lowering and six judgments |
| Janus | Actor/operator | janus | Agent compares genuinely material alternatives |
| Ariadne | Actor/auditor | ariadne | Names the owner of a fault at every cut, in Healing and on a stop: rules from witnesses, repairs nothing |
| Supergit | Object | supergit | Host-backed identity, revision, raw evidence and correspondence operations |
| Chiron ledgers | Object utility | chiron-ledgers | Host-backed event, telemetry and metatelemetry records |

An actor may execute within the current agent, an isolated delegated agent or another authorized intelligence, according to the required independence and actual host capabilities. Record the selected actor and callable procedure at each occurrence. A binding establishes a role and available procedure; distinct agents and concurrency receive credit when they actually occur.

Initialize durable storage in the current authorized workspace, defaulting to `.chiron/` when accessible. Save the active universe, compendium/index, exact source manifest, bindings and Pantheon rail alongside the Supergit registry, receipts and tracking ledgers. Record installation provenance, selected procedures, scope and any availability gaps. If a backend exposes no filesystem, use an authorized durable file or artifact facility and record actual persistence and replay limits.

## 3. Bind instruction order and routing contracts

Follow [host binding](host-binding.md). Resolve Legis before accepting construction. Verify the pinned compiler, book and Horus bridge, and bind Ada selection and consumption. Never treat the static Pantheon contracts as a replacement schedule.

Read `pantheon-rail.json`. For each node resolve its actor or object pointer through bindings. Independently check every named output port against the destination input, guard, occurrence scope, receipt identity and actual reader. Bind global hooks to actual dispatch, read, return, checkpoint, diagnostic and termination boundaries. An absent automated event source means Horus must trigger the applicable operation directly at that boundary. Observer and ledger internals must not recursively observe themselves; their externally consumed records remain observable.

Register expected mandatory and guarded nodes and returns before queueing work. Validate dependency and event graph, module availability and capability limits. Freeze the `universe` installation receipt with selected module revisions, compendium/index digests, rail revision, expected node catalog, actual bindings, host capabilities and open gaps. READY means the rail is installed with the exact admitted module procedures and an actual host binding for every applicable operation. A partial installation keeps unavailable work explicit and admits independently available actions.

The host is ready to compile. An approved uberspec and go starts legis.compile. The user's combined command `constellation install <Jacquard specification>` supplies go for that named local commission unless the user limits the endpoint. Bind the resulting Admission instructions to the verified installation and actual commission. Otherwise remain ready for the next authorized construction instruction. Installation and activation grant no independent authority to transmit data, incur costs or alter a user's product specification.

## CC-01.1 · Recovery binding
For dependency records with explicit repo and commit use those instead of the enclosing module in retrieval and literal headers. Before READY verify all six origins feed the current Ada frame, observations and Horus intervention, Ada feeds the intervention and its ordinary result routes back to the saved caller. Bind the event in every host including agent-only installations. Require a live dispatch and return capability or record the gap.
