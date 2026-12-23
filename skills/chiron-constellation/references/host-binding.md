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

Read one JSON line containing code and frame. A reference in a frame is the file FRESH_SESSION/refs/SHA256. This transport supplies no record store or tool grants, so a run holds at the first claim that must resolve to a record. Use the callable binding and pass record, tools, binding and reconcile to dispatch.execute. Resolve the supplied procedure and execute it on the frame. Return one JSON object on stdin with the ticket, consumption, evidence and phase-specific fields from the Horus contract. The transport reads the instruction before emitting an execute frame. That placement witnesses adapter intake only. Observe actual worker reads and product effects independently. This transport serializes requests. Use the callable binding for concurrent dispatch. Treat channel loss as uncertain execution and inspect the session before resuming. The file protocol cannot force a stopped cloud agent to wake.

## Verification

From the repository root run the following against a materialized package.

```sh
CHIRON_PACKAGE=/path/to/package python3 -B -m unittest discover -s tests -p test_legis_binding.py
```
