# Constellation

Give a compatible coding agent an approved Jacquard specification. Constellation coordinates test generation, code generation and independent checks on the assembled result.

**Start in chat** · Drag [this repository](https://github.com/andyfunke/constellation) into a chat that can read GitHub and run tools. Ask the agent to load [the Constellation skill](skills/chiron-constellation/SKILL.md) for this session. Attach your file and type the following, using its actual name.

```text
constellation install jacquardspec.md
```

This single instruction authorizes installation and a local build for the named file. For installation alone, say **install only**. Hosts with persistent skills can install the [skill directory](skills/chiron-constellation/) for reuse. A link alone cannot grant tool access or guarantee that a chat client loads a skill.

**Horus · Narration ON** · `Horus silent` · `Horus narrate` · `Show log` · `Audit this handoff`

[Inspect the wrapper](skills/chiron-constellation/SKILL.md) · [Install steps](skills/chiron-constellation/references/INSTALL.md) · [Horus controls](skills/chiron-constellation/references/narrator.md) · [All 14 modules and 123 files](#constellation-map)

## Before you load it

| What you allow | What the host does |
|---|---|
| Read the link | Opening this README in a browser runs no installer. For an agent review, ask it to read the documentation only and leave the skill unloaded. |
| Load the wrapper | Your agent reads the source register, retrieves missing files from GitHub using its authorized access, checks the pinned bytes and binds the procedures it can run. |
| Write working files | The host assembles the procedure book and saves the bindings, identity records and telemetry. The default location for this package is `.chiron/` in your workspace. Session use can leave files behind. |
| Build with the named command or `go` | The host can run scripts, create branches and files, execute generated tests and code, and delegate work to available workers. Model calls may incur charges. The host controls permissions and which providers receive job context. |

For a first run, use a disposable workspace with no secrets and review the host's execution, network and write permissions. A hash verifies a file against the selected register. Read the linked code to judge what it does. The wrapper provides no sandbox. Review the run records before sharing them.

## Try the supplied examples

[Parking](tests/rows/parking.md) exercises midnight rollover and a fee cap. [Ride Card](tests/rows/ride-card.md) checks stored balance, refusal order and reset. For a local Linux replay use the [recovery host](recovery/README.md) and [four-stage exercise](recovery/Relay.md). The host is scoped to these fixtures. For other specifications the agent must provide the necessary execution bindings.

[Recursive Test Battery](https://github.com/andyfunke/recursive-test-battery) is a separate test suite. It is optional and is not installed by this link.

## Follow a job

Horus schedules the work. Legis supplies its order. TestGen turns obligations into checks before code is built. The final integration step connects the actual producers and recipients. A fresh independent challenge must pass before delivery. If a check fails, keep the evidence and continuation with the affected work.

[Horus](skills/horus/SKILL.md) · [Routing contracts](skills/chiron-constellation/references/pantheon-rail.json) · [Authority](skills/chiron-constellation/doctrine/authority.md) · [Records](skills/chiron-constellation/doctrine/records.md) · [Release](skills/chiron-constellation/doctrine/release.md) · [Dispatcher](skills/chiron-constellation/scripts/dispatch.py) · [Recovery](skills/chiron-constellation/scripts/convergence.py) · [Documentation rules](DOCUMENTATION.md)

## Read the constellation

Each module links back to its wrapper and across to every peer in that package. These links are for inspection. Actual calls depend on the schedule, the job and the host. Expand a module to inspect every source file, including dependencies fetched from a different revision. The exact lock gives the full repository path and destination of each file.

Run `python map_sources.py --check` to verify this index against the installation register.

<!-- generated navigation -->

## Constellation map

14 modules · 123 registered files · [Wrapper](skills/chiron-constellation/SKILL.md) · [Install procedure](skills/chiron-constellation/references/INSTALL.md) · [Exact lock](skills/chiron-constellation/references/constellation-lock.json)

| Module | Role | Purpose | Pinned entry |
|---|---|---|---|
| [archimedes](#constellation-archimedes) | Object | Tracks test obligations and their witnesses. | [Read source](https://github.com/andyfunke/archimedes/blob/678a90a7b8774a9c56cc4d1f026b7c4f69f78919/README.md) |
| [ariadne](#constellation-ariadne) | Patron / procedure | Investigates a stopped run using its evidence. | [Read source](https://github.com/andyfunke/ariadne/blob/33f81c6756d8c054c4f97d40ffe2bb2d2535eeb0/skills/ariadne/SKILL.md) |
| [chiron-ledgers](#constellation-chiron-ledgers) | Object | Records events and telemetry. | [Read source](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/SKILL.md) |
| [codegen](#constellation-codegen) | Object | Builds candidate code from the rows. | [Read source](https://github.com/andyfunke/codegen/blob/0781f54c02a9a1fa36d65cc1327aea4e6db229a5/README.md) |
| [horus](#constellation-horus) | Supervisor | Schedules ready work, collects receipts and checks the assembled result. | [Read source](https://github.com/andyfunke/horus/blob/80813ea3f6705197e3c248b7c2582172a204e83d/skills/horus/SKILL.md) |
| [jacquard](#constellation-jacquard) | Patron / procedure | Structures specifications as executable rows and dependencies. | [Read source](https://github.com/andyfunke/jacquard/blob/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed/skills/jacquard/SKILL.md) |
| [janus](#constellation-janus) | Patron / procedure | Compares alternative outcomes and counterexamples. | [Read source](https://github.com/andyfunke/janus/blob/fc68899c7bec3ebd21ea911a0a5c3ba883100f94/skills/janus/SKILL.md) |
| [legis](#constellation-legis) | Patron / procedure | Compiles the instructions and their execution order. | [Read source](https://github.com/andyfunke/Legis/blob/521293b8323907ac6a57470984561ccf6411cf9c/skills/legis/SKILL.md) |
| [lovelace](#constellation-lovelace) | Patron / procedure | Checks intermediate states and compares retained obligations. | [Read source](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/SKILL.md) |
| [oraclecompiler](#constellation-oraclecompiler) | Object | Compiles expected observations for checking results. | [Read source](https://github.com/andyfunke/oracle-compiler/blob/3052c17a93e015ebda8159e620239a1fdfa383f6/README.md) |
| [supergit](#constellation-supergit) | Object | Links identities, revisions, evidence and replay. | [Read source](https://github.com/andyfunke/supergit/blob/fe0e965351efcf8777651894783e77f3f55f4c85/skills/supergit/SKILL.md) |
| [testgen](#constellation-testgen) | Object | Generates tests from admitted rows. | [Read source](https://github.com/andyfunke/testgen/blob/4fc3dd4974e0292bd7d015bd44fdc545569ab418/README.md) |
| [triple-hecate](#constellation-triple-hecate) | Patron / procedure | Enumerates cases and tests which obligations are necessary. | [Read source](https://github.com/andyfunke/triple-hecate/blob/0857ec73b20a43ad9787dc6544cf699b3d752605/skills/triple-hecate/SKILL.md) |
| [trismegistus](#constellation-trismegistus) | Patron / procedure | Turns a promise into duties and checks whether the evidence recovers them. | [Read source](https://github.com/andyfunke/trismegistus/blob/1edc943df33cb28ff9147183e79ea727198ddf48/skills/trismegistus/SKILL.md) |

### Constellation archimedes

Tracks test obligations and their witnesses.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/archimedes) · [Revision](https://github.com/andyfunke/archimedes/tree/678a90a7b8774a9c56cc4d1f026b7c4f69f78919)

[ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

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


### Constellation ariadne

Investigates a stopped run using its evidence.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/ariadne) · [Revision](https://github.com/andyfunke/ariadne/tree/33f81c6756d8c054c4f97d40ffe2bb2d2535eeb0)

[archimedes](#constellation-archimedes) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

<details>
<summary>Inspect all 1 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/ariadne/blob/33f81c6756d8c054c4f97d40ffe2bb2d2535eeb0/skills/ariadne/SKILL.md) | `33f81c6756d8` | `37c517d250137d476eea8498b84b6f7f2067e84fd220c507b409b022e8f0bc05` |

</details>


### Constellation chiron-ledgers

Records events and telemetry.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/horus) · [Revision](https://github.com/andyfunke/horus/tree/46957049853a02d2de0da3470586bb647037a079)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

<details>
<summary>Inspect all 4 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/SKILL.md) | `46957049853a` | `db0bdcd77087588a235caf4df4c8a6d6107eb8d38e6592db1c96362ec7843802` |
| [references/schema.md](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/references/schema.md) | `46957049853a` | `8bf539ec57bc19a268d2bdefa7d84d5802dd3fa3dc6a0fb3cec14969d9d16d3e` |
| [scripts/chiron_ledgers.py](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/scripts/chiron_ledgers.py) | `46957049853a` | `41b8a87128cacedeb1999d918a171f36faf8c4cf09c76afe45d90ec4bdf2acef` |
| [tests/test_chiron_ledgers.py](https://github.com/andyfunke/horus/blob/46957049853a02d2de0da3470586bb647037a079/utilities/chiron-ledgers/tests/test_chiron_ledgers.py) | `46957049853a` | `c7bf20ef920778cbf974fcc84c111f5f3c4a2790916e48decf01d54b212b7761` |

</details>


### Constellation codegen

Builds candidate code from the rows.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/codegen) · [Revision](https://github.com/andyfunke/codegen/tree/0781f54c02a9a1fa36d65cc1327aea4e6db229a5)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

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


### Constellation horus

Schedules ready work, collects receipts and checks the assembled result.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/horus) · [Revision](https://github.com/andyfunke/horus/tree/80813ea3f6705197e3c248b7c2582172a204e83d)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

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


### Constellation jacquard

Structures specifications as executable rows and dependencies.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/jacquard) · [Revision](https://github.com/andyfunke/jacquard/tree/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

<details>
<summary>Inspect all 1 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/jacquard/blob/5fa4a938a9fd20f8580a6caa0361e348ca6b8fed/skills/jacquard/SKILL.md) | `5fa4a938a9fd` | `3ec40a6eda252beed9461a3ae04ac444e75d704cf412da83d56fc9bbc17a8ef8` |

</details>


### Constellation janus

Compares alternative outcomes and counterexamples.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/janus) · [Revision](https://github.com/andyfunke/janus/tree/fc68899c7bec3ebd21ea911a0a5c3ba883100f94)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [CONTRACT.md](https://github.com/andyfunke/janus/blob/fc68899c7bec3ebd21ea911a0a5c3ba883100f94/skills/janus/CONTRACT.md) | `fc68899c7bec` | `3babcc2942df96bffdccd2d26c565f1275c1d87bf0f875b19e6596392fd44a29` |
| [PROCEDURE.md](https://github.com/andyfunke/janus/blob/fc68899c7bec3ebd21ea911a0a5c3ba883100f94/skills/janus/SKILL.md) | `fc68899c7bec` | `6698b0d739a074e75560738872cdb4db96b653f6985f027599d0b0e8b27226c2` |

</details>


### Constellation legis

Compiles the instructions and their execution order.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/Legis) · [Revision](https://github.com/andyfunke/Legis/tree/521293b8323907ac6a57470984561ccf6411cf9c)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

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


### Constellation lovelace

Checks intermediate states and compares retained obligations.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/lovelace) · [Revision](https://github.com/andyfunke/lovelace/tree/d4969169c5fc6113706b7add98289396d0b42083)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

<details>
<summary>Inspect all 2 registered files and SHA-256 digests</summary>

| Package file | Source revision | SHA-256 |
|---|---|---|
| [PROCEDURE.md](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/SKILL.md) | `d4969169c5fc` | `c808d5eb4f09602cd467b3ec901cf32a03d6835b987bf6bce9e33e47d8164004` |
| [scripts/parallax.py](https://github.com/andyfunke/lovelace/blob/d4969169c5fc6113706b7add98289396d0b42083/skills/lovelace/scripts/parallax.py) | `d4969169c5fc` | `d8fe8abfec5ff7ff7781c3f64a15a80677dd2d308bcd9b294d44ffcc26115c4f` |

</details>


### Constellation oraclecompiler

Compiles expected observations for checking results.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/oracle-compiler) · [Revision](https://github.com/andyfunke/oracle-compiler/tree/3052c17a93e015ebda8159e620239a1fdfa383f6)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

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


### Constellation supergit

Links identities, revisions, evidence and replay.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/supergit) · [Revision](https://github.com/andyfunke/supergit/tree/fe0e965351efcf8777651894783e77f3f55f4c85)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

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


### Constellation testgen

Generates tests from admitted rows.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/testgen) · [Revision](https://github.com/andyfunke/testgen/tree/4fc3dd4974e0292bd7d015bd44fdc545569ab418)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [triple-hecate](#constellation-triple-hecate) · [trismegistus](#constellation-trismegistus)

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


### Constellation triple-hecate

Enumerates cases and tests which obligations are necessary.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/triple-hecate) · [Revision](https://github.com/andyfunke/triple-hecate/tree/0857ec73b20a43ad9787dc6544cf699b3d752605)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [trismegistus](#constellation-trismegistus)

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


### Constellation trismegistus

Turns a promise into duties and checks whether the evidence recovers them.

[Wrapper](skills/chiron-constellation/SKILL.md) · [Register](#constellation-map) · [Repository](https://github.com/andyfunke/trismegistus) · [Revision](https://github.com/andyfunke/trismegistus/tree/1edc943df33cb28ff9147183e79ea727198ddf48)

[archimedes](#constellation-archimedes) · [ariadne](#constellation-ariadne) · [chiron-ledgers](#constellation-chiron-ledgers) · [codegen](#constellation-codegen) · [horus](#constellation-horus) · [jacquard](#constellation-jacquard) · [janus](#constellation-janus) · [legis](#constellation-legis) · [lovelace](#constellation-lovelace) · [oraclecompiler](#constellation-oraclecompiler) · [supergit](#constellation-supergit) · [testgen](#constellation-testgen) · [triple-hecate](#constellation-triple-hecate)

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
