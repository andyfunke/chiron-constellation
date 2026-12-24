# Documentation rules and topography

This file records the rules that govern documentation in Chiron Constellation. The public face is `README.md` and the individual `SKILL.md` files. Deeper doctrine lives in `doctrine/` and `references/`.

## Topography

See the tree in `README.md`. Key invariants:

- `pantheon.json` pins every external skill to an exact commit.
- `constellation-lock.json` and `compendium-index.json` are the verified source register. They are generated, not hand-edited.
- Doctrine files are short, standing rules. Each operator receives only the files named in its frame.
- Scripts are mechanical adapters. They do not own control-plane authority.

## Rules (prime examples)

The standards are those already demonstrated by:

| Example | What it demonstrates |
|---------|----------------------|
| [Triple Hecate](https://github.com/andyfunke/triple-hecate) | Five ordered invariants on one artifact. Amplification establishes sufficiency; attenuation establishes necessity under a frozen preservation contract and cost ordering. Six judgments, sparse activation, explicit dataflow. |
| [Supergit](https://github.com/andyfunke/supergit) | Hash-key identity. Bidirectional correspondence. Git-only recovery and replay of a frozen epoch. Receipts captured before any synthesis. |
| [Trismegistus](https://github.com/andyfunke/trismegistus) | Bidirectional check: downward duties must imply the promise; upward recovery from the log must reconstruct exactly those duties. Aggregate counters are insufficient. |

### Applied rules

1. **Self-contained public face.** A reader who has never seen the system must understand the method, the acceptance predicates, and how to invoke it from the README or SKILL.md alone. Deeper files are linked, not assumed.
2. **One artifact.** Do not maintain parallel summaries that can drift. The README points; the SKILL.md operates; the doctrine constrains.
3. **Necessity and sufficiency.** Every claim in a document must be either necessary (its removal changes a permissible interpretation or observable behavior) or sufficient (it closes a gap required by the charter). Nullity is continuous.
4. **Identity first.** Pin sources by SHA-256. Check correspondence in both directions before any generation or synthesis.
5. **Sparse.** Activate only the layers and judgments that change the result. Uniform traversal is a defect.
6. **No vestigial host stubs.** Host-specific agent definitions, temporary frames, or one-off adapters that are not part of the pinned universe are removed.
7. **No silent authority.** Optional profiles, adapters, or comments cannot disable a required invariant, judgment, or receipt.

## Maintenance

When a new operator or object is added:

- Pin it in `pantheon.json` and the lock files.
- Give it a SKILL.md that follows the public-face rules above.
- Add only the doctrine files it actually consumes.
- Update the topography tree in `README.md` if the directory structure changes.
- Run the existing tests (`tests/`) before committing.

Changes to standing rules require an explicit authorization and a corresponding update to the doctrine index.
