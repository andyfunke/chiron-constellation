# Chiron Constellation

The Pantheon in one place. **Horus is the procedure**: read
[skills/horus/SKILL.md](skills/horus/SKILL.md) and follow it. Chiron makes the demarcations.
The Patrons are pinned in [pantheon.json](pantheon.json).

## Start

Needs Git, Python 3 and read access to the two private Patrons (lovelace, jacquard).

1. Get the Patrons at their pins:

       python -B tools/bootstrap_pantheon.py

   Use this, not `skills/horus/bootstrap.py`, which currently fails (see [CHANGES.md](CHANGES.md)).

2. Demarcate the spec. It must report 71 epochs and 1 root join:

       python -B tools/chiron_demarcate.py <spec> --out epochs.json

3. Fill [BRIEF_TEMPLATE.md](BRIEF_TEMPLATE.md).
4. Run Horus as its skill says:

       python -B skills/horus/horus.py <spec> <new-run-directory> --frontier-codex \
         --workers <capacity> --allowance <invocations> --isolation-config <isolation.json>

   Horus ships one adapter, the signed-in ChatGPT Codex CLI. Any other intelligence connects with
   `--worker <executable> --examiner <executable>`; this repository does not supply those.

## Rules

- The epochs are the spec's role rows as written. Never re-partition, merge or rename them.
  During a run Horus itself may add child nodes under an epoch (`extend` in `horus.py`).
- Do not put spec text or private Patron files in this repository. It is public.
- `skills/horus` is an unmodified copy of `andyfunke/horus` at the commit in `pantheon.json`.
  Change Horus there, then copy it again and update the pin.
