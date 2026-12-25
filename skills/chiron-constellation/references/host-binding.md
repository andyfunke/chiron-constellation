# Bind Legis to the acting host

Materialize all registered files at their declared paths below a package directory using INSTALL. Keep repository access and the resulting private files in the authorized workspace. The [adapter](../scripts/dispatch.py) verifies all source hashes and compendium offsets before loading the pinned Horus code. It accepts a package root containing references/patrons, a Legis manifest and a fresh session workspace. The distribution itself contains only the public entry files.

## Commission

Build a manifest with stable commission, authority and execution IDs, a list of unique source card IDs and a list of crossing records with id, from and to. Preserve event occurrence multiplicity. The pinned Legis calling convention governs expansion and Healing. Pass the manifest to dispatch.execute(package, manifest, workspace, actors, capacity). Each entry in actors maps a Legis recipient to a callable accepting the operator code and frame. The host binds the approved procedures, actual operands, tool grants and independent workers. Keep independent scopes concurrent. Missing actors and inconsistent returns hold the run. Never replace a missing binding with a success stub.

Follow the [Horus contract](../../horus/references/legis.md). For each select and review phase, actually perform Lovelace on the live frame. On execute, acquire the selection through read_instruction, run the named procedure, store the real product and return evidence of consumption. The compiler is invoked directly at admission and Healing. Preserve the same live parent while dispatching the child. Apply [routing and observation contracts](rail-execution.md) at every applicable boundary, including conditional events. Host actions remain subject to authority and safety limits.

## Connected agent transport

A host with a bidirectional process channel can invoke the following command from the Chiron skill directory.

```sh
python3 -B scripts/dispatch.py PACKAGE MANIFEST.json FRESH_SESSION
```

Before that command, fill the run's AST from the specification, once, with Legis: `python3 -B references/patrons/legis/scripts/slices.py admit SPEC.md FRESH_SESSION/ast NAMESPACE`, with `SUPERGIT` naming Supergit's `hashing.py`. It calls no model. Every epoch and handoff then has its node and key before any worker starts, and each frame's `slice` names its own.

Every line in both directions is one JSON object with an id. Several requests are open at once, so answer each as it finishes, in any order, repeating its id. The queue opens as many jobs as the swarm has agents; pass `--capacity N` only to state the most your host can hold. A host that can take only one request at a time passes `--capacity 1`, or answers a second with `{"id": n, "busy": true}` without starting it; the run settles to one worker and carries on.

| Chiron writes | You answer |
|---|---|
| `{id, tools_for, code}` | `{id, tools: [names]}` for the worker you will start for this actor and code |
| `{id, actor, code, frame}` | `{id, reply: {...}, records: {name: body}}` |

While a worker generates, write `{id, activity: "token"}`; while it runs a tool or test, `{id, activity: "tool"}`. A host that sees its worker end says so with `agent_lost` in the reply. A host that cannot see it starts the line with --stall-seconds N: that much silence then means the worker is gone and holds the lane; a late answer is ignored. Unset, nothing is timed. On a provider limit answer `{id, limit: {retry_after: seconds, sent: false}}`, with sent false only if nothing was sent.

The reply follows the [Horus contract](../../horus/references/legis.md), including "Configure a host", which covers the tool allow-list, record bodies and the suite runner. Send each record body under `records` with the reply that names it. Chiron stores it once in FRESH_SESSION/records. A frame's references are the files in frame.reference_store, named by sha256. Keep workers from writing anywhere under the session folder; this transport cannot enforce that.

A tool set that is not reported, or holds anything beyond shell and files, holds the step. For Claude Code use the worker types in the repository's `.claude/agents/`: `rails-worker` for operators that run something and `rails-worker-files` for the rest.

The transport reads the instruction before emitting an execute frame. That placement witnesses adapter intake only. Observe actual worker reads and product effects independently. The command ends with `{admissions}` or `{held}`. Treat channel loss as uncertain execution and inspect the session before resuming. Resume and reconciliation need the callable binding, dispatch.execute. The file protocol cannot force a stopped cloud agent to wake.

## The queue and its agents

A frame with `agent` belongs to an agent of the fleet: `{id, tier, epoch, job, turn, fresh, effort}`. Horus names the agents and says which one takes which job; no agent gets a job that touches an epoch it worked on before, so nobody checks their own work. Answer with that name as `agent` in the reply; a step done by anyone else is held. When `fresh` is true the job is new to this agent, so its context must hold nothing of the last one. When it is false, the agent goes on with the job it has. If the agent was lost, start another, let it take the step over and give the reason in `agent_lost`.

