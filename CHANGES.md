# pantheon-integration

## Assembled
- `skills/horus`: byte-for-byte copy of andyfunke/horus.
- `pantheon.json`: Horus and the eight Patrons at exact commits. Patron pins are Horus's own lock files.
- `tools/bootstrap_pantheon.py`, `tools/chiron_demarcate.py`, `BRIEF_TEMPLATE.md`, `README.md`.

Patron files are not copied here. Lovelace and Jacquard are private and this repository is public.

An earlier stand-in instantiation document is not included or reconciled: Horus is the procedure.
Horus has no fill-in brief, so `BRIEF_TEMPLATE.md` was written from its `references/genesis-round.md`.

## Known fault in Horus
`skills/horus/bootstrap.py` stops at triple-hecate. `pin-lock.json` lists Supergit files under
triple-hecate and trismegistus, each recording `repo: supergit` and its Supergit commit, but the
script fetches every file from the package repository. `tools/bootstrap_pantheon.py` reads the
per-file source. The fix belongs in andyfunke/horus.

## Stand-in open questions
| # | Question | Status |
|---|---|---|
| 1 | Where do Horus and Chiron come from | Answered for Horus (andyfunke/horus). The spec still pins neither |
| 2 | Spec does not say Chiron demarcates | Open |
| 3 | Chiron ledger contents | Answered: `utilities/chiron-ledgers` |
| 4 | What is Epochal-Swarm-RHA-Lite | Open |
| 5 | Does the root join get Testgen | Answered: yes, and a root assembly |
| 6 | Cost measure for Hecate reduction | Open. Horus requires reduction in Testgen and names no measure |
| 7 | Port fields the spec leaves out | Open |
| 8 | Who confirms the six judgments | Answered: a separate independent examiner |
| 9 | Which epoch owns Supergit | Open |
| 10 | When Jacquard and Lovelace fire | Answered: every epoch, before Megistus |
| 11 | What replaces Galileo in Patron skills | Open |
| 12 | What bounds convergence | Answered: the shared invocation allowance, optional repair limit |
