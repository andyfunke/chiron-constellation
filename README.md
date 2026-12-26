# Constellation

Constellation gives an AI coding agent a procedure for turning a specification into tests, code and evidence that the pieces work together. **Read this page to inspect it. Loading the skill into an agent starts installation.** Construction starts when you supply an authorized specification and say `go`.

[Inspect the wrapper](skills/chiron-constellation/SKILL.md) · [Read the install steps](skills/chiron-constellation/references/INSTALL.md) · [Browse the default package](#pantheon-map) · [Compare the mechanical branch](#mechanical-map)

## Before you load it

| What you allow | What the host does |
|---|---|
| Read the link | Opening this README in a browser runs no installer. For an agent review, ask it to read the documentation only and leave the skill unloaded. |
| Load the wrapper | Your agent reads the source register, retrieves missing files from GitHub using its authorized access, checks the pinned bytes and binds the procedures it can run. |
| Write working files | The host assembles the procedure book and saves the bindings, identity records and telemetry. The default location for this package is `.chiron/` in your workspace. Session use can leave files behind. |
| Build with `go` | The host can run scripts, create branches and files, execute generated tests and code, and delegate work to available workers. Model calls may incur charges. The host controls permissions and which providers receive job context. |

For a first run, use a disposable workspace with no secrets and review the host's execution, network and write permissions. A hash verifies a file against the selected register. Read the linked code to judge what it does. The wrapper provides no sandbox. Review the run records before sharing them.

## Start a job

1. Choose **one** package below. The default is [Pantheon](#pantheon-map). The [mechanical snapshot](#mechanical-map) uses a different register. Keep its wrapper and pins together.
2. Give the corresponding wrapper link to a compatible agent for a session, or install it as a persistent skill through your host. The existing skill ID and directory are still `chiron-constellation`.
3. Ask the host to show the selected revision, workspace, resolved files and missing bindings. Stop on a mismatched digest or a missing required capability.
4. Attach your approved specification and say `go`. Ask for the artifact, tests, execution receipts and unresolved obligations. A successful install alone proves no build ran.

## Follow a job

Horus schedules the work. Legis supplies its order. TestGen turns obligations into checks before code is built. The final integration step connects the actual producers and recipients. A fresh independent challenge must pass before delivery. If a check fails, keep the evidence and continuation with the affected work.

[Horus](skills/horus/SKILL.md) · [Routing contracts](skills/chiron-constellation/references/pantheon-rail.json) · [Authority](skills/chiron-constellation/doctrine/authority.md) · [Records](skills/chiron-constellation/doctrine/records.md) · [Release](skills/chiron-constellation/doctrine/release.md) · [Dispatcher](skills/chiron-constellation/scripts/dispatch.py) · [Recovery](skills/chiron-constellation/scripts/convergence.py) · [Documentation rules](DOCUMENTATION.md)

## Read the constellation

Each module links back to its wrapper and across to every peer in that package. These links are for inspection. Actual calls depend on the schedule, the job and the host. Expand a module to inspect every source file, including dependencies fetched from a different revision. The exact lock gives the full repository path and destination of each file.

The mechanical map uses [era-2-mechanical at f0cfae4](https://github.com/andyfunke/constellation/tree/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a). Its [snapshot](docs/mechanical-lock.json) supports offline comparison only. Run `python map_sources.py --check` to check this page against both registers.

<!-- generated navigation -->

## Pantheon map

12 modules · 92 registered files · [Wrapper](skills/chiron-constellation/SKILL.md) · [Install procedure](skills/chiron-constellation/references/INSTALL.md) · [Exact lock](skills/chiron-constellation/references/constellation-lock.json)

| Module | Role | Purpose | Pinned entry |
|---|---|---|---|
| [ariadne](#pantheon-ariadne) | Patron / procedure | Investigates a stopped run using its evidence. | [Read source](https://github.com/andyfunke/ariadne/blob/6931d30e2ee9bbb0a3a8f1b9b464536b2ce87f4a/skills/ariadne/SKILL.md) |
| [canary](#pantheon-canary) | Patron / procedure | Captures observations at the boundaries under test. | [Read source](https://github.com/andyfunke/canary/blob/7a5ff87f51640497187f454780b13442ece34bd4/skills/canary/SKILL.md) |
| [chiron-ledgers](#pantheon-chiron-ledgers) | Object | Records events and telemetry. | [Read source](https://github.com/andyfunke/horus/blob/1456ee6d4e4a9af1f08a0d3380387058657a897d/utilities/chiron-ledgers/SKILL.md) |
| [horus](#pantheon-horus) | Supervisor | Schedules ready work, collects receipts and checks the assembled result. | [Read source](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/SKILL.md) |
| [jacquard](#pantheon-jacquard) | Patron / procedure | Structures specifications as executable rows and dependencies. | [Read source](https://github.com/andyfunke/jacquard/blob/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed/skills/jacquard/SKILL.md) |
| [janus](#pantheon-janus) | Patron / procedure | Compares alternative outcomes and counterexamples. | [Read source](https://github.com/andyfunke/janus/blob/20d8e39e9b892b6da625be5fa274a851efd22e90/skills/janus/SKILL.md) |
| [legis](#pantheon-legis) | Patron / procedure | Compiles the instructions and their execution order. | [Read source](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/SKILL.md) |
| [lovelace](#pantheon-lovelace) | Patron / procedure | Checks intermediate states and compares retained obligations. | [Read source](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/SKILL.md) |
| [reaper](#pantheon-reaper) | Patron / procedure | Groups failures for diagnosis in the recovery procedure. | [Read source](https://github.com/andyfunke/reaper/blob/95832e208f9462b1a0853a1596c98b04684850a7/skills/reaper/SKILL.md) |
| [supergit](#pantheon-supergit) | Object | Links identities, revisions, evidence and replay. | [Read source](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/SKILL.md) |
| [triple-hecate](#pantheon-triple-hecate) | Patron / procedure | Enumerates cases and tests which obligations are necessary. | [Read source](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/SKILL.md) |
| [trismegistus](#pantheon-trismegistus) | Patron / procedure | Turns a promise into duties and checks whether the evidence recovers them. | [Read source](https://github.com/andyfunke/trismegistus/blob/61ce86bb7615652c2f017b273d209e9a63ff09a6/skills/trismegistus/SKILL.md) |

### Pantheon ariadne

Investigates a stopped run using its evidence.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/ariadne) · [Revision](https://github.com/andyfunke/ariadne/tree/6931d30e2ee9bbb0a3a8f1b9b464536b2ce87f4a)

[canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 1 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/ariadne/blob/6931d30e2ee9bbb0a3a8f1b9b464536b2ce87f4a/skills/ariadne/SKILL.md) | `6931d30e2ee9` | `5751b44c7b6ba8d51bd374ce0efa727ecc30dcca0e7ec39ca0fa2a6a186263d9` |

</details>


### Pantheon canary

Captures observations at the boundaries under test.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/canary) · [Revision](https://github.com/andyfunke/canary/tree/7a5ff87f51640497187f454780b13442ece34bd4)

[ariadne](#pantheon-ariadne) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/canary/blob/7a5ff87f51640497187f454780b13442ece34bd4/skills/canary/SKILL.md) | `7a5ff87f5164` | `96a093889a71655c658729a25585c5cb9051b7a974d399c19b1d938c32ca3257` |
| [scripts/canary.py](https://github.com/andyfunke/canary/blob/7a5ff87f51640497187f454780b13442ece34bd4/skills/canary/scripts/canary.py) | `7a5ff87f5164` | `bc3f1631d73497f2a56358642ddb6519d63a3aaebb0a6d0596e8b988c017080e` |

</details>


### Pantheon chiron-ledgers

Records events and telemetry.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/horus) · [Revision](https://github.com/andyfunke/horus/tree/1456ee6d4e4a9af1f08a0d3380387058657a897d)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 4 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/horus/blob/1456ee6d4e4a9af1f08a0d3380387058657a897d/utilities/chiron-ledgers/SKILL.md) | `1456ee6d4e4a` | `e946db74d80d803a556425db8ebb1353f889abadf0476c10b17de96fd7cbb19a` |
| [references/schema.md](https://github.com/andyfunke/horus/blob/1456ee6d4e4a9af1f08a0d3380387058657a897d/utilities/chiron-ledgers/references/schema.md) | `1456ee6d4e4a` | `b3f3d6f64d35cff30e0aa3d52948ea8c75ff7efb40255ad58cb38ef1a9a548fd` |
| [scripts/chiron_ledgers.py](https://github.com/andyfunke/horus/blob/1456ee6d4e4a9af1f08a0d3380387058657a897d/utilities/chiron-ledgers/scripts/chiron_ledgers.py) | `1456ee6d4e4a` | `1bc236e4081b7ff3eaa0e14b4228e72434fbd0d819d8fcf7ff32ff79e466f636` |
| [tests/test_chiron_ledgers.py](https://github.com/andyfunke/horus/blob/1456ee6d4e4a9af1f08a0d3380387058657a897d/utilities/chiron-ledgers/tests/test_chiron_ledgers.py) | `1456ee6d4e4a` | `61f7e2dc43fab8b12bea90b0c80c9096640378debc5fc234a6858afa0795e617` |

</details>


### Pantheon horus

Schedules ready work, collects receipts and checks the assembled result.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/horus) · [Revision](https://github.com/andyfunke/horus/tree/69f3043ee1ca27b807e5a76d2ad421bb9754c153)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 13 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/SKILL.md) | `69f3043ee1ca` | `09bf7f664e1a97ebc590e91d423651a374e64035056e2b40b36a6854ab1805db` |
| [constellation-lock.json](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/constellation-lock.json) | `69f3043ee1ca` | `21eaa560421fcbd8b32337ae01d6fb95cdef0fbe6a30c75b17f997c71aa84965` |
| [pin-lock.json](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/pin-lock.json) | `69f3043ee1ca` | `0609c4058fad0e1579f83ee0245a37ca4a0db57034dd62584396ea8fe1c40534` |
| [references/agent-execution.md](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/references/agent-execution.md) | `69f3043ee1ca` | `fa79c5b29a670dd48ffc24097158b9f15591d579417e7368a11e10d5655c63ee` |
| [references/genesis-round.md](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/references/genesis-round.md) | `69f3043ee1ca` | `7137c7ea45c1a57b54b063b394116e0cb00fd149392d48d91e448ebc5b8e4127` |
| [references/legis.md](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/references/legis.md) | `69f3043ee1ca` | `7c51311bc343cdcde6c68adfe87dcc962b8b586c2cb662e03f40af2128a7b1ba` |
| [references/panoptic.md](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/references/panoptic.md) | `69f3043ee1ca` | `977620b978198a52f97e9c0787b0990274603ff245d3f40d584b863b15f2d677` |
| [references/swarm-delivery.md](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/references/swarm-delivery.md) | `69f3043ee1ca` | `51c002b9c9457a01b6261cce63b20af23424fc2ca099e3d0061859a3607eade2` |
| [scripts/archimedes.py](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/scripts/archimedes.py) | `69f3043ee1ca` | `2cbaa4361a8ec5b7ef45353c1a59695d5ff042b6fa4ea9ddfd0cbd2435e77ac3` |
| [scripts/false_battery.py](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/scripts/false_battery.py) | `69f3043ee1ca` | `eb7f01dd13c8ca3b73f890e83311ba786084a9254086ccfb844add86262805dd` |
| [scripts/legis_host.py](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/scripts/legis_host.py) | `69f3043ee1ca` | `339c627e36c546498c6601ef7638d91917726142ea63993ed3cfcb53756e75d2` |
| [scripts/parallax.py](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/scripts/parallax.py) | `69f3043ee1ca` | `d8fe8abfec5ff7ff7781c3f64a15a80677dd2d308bcd9b294d44ffcc26115c4f` |
| [scripts/receipts.py](https://github.com/andyfunke/horus/blob/69f3043ee1ca27b807e5a76d2ad421bb9754c153/skills/horus/scripts/receipts.py) | `69f3043ee1ca` | `99d3ef3d54c63a0a4a9e4e10d1669669cabf497fc7d5e30b71c1eb5b7b302fd3` |

</details>


### Pantheon jacquard

Structures specifications as executable rows and dependencies.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/jacquard) · [Revision](https://github.com/andyfunke/jacquard/tree/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 1 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/jacquard/blob/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed/skills/jacquard/SKILL.md) | `5fa4a938a9fd` | `3ec40a6eda252beed9461a3ae04ac444e75d704cf412da83d56fc9bbc17a8ef8` |

</details>


### Pantheon janus

Compares alternative outcomes and counterexamples.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/janus) · [Revision](https://github.com/andyfunke/janus/tree/20d8e39e9b892b6da625be5fa274a851efd22e90)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [CONTRACT.md](https://github.com/andyfunke/janus/blob/20d8e39e9b892b6da625be5fa274a851efd22e90/skills/janus/CONTRACT.md) | `20d8e39e9b89` | `69b87997669fd0969314d94634a6b0136d3334e9debcae0d1fe854b0810e9cbc` |
| [PROCEDURE.md](https://github.com/andyfunke/janus/blob/20d8e39e9b892b6da625be5fa274a851efd22e90/skills/janus/SKILL.md) | `20d8e39e9b89` | `fef1877d4df93f30503ad1190abd4dc541b312bf2c123a39aff4b1c333fb62c3` |

</details>


### Pantheon legis

Compiles the instructions and their execution order.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/Legis) · [Revision](https://github.com/andyfunke/Legis/tree/f4026103a8bf775cec046051342262219f648c8e)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 29 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/SKILL.md) | `f4026103a8bf` | `cb4b892339723bed16caab4adac4009117e8d3b2ec00710afad2b97b5d48d31d` |
| [SKILL.md](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/SKILL.md) | `f4026103a8bf` | `cb4b892339723bed16caab4adac4009117e8d3b2ec00710afad2b97b5d48d31d` |
| [references/Legis.json](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/references/Legis.json) | `f4026103a8bf` | `9e182959565c959adb66064524821da6b7f1bf5dda2301f74ba5f1b81e2fbbef` |
| [references/PROCEDURE.md](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/references/PROCEDURE.md) | `f4026103a8bf` | `3b3bde5f55e489fa72e72eb0a95a879a0f8c106ecf810541c599bd56ad17e5a1` |
| [references/components.md](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/references/components.md) | `f4026103a8bf` | `78e1c574ace3e30b48388866685443efcfe27a347be106e68f8e316bbf9189b0` |
| [references/contracts.json](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/references/contracts.json) | `f4026103a8bf` | `2317bf6f278dcb310e54e3c497af877e4b81bb0b1230d7368f97f93d93e761cf` |
| [scripts/README.md](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/README.md) | `f4026103a8bf` | `bb572193dda596e97be2cdf0fcfb0f251bb8d64a75c29384988839d4d14a6e01` |
| [scripts/audit.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/audit.py) | `f4026103a8bf` | `b407ca33dbf6652859f01d6e78b1a500b79cf710b1faba02c61af418c5a83558` |
| [scripts/backup.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/backup.py) | `f4026103a8bf` | `735cc0a478a5e21958704c584b9b9561c36905852599b7a99adc944387ef9082` |
| [scripts/book.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/book.py) | `f4026103a8bf` | `6560b6258000226fd5d28daf99739785d425c94c821db39853137c66ff0da2b2` |
| [scripts/born.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/born.py) | `f4026103a8bf` | `0a3e77064a617ac86566e943793a4f812fa8f11e41fa5cce90b7eceaf959e1ee` |
| [scripts/contracts_gen.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/contracts_gen.py) | `f4026103a8bf` | `fdef6b85fba33c62b4d6c7065337107f9c9c2e8b89715904f127fedf2440a39b` |
| [scripts/export.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/export.py) | `f4026103a8bf` | `b01b153f66a9e0a3f3bb8defe31404152213ce48100fab41e89788eefc61fba8` |
| [scripts/fetch.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/fetch.py) | `f4026103a8bf` | `e4b4cda423ba5f5d6347ce75ac72d6f48d16e063765f7ca29e5850f65fa8aaf5` |
| [scripts/flow.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/flow.py) | `f4026103a8bf` | `cef0efbdfbbd9cd49da6280e39f4e91337a5e82caad6c3244a20f5dc2188e251` |
| [scripts/flow_py.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/flow_py.py) | `f4026103a8bf` | `503f232ed5043c9836ad441684fc0ed750627c7c546aefbd5a38f963c3889eec` |
| [scripts/flow_ts.mjs](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/flow_ts.mjs) | `f4026103a8bf` | `266a4cff79056fc313b7c20ce3c5b05d64c3b24a1ec6261224bb836388920016` |
| [scripts/index.json](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/index.json) | `f4026103a8bf` | `5b8e42030bc4f13ef142a61c8252e20763bfd7b0a343aca031f782f1009440b1` |
| [scripts/inject.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/inject.py) | `f4026103a8bf` | `cfb63bd9fdba4a33c64096493d0955ee5dd2374d82843a047c029c1e33fe8ef9` |
| [scripts/keys.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/keys.py) | `f4026103a8bf` | `d062df3e0ae177dbd44cd1539ce1221e8b3b32b14a88a831bfa01838ffc27f6b` |
| [scripts/legis.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/legis.py) | `f4026103a8bf` | `bcb42f937d4f7db61c6af54524decd5d4504e71e3dc9cbd227da38035ea5f9f1` |
| [scripts/relock.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/relock.py) | `f4026103a8bf` | `8813622d98ee3834e1c8ab27aa24e8ba3edc8cc954dd32488edf545fb5aa6bc9` |
| [scripts/report.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/report.py) | `f4026103a8bf` | `fd641ca6f99b06fec8038356a57c59d1ecf88c2630e5d92950c39c7ba64853e3` |
| [scripts/run_suite.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/run_suite.py) | `f4026103a8bf` | `24cdaca8e6593d967ed7601c45a1e6261c7620443b3b1a1c976cfb64c77e2017` |
| [scripts/slices.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/slices.py) | `f4026103a8bf` | `fa514cb7ddda9e655deac22b284d5fef5e4e23a0aa35ed7c5fe07c808f103cda` |
| [scripts/spot_heal.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/spot_heal.py) | `f4026103a8bf` | `8b43aed59194e2d495c258ec5c571d20862221c0e38ddb0944c09e7fa11f12df` |
| [scripts/tombstone.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/tombstone.py) | `f4026103a8bf` | `5a9965c2bdabc95807cb6e1c4554a199d20719f93848828585c627a19d7c0137` |
| [scripts/ts_nodes.mjs](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/ts_nodes.mjs) | `f4026103a8bf` | `9659ff5dfbc06bdd5da83505726d627149cf227f7a1ebd8e0dead7d443b60a21` |
| [scripts/walk.py](https://github.com/andyfunke/Legis/blob/f4026103a8bf775cec046051342262219f648c8e/skills/legis/scripts/walk.py) | `f4026103a8bf` | `5f3b82aa0a9631c4badfd9f03bebdf5f48a396f5e2a7162070fe5180fe2118a2` |

</details>


### Pantheon lovelace

Checks intermediate states and compares retained obligations.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/lovelace) · [Revision](https://github.com/andyfunke/lovelace/tree/d4969169c5fc6113706b7add98289396d0b42083)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/SKILL.md) | `d4969169c5fc` | `c808d5eb4f09602cd467b3ec901cf32a03d6835b987bf6bce9e33e47d8164004` |
| [scripts/parallax.py](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/scripts/parallax.py) | `d4969169c5fc` | `d8fe8abfec5ff7ff7781c3f64a15a80677dd2d308bcd9b294d44ffcc26115c4f` |

</details>


### Pantheon reaper

Groups failures for diagnosis in the recovery procedure.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/reaper) · [Revision](https://github.com/andyfunke/reaper/tree/95832e208f9462b1a0853a1596c98b04684850a7)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/reaper/blob/95832e208f9462b1a0853a1596c98b04684850a7/skills/reaper/SKILL.md) | `95832e208f94` | `1fffd52a6cc676c0987a8ab6877a1ff456dd920086906f3723e4b740198f6e7c` |
| [reaper.py](https://github.com/andyfunke/reaper/blob/95832e208f9462b1a0853a1596c98b04684850a7/skills/reaper/reaper.py) | `95832e208f94` | `4328bc12a04886822348d5963869faa95ee8e3a105b2b11405680db420ec3b31` |

</details>


### Pantheon supergit

Links identities, revisions, evidence and replay.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/supergit) · [Revision](https://github.com/andyfunke/supergit/tree/dc2b183b74687e7d7d1891b1ffaec503655ade5f)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [triple-hecate](#pantheon-triple-hecate) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 8 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/SKILL.md) | `dc2b183b7468` | `d4473cef2cd97b61e584202cbe9ba955ffde5d87a42d9116653787bd6b64f6e5` |
| [references/doctrine.md](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/references/doctrine.md) | `dc2b183b7468` | `37c74794b9f4bd445ca11e4f03055365385e39f16a42f08a4f8c9abe482308f3` |
| [scripts/index.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/index.py) | `dc2b183b7468` | `613b872f0ab51d205b8054de7743cc07263a0b672801d4475c7fa84db34f1f94` |
| [scripts/supergit/__init__.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/__init__.py) | `dc2b183b7468` | `deaca0bd31c899d1f5aa70a193185bf8f8fd9344bfa6c0985573e2b20513ea1d` |
| [scripts/supergit/__main__.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/__main__.py) | `dc2b183b7468` | `a3ee425a087120fef4bdc3d0fb9c5e1b292f5c41ce09143b09a9ceb2243a2670` |
| [scripts/supergit/hashing.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/hashing.py) | `dc2b183b7468` | `8c6052c91b058508454c2697d11bfc5ea0846afb481e698a273054e1c608333f` |
| [scripts/supergit/patch.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/patch.py) | `dc2b183b7468` | `e9e08305c8e1bdec9d12eb28ac1b4d74904e3b8f82b93fedb821ae006754fd5b` |
| [scripts/supergit/replay.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/replay.py) | `dc2b183b7468` | `531fd609e37009ec07d0dd77ac0955ecbbcdf19283f34b3d139524ea43de7ca0` |

</details>


### Pantheon triple-hecate

Enumerates cases and tests which obligations are necessary.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/triple-hecate) · [Revision](https://github.com/andyfunke/triple-hecate/tree/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [trismegistus](#pantheon-trismegistus)

<details>
<summary>Inspect all 16 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/SKILL.md) | `e3e8ad786ef2` | `b0c53063adada6c06f0bad8237eca75ffab9657922e72290f38f2dc78a59325a` |
| [SUPERGIT.md](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/SKILL.md) | `dc2b183b7468` | `d4473cef2cd97b61e584202cbe9ba955ffde5d87a42d9116653787bd6b64f6e5` |
| [assets/cell-catalogue.tsv](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/assets/cell-catalogue.tsv) | `e3e8ad786ef2` | `9aa67bae3a90f9f31d7ea87b843ff1d94ec42bbd68ce716f9fd054df132549be` |
| [references/doctrine.md](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/references/doctrine.md) | `dc2b183b7468` | `37c74794b9f4bd445ca11e4f03055365385e39f16a42f08a4f8c9abe482308f3` |
| [references/legacy/ecta-spec.md](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/references/legacy/ecta-spec.md) | `e3e8ad786ef2` | `7573689e9616e7122e20b7c42400bd8b8089679b778ae30610c0e0b61044e4ac` |
| [references/legacy/three-tier-doctrine.md](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/references/legacy/three-tier-doctrine.md) | `e3e8ad786ef2` | `97194d0030b4f6979a9ab232dd199f7ed40931f3dd27d8272481484324215b03` |
| [references/triple_hecate.md](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/references/triple_hecate.md) | `e3e8ad786ef2` | `a8714643eb6bfd6dc94466801129f799fa871924f4a10697c2f03affdf533566` |
| [scripts/build_cell_catalogue.py](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/scripts/build_cell_catalogue.py) | `e3e8ad786ef2` | `bf1f23252fc56a0195307835f9ebc51beed4f31e2842039a933f25d528dedad9` |
| [scripts/hecate_hash.py](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/scripts/hecate_hash.py) | `e3e8ad786ef2` | `aba3fe0dbd7dc16676828b11626966526d1507e5547a7c61aa39278454cf3248` |
| [scripts/index.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/index.py) | `dc2b183b7468` | `613b872f0ab51d205b8054de7743cc07263a0b672801d4475c7fa84db34f1f94` |
| [scripts/supergit/__init__.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/__init__.py) | `dc2b183b7468` | `deaca0bd31c899d1f5aa70a193185bf8f8fd9344bfa6c0985573e2b20513ea1d` |
| [scripts/supergit/__main__.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/__main__.py) | `dc2b183b7468` | `a3ee425a087120fef4bdc3d0fb9c5e1b292f5c41ce09143b09a9ceb2243a2670` |
| [scripts/supergit/hashing.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/hashing.py) | `dc2b183b7468` | `8c6052c91b058508454c2697d11bfc5ea0846afb481e698a273054e1c608333f` |
| [scripts/supergit/patch.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/patch.py) | `dc2b183b7468` | `e9e08305c8e1bdec9d12eb28ac1b4d74904e3b8f82b93fedb821ae006754fd5b` |
| [scripts/supergit/replay.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/replay.py) | `dc2b183b7468` | `531fd609e37009ec07d0dd77ac0955ecbbcdf19283f34b3d139524ea43de7ca0` |
| [supergit.json](https://github.com/andyfunke/triple-hecate/blob/e3e8ad786ef28187a4db7a78c5d70cdd1669ddfa/skills/triple-hecate/supergit.json) | `e3e8ad786ef2` | `5b2e3b8f5475be08f383a00a5c4d66accadf80287f4ee62561b145346c8cc1fd` |

</details>


### Pantheon trismegistus

Turns a promise into duties and checks whether the evidence recovers them.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#pantheon-map) · [Repository](https://github.com/andyfunke/trismegistus) · [Revision](https://github.com/andyfunke/trismegistus/tree/61ce86bb7615652c2f017b273d209e9a63ff09a6)

[ariadne](#pantheon-ariadne) · [canary](#pantheon-canary) · [chiron-ledgers](#pantheon-chiron-ledgers) · [horus](#pantheon-horus) · [jacquard](#pantheon-jacquard) · [janus](#pantheon-janus) · [legis](#pantheon-legis) · [lovelace](#pantheon-lovelace) · [reaper](#pantheon-reaper) · [supergit](#pantheon-supergit) · [triple-hecate](#pantheon-triple-hecate)

<details>
<summary>Inspect all 12 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/trismegistus/blob/61ce86bb7615652c2f017b273d209e9a63ff09a6/skills/trismegistus/SKILL.md) | `61ce86bb7615` | `0f033b94f06c89e054beabeca3f9907738c752820b5a3a1b48f1d974c138fbb7` |
| [SUPERGIT.md](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/SKILL.md) | `dc2b183b7468` | `d4473cef2cd97b61e584202cbe9ba955ffde5d87a42d9116653787bd6b64f6e5` |
| [references/doctrine.md](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/references/doctrine.md) | `dc2b183b7468` | `37c74794b9f4bd445ca11e4f03055365385e39f16a42f08a4f8c9abe482308f3` |
| [references/trismegistus.md](https://github.com/andyfunke/trismegistus/blob/61ce86bb7615652c2f017b273d209e9a63ff09a6/skills/trismegistus/references/trismegistus.md) | `61ce86bb7615` | `bb11f0a5a13be10a2eebc59803b1e1de94769390ddfde9e8e06354a26050888b` |
| [scripts/index.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/index.py) | `dc2b183b7468` | `613b872f0ab51d205b8054de7743cc07263a0b672801d4475c7fa84db34f1f94` |
| [scripts/supergit/__init__.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/__init__.py) | `dc2b183b7468` | `deaca0bd31c899d1f5aa70a193185bf8f8fd9344bfa6c0985573e2b20513ea1d` |
| [scripts/supergit/__main__.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/__main__.py) | `dc2b183b7468` | `a3ee425a087120fef4bdc3d0fb9c5e1b292f5c41ce09143b09a9ceb2243a2670` |
| [scripts/supergit/hashing.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/hashing.py) | `dc2b183b7468` | `8c6052c91b058508454c2697d11bfc5ea0846afb481e698a273054e1c608333f` |
| [scripts/supergit/patch.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/patch.py) | `dc2b183b7468` | `e9e08305c8e1bdec9d12eb28ac1b4d74904e3b8f82b93fedb821ae006754fd5b` |
| [scripts/supergit/replay.py](https://github.com/andyfunke/supergit/blob/dc2b183b74687e7d7d1891b1ffaec503655ade5f/skills/supergit/scripts/supergit/replay.py) | `dc2b183b7468` | `531fd609e37009ec07d0dd77ac0955ecbbcdf19283f34b3d139524ea43de7ca0` |
| [scripts/trismegistus_hash.py](https://github.com/andyfunke/trismegistus/blob/61ce86bb7615652c2f017b273d209e9a63ff09a6/skills/trismegistus/scripts/trismegistus_hash.py) | `61ce86bb7615` | `a8a2717aadd4d819befd20dd517daf43ed0976c49179aa84546b5b2dc488bcf4` |
| [supergit.json](https://github.com/andyfunke/trismegistus/blob/61ce86bb7615652c2f017b273d209e9a63ff09a6/skills/trismegistus/supergit.json) | `61ce86bb7615` | `5b2e3b8f5475be08f383a00a5c4d66accadf80287f4ee62561b145346c8cc1fd` |

</details>

## Mechanical map

14 modules · 123 registered files · [Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Install procedure](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/references/INSTALL.md) · [Exact lock](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/references/constellation-lock.json)

| Module | Role | Purpose | Pinned entry |
|---|---|---|---|
| [archimedes](#mechanical-archimedes) | Object | Tracks test obligations and their witnesses. | [Read source](https://github.com/andyfunke/archimedes/blob/678a90a7b8774a9c56cc4d1f026b7c4f69f78919/README.md) |
| [ariadne](#mechanical-ariadne) | Patron / procedure | Investigates a stopped run using its evidence. | [Read source](https://github.com/andyfunke/ariadne/blob/33f81c6756d8c054c4f97d40ffe2bb2d2535eeb0/skills/ariadne/SKILL.md) |
| [chiron-ledgers](#mechanical-chiron-ledgers) | Object | Records events and telemetry. | [Read source](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/SKILL.md) |
| [codegen](#mechanical-codegen) | Object | Builds candidate code from the rows. | [Read source](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/README.md) |
| [horus](#mechanical-horus) | Supervisor | Schedules ready work, collects receipts and checks the assembled result. | [Read source](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/SKILL.md) |
| [jacquard](#mechanical-jacquard) | Patron / procedure | Structures specifications as executable rows and dependencies. | [Read source](https://github.com/andyfunke/jacquard/blob/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed/skills/jacquard/SKILL.md) |
| [janus](#mechanical-janus) | Patron / procedure | Compares alternative outcomes and counterexamples. | [Read source](https://github.com/andyfunke/janus/blob/fc68899c7bec3ebd21ea911a0a5c3ba883100f94/skills/janus/SKILL.md) |
| [legis](#mechanical-legis) | Patron / procedure | Compiles the instructions and their execution order. | [Read source](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/SKILL.md) |
| [lovelace](#mechanical-lovelace) | Patron / procedure | Checks intermediate states and compares retained obligations. | [Read source](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/SKILL.md) |
| [oraclecompiler](#mechanical-oraclecompiler) | Object | Compiles expected observations for checking results. | [Read source](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/README.md) |
| [supergit](#mechanical-supergit) | Object | Links identities, revisions, evidence and replay. | [Read source](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/SKILL.md) |
| [testgen](#mechanical-testgen) | Object | Generates tests from admitted rows. | [Read source](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/README.md) |
| [triple-hecate](#mechanical-triple-hecate) | Patron / procedure | Enumerates cases and tests which obligations are necessary. | [Read source](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/SKILL.md) |
| [trismegistus](#mechanical-trismegistus) | Patron / procedure | Turns a promise into duties and checks whether the evidence recovers them. | [Read source](https://github.com/andyfunke/trismegistus/blob/1edc943df33cb28ff9147183e79ea727198ddf48/skills/trismegistus/SKILL.md) |

### Mechanical archimedes

Tracks test obligations and their witnesses.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/archimedes) · [Revision](https://github.com/andyfunke/archimedes/tree/678a90a7b8774a9c56cc4d1f026b7c4f69f78919)

[ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 5 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [README.md](https://github.com/andyfunke/archimedes/blob/678a90a7b8774a9c56cc4d1f026b7c4f69f78919/README.md) | `678a90a7b877` | `76d9c9eeea0b577b3294e7a58f17a402a132ea0e82bee971a1513e6ce2a50d98` |
| [archimedes.py](https://github.com/andyfunke/archimedes/blob/678a90a7b8774a9c56cc4d1f026b7c4f69f78919/archimedes.py) | `678a90a7b877` | `e1dca911ec0060c5183b594e6fb5c4c8713cc263fe545e4bc198ad791a11286f` |
| [crown.py](https://github.com/andyfunke/archimedes/blob/678a90a7b8774a9c56cc4d1f026b7c4f69f78919/crown.py) | `678a90a7b877` | `062dfc3c68c25ce2ef4ed378f974c015b03dc20abeba189f9a8c8d8b91052be1` |
| [superlative_testgen.md](https://github.com/andyfunke/archimedes/blob/678a90a7b8774a9c56cc4d1f026b7c4f69f78919/superlative_testgen.md) | `678a90a7b877` | `04bd0268e7b41d14c418f11bcac0385f0a2bee61b0c73038ec5c9e1c45c6231d` |
| [test_archimedes.py](https://github.com/andyfunke/archimedes/blob/678a90a7b8774a9c56cc4d1f026b7c4f69f78919/test_archimedes.py) | `678a90a7b877` | `385e8c5b53e2d0e50a260bf01eb804ac7b52498c8ccbaea57381750740a5966a` |

</details>


### Mechanical ariadne

Investigates a stopped run using its evidence.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/ariadne) · [Revision](https://github.com/andyfunke/ariadne/tree/33f81c6756d8c054c4f97d40ffe2bb2d2535eeb0)

[archimedes](#mechanical-archimedes) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 1 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/ariadne/blob/33f81c6756d8c054c4f97d40ffe2bb2d2535eeb0/skills/ariadne/SKILL.md) | `33f81c6756d8` | `37c517d250137d476eea8498b84b6f7f2067e84fd220c507b409b022e8f0bc05` |

</details>


### Mechanical chiron-ledgers

Records events and telemetry.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/horus) · [Revision](https://github.com/andyfunke/horus/tree/46957049853a02d2de0da3470586bb647037a079)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 4 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/SKILL.md) | `46957049853a` | `db0bdcd77087588a235caf4df4c8a6d6107eb8d38e6592db1c96362ec7843802` |
| [references/schema.md](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/references/schema.md) | `46957049853a` | `8bf539ec57bc19a268d2bdefa7d84d5802dd3fa3dc6a0fb3cec14969d9d16d3e` |
| [scripts/chiron_ledgers.py](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/scripts/chiron_ledgers.py) | `46957049853a` | `41b8a87128cacedeb1999d918a171f36faf8c4cf09c76afe45d90ec4bdf2acef` |
| [tests/test_chiron_ledgers.py](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/tests/test_chiron_ledgers.py) | `46957049853a` | `c7bf20ef920778cbf974fcc84c111f5f3c4a2790916e48decf01d54b212b7761` |

</details>


### Mechanical codegen

Builds candidate code from the rows.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/codegen) · [Revision](https://github.com/andyfunke/codegen/tree/0781f54c02a9a1fa36d65cc1327aea4e6db229a5)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 11 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [README.md](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/README.md) | `0781f54c02a9` | `bf00e80ab5060e292649e0f25da693c625a7f09d11d033e5ffee79a078e43db8` |
| [emit/__init__.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/emit/__init__.py) | `0781f54c02a9` | `4db523f0529c02d51f5750c6674a057b1500f772e6f3500bdd2ff0118352881b` |
| [emit/html.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/emit/html.py) | `0781f54c02a9` | `29a5fe389a9da4e75629761a9b875e10fecdb0c451c07a8ed5ad753b299bce07` |
| [emit/python.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/emit/python.py) | `0781f54c02a9` | `1d7f7ca44cf5d8c98fd31fd3416014d97965c15cd81d4b1b486808191320b568` |
| [emit/typescript.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/emit/typescript.py) | `0781f54c02a9` | `731298157bcf30e2f7517a9bb70ed0c3842400c77884a3ed82336f1d3647d2da` |
| [engine.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/engine.py) | `0781f54c02a9` | `304581b83652abaa82e04071a735ea4f18913db9a08ba9d2accfded3ba868824` |
| [lang/__init__.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/lang/__init__.py) | `0781f54c02a9` | `25a68433018a56b1cad5a1a846bc615aa9c1de9257e52e084b01205caf7e1cea` |
| [lang/html.json](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/lang/html.json) | `0781f54c02a9` | `a8af337c3e175de84424984772b33679dc29a7444c7826bc3dad4e5412f73686` |
| [lang/pieces.mjs](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/lang/pieces.mjs) | `0781f54c02a9` | `78cd703294352e9b2e626151cae2b51bf711298b8231975c67da2cc52d75b266` |
| [lang/pieces.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/lang/pieces.py) | `0781f54c02a9` | `f6d78dd1ddc4276f07b7012db2b44a0652033d48026389cc64aea18989787dd7` |
| [lang/typescript.py](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/lang/typescript.py) | `0781f54c02a9` | `01c89aa3f9d0b46830dc03da660fd0d89d3191236aba19eeb3ae433ce03ba66e` |

</details>


### Mechanical horus

Schedules ready work, collects receipts and checks the assembled result.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/horus) · [Revision](https://github.com/andyfunke/horus/tree/80813ea3f6705197e3c248b7c2582172a204e83d)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 15 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/SKILL.md) | `80813ea3f670` | `f72b2aeb94a747a28c490adf1b210bf721c302a5d401a5bc93650e8eb17741fa` |
| [pin-lock.json](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/pin-lock.json) | `80813ea3f670` | `0c8b0d6502f2384713b0bb167d848181a889c4e0861078b6888aa23616ead03b` |
| [references/agent-execution.md](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/references/agent-execution.md) | `80813ea3f670` | `3488819c5eb961ade64829848ee4b99684028c4e24c01d6a9884d6c216762c18` |
| [references/genesis-round.md](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/references/genesis-round.md) | `80813ea3f670` | `c4631489423d2ca98ffa24ded973b7372fde484ae5fd61d282aa81eee43cfdd9` |
| [references/legis.md](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/references/legis.md) | `80813ea3f670` | `98a68479961be64166e2a09b484c2b26726869436a7829ba7275878b92d39bf3` |
| [references/panoptic.md](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/references/panoptic.md) | `80813ea3f670` | `83721cb629ae793a5c76bbaeea0e29b48ca5effff07591726bdefe01a8ac9809` |
| [references/swarm-delivery.md](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/references/swarm-delivery.md) | `80813ea3f670` | `77ddfb15d495598e3abe53a3b8f541d707477e6f88ffe105356c2cef72af0c7b` |
| [scripts/archimedes.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/archimedes.py) | `80813ea3f670` | `2cbaa4361a8ec5b7ef45353c1a59695d5ff042b6fa4ea9ddfd0cbd2435e77ac3` |
| [scripts/engines.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/engines.py) | `80813ea3f670` | `40039818820a31f13d34c247bae99714b13a3d2dc49d8eb8ca7528ed5eb3d438` |
| [scripts/false_battery.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/false_battery.py) | `80813ea3f670` | `ea0064d3bb0160bd5e53efcdfbde2d394b80b37872a77111af9a1e4f560a7236` |
| [scripts/legis_host.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/legis_host.py) | `80813ea3f670` | `3dce2d052552b69921d9f9cdbd6f12ed84da5bd63ee0dabdf6bf1e36d8f788b1` |
| [scripts/parallax.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/parallax.py) | `80813ea3f670` | `d8fe8abfec5ff7ff7781c3f64a15a80677dd2d308bcd9b294d44ffcc26115c4f` |
| [scripts/receipts.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/receipts.py) | `80813ea3f670` | `3005950fa4dff058ebec930bd46c336d342c4d0b6499089216f60f1d889802e3` |
| [scripts/scheduler.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/scheduler.py) | `80813ea3f670` | `c178578ddbc44c9b46a32539ce48aa14ef10cbdd9079b7b5eec89b1e6b79de7b` |
| [scripts/two_testgens.py](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/scripts/two_testgens.py) | `80813ea3f670` | `fde4e7492b380ad9d3ddab0b19eccb8f488ba262845e2d34bd48085a3db335f1` |

</details>


### Mechanical jacquard

Structures specifications as executable rows and dependencies.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/jacquard) · [Revision](https://github.com/andyfunke/jacquard/tree/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 1 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/jacquard/blob/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed/skills/jacquard/SKILL.md) | `5fa4a938a9fd` | `3ec40a6eda252beed9461a3ae04ac444e75d704cf412da83d56fc9bbc17a8ef8` |

</details>


### Mechanical janus

Compares alternative outcomes and counterexamples.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/janus) · [Revision](https://github.com/andyfunke/janus/tree/fc68899c7bec3ebd21ea911a0a5c3ba883100f94)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [CONTRACT.md](https://github.com/andyfunke/janus/blob/fc68899c7bec3ebd21ea911a0a5c3ba883100f94/skills/janus/CONTRACT.md) | `fc68899c7bec` | `3babcc2942df96bffdccd2d26c565f1275c1d87bf0f875b19e6596392fd44a29` |
| [PROCEDURE.md](https://github.com/andyfunke/janus/blob/fc68899c7bec3ebd21ea911a0a5c3ba883100f94/skills/janus/SKILL.md) | `fc68899c7bec` | `6698b0d739a074e75560738872cdb4db96b653f6985f027599d0b0e8b27226c2` |

</details>


### Mechanical legis

Compiles the instructions and their execution order.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/Legis) · [Revision](https://github.com/andyfunke/Legis/tree/521293b8323907ac6a57470984561ccf6411cf9c)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 31 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/SKILL.md) | `521293b83239` | `cb4b892339723bed16caab4adac4009117e8d3b2ec00710afad2b97b5d48d31d` |
| [SKILL.md](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/SKILL.md) | `521293b83239` | `cb4b892339723bed16caab4adac4009117e8d3b2ec00710afad2b97b5d48d31d` |
| [references/Legis.json](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/references/Legis.json) | `521293b83239` | `1cf6efc3a2157c998a8f8a542f0dda3620e9caed79e62fe4b026e0fb2adf60f9` |
| [references/PROCEDURE.md](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/references/PROCEDURE.md) | `521293b83239` | `91e0c72b309d9e3c21a63dd053b2b9e7a4ecc21661370709cbb1cc65f58bd06f` |
| [references/components.md](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/references/components.md) | `521293b83239` | `4e8eea449d4a995548d331ca4cc1ca42ee6171452341af21f3343af9cedee373` |
| [references/contracts.json](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/references/contracts.json) | `521293b83239` | `99983e2094edd76fe04c42d1dad1aa1ae9887fd7e43e871b870432055e4b2cc1` |
| [scripts/README.md](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/README.md) | `521293b83239` | `f88fe87bd1f777974bf2437c04da488460a10ec1b6795b45a72bfd8af4b29d95` |
| [scripts/audit.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/audit.py) | `521293b83239` | `3c05279c0ddd97faf72e978444e606d5d316d6203e9435aaaa07a7581311180f` |
| [scripts/backup.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/backup.py) | `521293b83239` | `7e5d54ad4be4af1ee03f00e981d1f8b896a0c13dda88aff377ed7a1f0a942dfb` |
| [scripts/book.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/book.py) | `521293b83239` | `ca1c61534af3776fa78c488edf2b0ea34d9a4b02465470ca732e15e4108f5ea9` |
| [scripts/contracts_gen.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/contracts_gen.py) | `521293b83239` | `bb85fdff3f0ecf0816332cb35721881751588467afdfce8c4709975b0a5ec995` |
| [scripts/declarants.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/declarants.py) | `521293b83239` | `2b3e9294316ed5e9b7f5c8079e6327a6287ef547b9a914b361a5950026c02d2f` |
| [scripts/english.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/english.py) | `521293b83239` | `e79e67425c433640ea3212ee0b2fac3dcf40eabaaa77c42d189385f2d51a8d20` |
| [scripts/export.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/export.py) | `521293b83239` | `62539422dc23877e4f5d443afe8b73c5a05cddadf53aab7f0e68062913963e83` |
| [scripts/fetch.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/fetch.py) | `521293b83239` | `e4b4cda423ba5f5d6347ce75ac72d6f48d16e063765f7ca29e5850f65fa8aaf5` |
| [scripts/holes.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/holes.py) | `521293b83239` | `3700b3c911fd9fbc599109f8956b67209ab0eccab19e276f6305b591809b449d` |
| [scripts/index.json](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/index.json) | `521293b83239` | `4336a0794cc574bf4113f41be0ef76295edeba2e497409263dcc4986061911eb` |
| [scripts/inject.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/inject.py) | `521293b83239` | `cfb63bd9fdba4a33c64096493d0955ee5dd2374d82843a047c029c1e33fe8ef9` |
| [scripts/keys.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/keys.py) | `521293b83239` | `00c1663cf1407dede111be13096b7ac1bc1928ce7d3a6a9c77fca429e72344f7` |
| [scripts/legis.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/legis.py) | `521293b83239` | `3f0a98b416f7d65c882f6c145c9512e4d59681646387acf194da4fdd1edf5a13` |
| [scripts/locate.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/locate.py) | `521293b83239` | `59bc3ee7d2cdf9bd87ff157cb0def3960397e5d6a760358388167ec806a65377` |
| [scripts/relock.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/relock.py) | `521293b83239` | `825c749451ace8f00bfb7b4308cc0f0ce7bf15dccd2956fbceb97cd2db6e4794` |
| [scripts/report.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/report.py) | `521293b83239` | `47872593b365f85428347e42b111c7a1ede3f49670baa37a6e1ffbbd7362c380` |
| [scripts/run_suite.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/run_suite.py) | `521293b83239` | `414587aaaad7c3c223f21e0b519573f85c9f6220fd53fac18a42de8700c00135` |
| [scripts/slices.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/slices.py) | `521293b83239` | `e6c0d4d7ddf274f7b3bf9ab60e814589073334e43da65b5c2ecc5e18252bd8f0` |
| [scripts/switch.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/switch.py) | `521293b83239` | `9fef505d46f6831ccdf83845343e18c26d6b3da222f0c654ddff859cee064e4a` |
| [scripts/testgen.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/testgen.py) | `521293b83239` | `c9f362e795a523539c9e98f93ff63334971a6c8e38dad2010f417226f8926505` |
| [scripts/tombstone.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/tombstone.py) | `521293b83239` | `c88d152e3c5d9e97e1f1cfbbc6901ed8593bf30c2f67f10a872c81760ce112e1` |
| [scripts/ts_nodes.mjs](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/ts_nodes.mjs) | `521293b83239` | `9ba9ad43020dab4ac5353e977d2010e04821853f42dac8036ed65a547e60a22a` |
| [scripts/versions.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/versions.py) | `521293b83239` | `d79061efb14b313389a8ac1ef5df9151ddf3b574b00cb2ed2e24d780b9a7d0e6` |
| [scripts/walk.py](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/scripts/walk.py) | `521293b83239` | `5f3b82aa0a9631c4badfd9f03bebdf5f48a396f5e2a7162070fe5180fe2118a2` |

</details>


### Mechanical lovelace

Checks intermediate states and compares retained obligations.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/lovelace) · [Revision](https://github.com/andyfunke/lovelace/tree/d4969169c5fc6113706b7add98289396d0b42083)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/SKILL.md) | `d4969169c5fc` | `c808d5eb4f09602cd467b3ec901cf32a03d6835b987bf6bce9e33e47d8164004` |
| [scripts/parallax.py](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/scripts/parallax.py) | `d4969169c5fc` | `d8fe8abfec5ff7ff7781c3f64a15a80677dd2d308bcd9b294d44ffcc26115c4f` |

</details>


### Mechanical oraclecompiler

Compiles expected observations for checking results.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/oracle-compiler) · [Revision](https://github.com/andyfunke/oracle-compiler/tree/3052c17a93e015ebda8159e620239a1fdfa383f6)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 8 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [README.md](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/README.md) | `3052c17a93e0` | `48e744acf87e93e9cc528dd9ffa7e0dcc6ea1ecc33dc55231e3fa3096481f96a` |
| [emit/__init__.py](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/emit/__init__.py) | `3052c17a93e0` | `4db523f0529c02d51f5750c6674a057b1500f772e6f3500bdd2ff0118352881b` |
| [emit/repair.py](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/emit/repair.py) | `3052c17a93e0` | `9d7c26b676a2f7b72adac25763c1485ac2c1b354499cc1031ebbbc767d7f802c` |
| [engine.py](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/engine.py) | `3052c17a93e0` | `304581b83652abaa82e04071a735ea4f18913db9a08ba9d2accfded3ba868824` |
| [lang/__init__.py](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/lang/__init__.py) | `3052c17a93e0` | `e025d901013ae577edf113944f156c81731e768b57514f8093f962ad9afc9d4d` |
| [lang/python.py](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/lang/python.py) | `3052c17a93e0` | `d4f51e741e4bc22210671726d8c148551672d3a7e9323ba8677ba84c77aa7fb8` |
| [lang/typescript.mjs](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/lang/typescript.mjs) | `3052c17a93e0` | `0327b8b1c2e9c15bdbdaaf4a157ed5f70709479550cbfc7ffeecb6ac5576ff03` |
| [lang/typescript.py](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/lang/typescript.py) | `3052c17a93e0` | `95b7fc6d3fa213159594bae246becb5ba9bce29d2b09574c40d3c3a8dbcb914d` |

</details>


### Mechanical supergit

Links identities, revisions, evidence and replay.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/supergit) · [Revision](https://github.com/andyfunke/supergit/tree/fe0e965351efcf8777651894783e77f3f55f4c85)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 8 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/SKILL.md) | `fe0e965351ef` | `c223bd3afc5d020289c970274848f08c3c11f9595eec74fc2d270378fd248875` |
| [references/doctrine.md](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/references/doctrine.md) | `fe0e965351ef` | `97614e7dfac2074d5d135605e36e9fe4fb0ba103dace7e54684c5739d700a435` |
| [scripts/index.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/index.py) | `fe0e965351ef` | `613b872f0ab51d205b8054de7743cc07263a0b672801d4475c7fa84db34f1f94` |
| [scripts/supergit/__init__.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/__init__.py) | `fe0e965351ef` | `c77717d1b677385dc554513be8333247922a54785e82ceaffad303a5ef12979c` |
| [scripts/supergit/__main__.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/__main__.py) | `fe0e965351ef` | `a3ee425a087120fef4bdc3d0fb9c5e1b292f5c41ce09143b09a9ceb2243a2670` |
| [scripts/supergit/hashing.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/hashing.py) | `fe0e965351ef` | `17acf3eaeefcce9f31b8d9e47c76561565a36b9751ab47823b61759b0b0256c5` |
| [scripts/supergit/patch.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/patch.py) | `fe0e965351ef` | `2863bed37e4b8fef0c10fb92280a9baf46f91e9bb3bcb5781ee338b0e0052f6b` |
| [scripts/supergit/replay.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/replay.py) | `fe0e965351ef` | `43e9c6c1f9f35af989f0bad4c82062e374e1692f7e4fa758b5dacbe61037a144` |

</details>


### Mechanical testgen

Generates tests from admitted rows.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/testgen) · [Revision](https://github.com/andyfunke/testgen/tree/4fc3dd4974e0292bd7d015bd44fdc545569ab418)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [triple-hecate](#mechanical-triple-hecate) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 7 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [README.md](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/README.md) | `4fc3dd4974e0` | `d38bcc99e44e90c63d70f309a427cba37e804c5f19e8cd14b9b11b7ba049cbdc` |
| [built.py](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/built.py) | `4fc3dd4974e0` | `5a6a13cf723950f8d1264010191ea58419608cc5d5b3429ebe726e4aac16ff3b` |
| [emit/__init__.py](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/emit/__init__.py) | `4fc3dd4974e0` | `4db523f0529c02d51f5750c6674a057b1500f772e6f3500bdd2ff0118352881b` |
| [emit/tests.py](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/emit/tests.py) | `4fc3dd4974e0` | `3b7ba8bc309b5fd22d9f2d0b3bda933157440fd11f94b77968668d10b6a1af46` |
| [enclosure.py](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/enclosure.py) | `4fc3dd4974e0` | `91adb0f4847a715b9ff13a890a94d1240307945996a4155832f7d92d10206dea` |
| [engine.py](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/engine.py) | `4fc3dd4974e0` | `304581b83652abaa82e04071a735ea4f18913db9a08ba9d2accfded3ba868824` |
| [mechanical.py](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/mechanical.py) | `4fc3dd4974e0` | `978c88fd274c00648aeb375ab5f52f30a10672270f495ae93ea503d0a3a3f6b9` |

</details>


### Mechanical triple-hecate

Enumerates cases and tests which obligations are necessary.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/triple-hecate) · [Revision](https://github.com/andyfunke/triple-hecate/tree/0857ec73b20a43ad9787dc6544cf699b3d752605)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [trismegistus](#mechanical-trismegistus)

<details>
<summary>Inspect all 16 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/SKILL.md) | `0857ec73b20a` | `b0c53063adada6c06f0bad8237eca75ffab9657922e72290f38f2dc78a59325a` |
| [SUPERGIT.md](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/SKILL.md) | `fe0e965351ef` | `c223bd3afc5d020289c970274848f08c3c11f9595eec74fc2d270378fd248875` |
| [assets/cell-catalogue.tsv](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/assets/cell-catalogue.tsv) | `0857ec73b20a` | `a6ae920b26ba2d6ffb1e340fad9abc36eaf32d970c96d7679a162dbe1c8e9771` |
| [references/doctrine.md](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/references/doctrine.md) | `fe0e965351ef` | `97614e7dfac2074d5d135605e36e9fe4fb0ba103dace7e54684c5739d700a435` |
| [references/legacy/ecta-spec.md](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/references/legacy/ecta-spec.md) | `0857ec73b20a` | `7573689e9616e7122e20b7c42400bd8b8089679b778ae30610c0e0b61044e4ac` |
| [references/legacy/three-tier-doctrine.md](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/references/legacy/three-tier-doctrine.md) | `0857ec73b20a` | `97194d0030b4f6979a9ab232dd199f7ed40931f3dd27d8272481484324215b03` |
| [references/triple_hecate.md](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/references/triple_hecate.md) | `0857ec73b20a` | `a1a15e4362e44ed2d4ced31c433cfc481c3013c71931a4128b2bb245f9a1c227` |
| [scripts/build_cell_catalogue.py](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/scripts/build_cell_catalogue.py) | `0857ec73b20a` | `9d7889ff492d7800a5fd01e01139711398b09373e037f7e0b0ab29ff3fc617f6` |
| [scripts/hecate_hash.py](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/scripts/hecate_hash.py) | `0857ec73b20a` | `aba3fe0dbd7dc16676828b11626966526d1507e5547a7c61aa39278454cf3248` |
| [scripts/index.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/index.py) | `fe0e965351ef` | `613b872f0ab51d205b8054de7743cc07263a0b672801d4475c7fa84db34f1f94` |
| [scripts/supergit/__init__.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/__init__.py) | `fe0e965351ef` | `c77717d1b677385dc554513be8333247922a54785e82ceaffad303a5ef12979c` |
| [scripts/supergit/__main__.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/__main__.py) | `fe0e965351ef` | `a3ee425a087120fef4bdc3d0fb9c5e1b292f5c41ce09143b09a9ceb2243a2670` |
| [scripts/supergit/hashing.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/hashing.py) | `fe0e965351ef` | `17acf3eaeefcce9f31b8d9e47c76561565a36b9751ab47823b61759b0b0256c5` |
| [scripts/supergit/patch.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/patch.py) | `fe0e965351ef` | `2863bed37e4b8fef0c10fb92280a9baf46f91e9bb3bcb5781ee338b0e0052f6b` |
| [scripts/supergit/replay.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/replay.py) | `fe0e965351ef` | `43e9c6c1f9f35af989f0bad4c82062e374e1692f7e4fa758b5dacbe61037a144` |
| [supergit.json](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/supergit.json) | `0857ec73b20a` | `5b2e3b8f5475be08f383a00a5c4d66accadf80287f4ee62561b145346c8cc1fd` |

</details>


### Mechanical trismegistus

Turns a promise into duties and checks whether the evidence recovers them.

[Wrapper](https://github.com/andyfunke/constellation/blob/f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a/skills/chiron-constellation/SKILL.md) · [Register](#mechanical-map) · [Repository](https://github.com/andyfunke/trismegistus) · [Revision](https://github.com/andyfunke/trismegistus/tree/1edc943df33cb28ff9147183e79ea727198ddf48)

[archimedes](#mechanical-archimedes) · [ariadne](#mechanical-ariadne) · [chiron-ledgers](#mechanical-chiron-ledgers) · [codegen](#mechanical-codegen) · [horus](#mechanical-horus) · [jacquard](#mechanical-jacquard) · [janus](#mechanical-janus) · [legis](#mechanical-legis) · [lovelace](#mechanical-lovelace) · [oraclecompiler](#mechanical-oraclecompiler) · [supergit](#mechanical-supergit) · [testgen](#mechanical-testgen) · [triple-hecate](#mechanical-triple-hecate)

<details>
<summary>Inspect all 12 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/trismegistus/blob/1edc943df33cb28ff9147183e79ea727198ddf48/skills/trismegistus/SKILL.md) | `1edc943df33c` | `f1626f919d92ce33504ca435a11a0a35c9f2878b30a86d97ac162466eb63759a` |
| [SUPERGIT.md](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/SKILL.md) | `fe0e965351ef` | `c223bd3afc5d020289c970274848f08c3c11f9595eec74fc2d270378fd248875` |
| [references/doctrine.md](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/references/doctrine.md) | `fe0e965351ef` | `97614e7dfac2074d5d135605e36e9fe4fb0ba103dace7e54684c5739d700a435` |
| [references/trismegistus.md](https://github.com/andyfunke/trismegistus/blob/1edc943df33cb28ff9147183e79ea727198ddf48/skills/trismegistus/references/trismegistus.md) | `1edc943df33c` | `21a6dff026fb79574746d38706ee8e4e018fc96c7f77755fb5f1df4d2dc3890b` |
| [scripts/index.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/index.py) | `fe0e965351ef` | `613b872f0ab51d205b8054de7743cc07263a0b672801d4475c7fa84db34f1f94` |
| [scripts/supergit/__init__.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/__init__.py) | `fe0e965351ef` | `c77717d1b677385dc554513be8333247922a54785e82ceaffad303a5ef12979c` |
| [scripts/supergit/__main__.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/__main__.py) | `fe0e965351ef` | `a3ee425a087120fef4bdc3d0fb9c5e1b292f5c41ce09143b09a9ceb2243a2670` |
| [scripts/supergit/hashing.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/hashing.py) | `fe0e965351ef` | `17acf3eaeefcce9f31b8d9e47c76561565a36b9751ab47823b61759b0b0256c5` |
| [scripts/supergit/patch.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/patch.py) | `fe0e965351ef` | `2863bed37e4b8fef0c10fb92280a9baf46f91e9bb3bcb5781ee338b0e0052f6b` |
| [scripts/supergit/replay.py](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/scripts/supergit/replay.py) | `fe0e965351ef` | `43e9c6c1f9f35af989f0bad4c82062e374e1692f7e4fa758b5dacbe61037a144` |
| [scripts/trismegistus_hash.py](https://github.com/andyfunke/trismegistus/blob/1edc943df33cb28ff9147183e79ea727198ddf48/skills/trismegistus/scripts/trismegistus_hash.py) | `1edc943df33c` | `a8a2717aadd4d819befd20dd517daf43ed0976c49179aa84546b5b2dc488bcf4` |
| [supergit.json](https://github.com/andyfunke/trismegistus/blob/1edc943df33cb28ff9147183e79ea727198ddf48/skills/trismegistus/supergit.json) | `1edc943df33c` | `5b2e3b8f5475be08f383a00a5c4d66accadf80287f4ee62561b145346c8cc1fd` |

</details>