A process of `claude -p --input-format stream-json --output-format stream-json` can do this: `/clear` empties its context, `/effort LEVEL` sets the effort, and an opening shared by all agents stays in the provider's cache when tools, folder and system prompt are the same. In Claude Code, start a new agent for each fresh job and continue it with SendMessage.

## Cutoff

No job has a limit of its own. A Python host gets `frame["overflow"]`: call it with the tokens written since the last finished piece (a test, a function), and stop the agent when it returns true. It does that only when the job has written more in one stretch than any finished job of its tier in this run. Reply with `overflow: true`, the files as they are, and `pieces`, how many finished pieces are on disk. They stay; what is missing goes back into the queue.

## Verification

From the repository root run the following against a materialized package.

```sh
CHIRON_PACKAGE=/path/to/package python3 -B -m unittest discover -s tests -p test_legis_binding.py
```

## Testgen transport

Read [Testgen](../../horus/references/legis.md#testgen). The execute frame of the English suite's writer carries `spec_lines`, the names a sentence may cite. The frame of either test writer carries `sentences`; put each sentence's number in the name of its test. On a second pass both carry `turned_back`: hand it to the worker whole. Horus reads born red and born green itself, so no request goes out for `horus.born`.

The gate record's path is `born[scope].path` in the session's run.json, and `frame.born` lists them by feature at the central report. The proof is at `born[scope].archimedes`. Inspect its sentences, cuts, writer, record digest and Parallax decision. An observer of this join cannot certify product behavior.

The transport test exercises both parallel and single-worker hosts, including an independent negative control for silence.

```sh
CHIRON_PACKAGE=/path/to/package python3 -B -m unittest discover -s tests -p test_transport.py
```

## Parallax at Lovelace review

Ada casts Parallax on a settled review. Automatic rule decisions, including Wiring and suite execution, run the same check without another worker call. The Python host supplies a trusted read-only callable
at `binding["ada.checkpoint"]["parallax"]` taking ticket and revision. The CLI
accepts `--parallax-dir DIR` with one atomic `<ticket>.json` snapshot per review.
Restrict write access to the independent observer. Keep this directory outside
worker control. Supply current inputs before returning the execute reply.

Use [Ada’s schema and units](https://github.com/andyfunke/lovelace/blob/b537c9e2afb2faa950632fb12061bfe0e2297108/skills/lovelace/PARALLAX.md).
Bind ticket, revision and operator to the frozen decision and its verified receipt set.
Include execution.plan mapping each work ticket to [parent or null, recipient].
Supply execution.events as authenticated send, start, finish and ack records with
epoch, revision, ticket, node and action. Include passed and evidence only at finish.
Insert the string "seal" after the last root send and "invalidate" on revocation.
Each receipt locator must match its finish evidence. A live parallax_observer journal
takes precedence over the supplied snapshot. See the [observer contract](../../horus/references/panoptic.md).

Resolve ledger.ada_receipt through the session refs store for Ada’s selection, review,
admission or automatic disposition. A settled record includes the preceding effect
and a Parallax trace reference. Selection and admission alone grant no credit.
Reconcile missing acknowledgments before retry and recast on changed premises.
The reader authenticates the actual events. Never accept a worker's self-rating.
Missing or stale snapshots give HOLD on reinforcement. A broken reader can halt
the host. The review frame and ledger carry verdict, trajectory and a reference
to the saved evidence and checks. Protect the session store like the source data.
Dispatch and reward authority remain separate. Do not award credit automatically.

## Mandatory false-battery release gate

The pinned Horus adapter runs before an artifact send. Receipt absence, fixture
failure, timeout, open sentences and candidate drift withhold delivery.
Recover the saved continuation locally. Sessions from before this gate carry
a different identity and must be requalified.

For a Linux host with Python 3.11+ and Git, stage the fixture under a trusted
account outside the workers’ writable directories.

```sh
git clone https://github.com/andyfunke/false-battery.git
git -C false-battery checkout --detach 862aa753c2ddb93233f0346ca6dc6fceeb778f8a
export FALSE_BATTERY_HOME="$PWD/false-battery"
python3 "$FALSE_BATTERY_HOME/battery.py"
```

Use that environment for dispatch. Otherwise the host fetches the frozen
runner and its sources on demand. Allow time for a full regression suite per
send. The fixture uses an earlier Chiron revision to avoid recursive release.
The live checks separately replay this session's feature and root proofs and
rehash registered files before and after the suite. The Python host may supply
a snapshot callback for additional files. Keep the candidate immutable up to
actual receipt. See [Horus release records](../../horus/references/legis.md#mandatory-release).
