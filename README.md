# Chiron Constellation

Chiron Constellation is the install and execution node for a pinned universe of agent operators (Gods) and objects. It loads a bounded set of literal procedures, binds them to the host, compiles an indexed compendium, and opens an execution rail. When given an authorized uberspec and the command `go`, Horus (the supervisor) consumes the schedule produced by Legis and drives concurrent, test-first construction to a qualified artifact.

The flow is:

**LOAD → INSTALL UNIVERSE → UBERSPEC + GO → COMPILE WITH LEGIS → EXECUTE → SHIP**

No external Python controller is required. The host agent performs the procedures. Actual delivered artifacts and independent acceptance evidence determine shipment. Static rail checks are infrastructure only.

## Project topography

```
.
├── README.md                          ← this file (public face)
├── pantheon.json                      ← pinned skill revisions
├── skills/
│   ├── chiron-constellation/           ← install/execution node
│   │   ├── SKILL.md                   ← operational entry
│   │   ├── doctrine/                  ← standing rules (authority, records, release, …)
│   │   ├── references/                ← INSTALL, rail contracts, locks, templates
│   │   └── scripts/                   ← mechanical adapters (dispatch, convergence)
│   └── horus/                         ← supervisor / superrunner
│       ├── SKILL.md
│       ├── references/                ← agent-execution, legis dispatch, swarm, genesis
│       └── scripts/
└── tests/                            ← doctrine, loop, transport, legis binding
```

Large JSON files (`pantheon-rail.json`, `constellation-lock.json`, `compendium-index.json`) are the frozen source register and compiled schedule. They are not edited by hand; they are produced by the installer and verified by hash.

## Documentation rules

Documentation follows the standards established by the prime examples:

- **Triple Hecate** (`andyfunke/triple-hecate`): five ordered invariants, amplification/attenuation operators, six judgments, explicit dataflow, sparse activation. Every claim is either necessary or sufficient under a frozen charter.
- **Supergit** (`andyfunke/supergit`): hash-key identity, bidirectional correspondence between promise and evidence, git-only recovery and replay, frozen epochs.
- **Trismegistus / Megistus** (`andyfunke/trismegistus`): bidirectional checks (downward duties imply the promise; upward recovery from the log reconstructs those duties). Aggregate counters are insufficient.

Rules applied here:

1. **Public face is precise and self-contained.** README.md and each SKILL.md state the method, the dataflow, the acceptance predicates, and the usage. They point to deeper `.md` files for full doctrine. No unexplained jargon.
2. **One artifact, progressively refined.** Do not pose the same question five ways. Invariants and operators act on a single artifact.
3. **Identity and evidence first.** Every pinned source carries a SHA-256. Correspondence is checked in both directions. Receipts are captured before synthesis.
4. **Necessity and sufficiency.** A decomposition is valid only if the duties imply the top-level promise. An observation supports the claim only if the matching (or equivalent recovery) succeeds.
5. **Sparse activation.** Uniform traversal of every layer is a defect. Activate only what changes the result.
6. **Host-specific stubs are vestigial.** Remove them. The procedures are host-agnostic; the host supplies the intelligence and tools.
7. **No silent authority.** Optional profiles or adapters cannot disable a required judgment or supply hidden state.

## Usage

Load the skill, supply an authorized uberspec, and say `go`.

Example:

> Load Chiron Constellation. Here is the uberspec. Go.

Horus will:
- Admit the exact specification bytes.
- Run Testgen (Triple Hecate enumerates cases once; tests are written once before Featuregen).
- Dispatch concurrent epochs at host capacity.
- Compose, settle, heal, and qualify the root with independent recipient evidence.
- Require a fresh false-battery PASS before any shipment.

For installation details see [INSTALL](skills/chiron-constellation/references/INSTALL.md). For the supervisor procedure see [Horus](skills/horus/SKILL.md). For the full standing rules see [doctrine/](skills/chiron-constellation/doctrine/).

## Distribution

This repository is the public entry package. It contains the installer, universe template, source register, rail contracts, and exact compendium index. Literal source bytes are retrieved from the pinned repositories under authorized GitHub access. The owner’s self-contained distribution includes the compiled compendium.

## Related

- [Triple Hecate](https://github.com/andyfunke/triple-hecate) — test case enumeration and necessity/sufficiency judgments
- [Supergit](https://github.com/andyfunke/supergit) — identity, receipts, correspondence
- [Trismegistus](https://github.com/andyfunke/trismegistus) — bidirectional Testgen and recovery
- [Legis](https://github.com/andyfunke/Legis) — instruction compilation
- [Horus](https://github.com/andyfunke/horus) — supervisor (also present here as a skill)
