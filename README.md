# Chiron Constellation

Chiron Constellation installs and executes a pinned set of agent operators and objects. On load it resolves the source register, binds each procedure to the host, builds the indexed compendium, and opens the execution rail. When an authorized specification and the command `go` are supplied, Horus compiles the schedule through Legis and runs concurrent test-first construction to a qualified artifact.

The sequence is load, install, compile, execute, ship. No external controller is required. The host agent performs the work. A delivered artifact and independent acceptance evidence determine shipment. Static checks are infrastructure only.

## Contents

- [skills/chiron-constellation/SKILL.md](skills/chiron-constellation/SKILL.md) — operational entry and install procedure
- [skills/chiron-constellation/references/INSTALL.md](skills/chiron-constellation/references/INSTALL.md) — full installation steps
- [skills/horus/SKILL.md](skills/horus/SKILL.md) — supervisor procedure
- [skills/chiron-constellation/doctrine/](skills/chiron-constellation/doctrine/) — standing rules (authority, records, release, tests)
- [pantheon.json](pantheon.json) — pinned skill revisions
- [DOCUMENTATION.md](DOCUMENTATION.md) — documentation rules and maintenance

Large JSON files under `references/` (`pantheon-rail.json`, `constellation-lock.json`, `compendium-index.json`) are the frozen source register and compiled schedule. They are generated and verified by hash.

## Usage

Load the skill in a host that can read the pinned repositories. Supply an authorized specification and the command `go`.

Horus admits the exact specification bytes, runs Testgen once per node (Triple Hecate writes the suite as plain English sentences; each is lowered into one test before Featuregen), dispatches concurrent epochs at host capacity, composes and settles the result, and requires a fresh false-battery PASS before any shipment. Partial work and continuation remain local until release criteria are met.

See [INSTALL](skills/chiron-constellation/references/INSTALL.md) for binding details and [Horus](skills/horus/SKILL.md) for the supervisor procedure.

## Related repositories

- [triple-hecate](https://github.com/andyfunke/triple-hecate) — case enumeration and necessity/sufficiency judgments
- [supergit](https://github.com/andyfunke/supergit) — identity, receipts and correspondence
- [trismegistus](https://github.com/andyfunke/trismegistus) — bidirectional Testgen and recovery
- [Legis](https://github.com/andyfunke/Legis) — instruction compilation
- [horus](https://github.com/andyfunke/horus) — supervisor

This repository is the public entry package. Literal source bytes are retrieved from the pinned repositories under authorized access. The owner’s self-contained distribution includes the compiled compendium.
