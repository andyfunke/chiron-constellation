# Constellation recovery host

This optional Linux host runs the two prepared Python commissions. It exercises the same pinned modules as the chat wrapper and provides independent delivery checks for these fixtures. The host cannot accept arbitrary specifications.

## Evidence

[Machine-readable results](evidence.json) contain measured times to the last recorded event, execution counts, frozen test hashes, fault witnesses, battery run IDs and delivered hashes. The full local runs are under `runs/<ticket>`. Only the compact evidence is published. Operation counts are dispatches, including attempts. Check the final verdict separately.

| Ticket | Experiment | Evidence | Outcome |
| --- | --- | --- | --- |
| p05 | Parking | 75 tests plus one import check. 33 independent checks | Delivered in 14.48 s |
| r03 | Ride Card | 173 tests plus one import check. 64 independent checks | Delivered in 27.62 s |
| c05 | Bad Parking repair | 5 initial reds. The partial rerun had 11 red and 23 green | Held with no delivery, last event at 6.45 s |
| c06 | Parking recovery | 76 green → 71 green and 5 red → 34 partial green → 76 full green. 33 independent checks | Delivered in 19.95 s |

The framework's offline False Battery passed F01–F15 separately. Successful deliveries also have distinct PASS run IDs. A fresh Windows process repeated the examiner after transferring the Linux outputs. The delivered Parking hashes agree between p05 and c06. Calls across Duration → Fee and Fare → Card run on the copies. The Legis wiring row alone checks imports.

## Replay on Linux

Run one job per checkout because the battery uses a shared working directory. Use Git, Python 3.11+ with the project dependencies, Node and Pyright on PATH. The trial used Node 22.16.0 and Pyright 1.1.405. The package fetcher verifies 123 pinned entries across 14 modules. The battery's initial online run requires access to its pinned sources. Our runs used a verified existing offline snapshot.

```sh
python3 -B recovery/materialize.py
git clone https://github.com/andyfunke/false-battery.git battery
git -C battery checkout --detach 11dd53b0e8fdacfb362066a3314303fb65ce384b
(cd battery && python3 battery.py)
python3 -B recovery/test_guard.py
python3 -B recovery/launch.py parking park1
python3 -B recovery/verify.py park1 clean
python3 -B recovery/launch.py ride-card ride1
python3 -B recovery/verify.py ride1 clean
python3 -B recovery/launch.py parking repair1 --break-cap
python3 -B recovery/verify.py repair1 repair
if python3 -B recovery/launch.py parking reject1 --break-cap --bad-repair; then exit 1; fi
python3 -B recovery/verify.py reject1 reject
```

Use fresh alphanumeric tickets. The Linux launcher polls every half second. New consumed results, accepted jobs, distinct healing rulings and newly green test IDs count. Repeated output does not. After 95 seconds without one of those markers the launcher stops the process group. The underlying dispatcher also has a 65-second inactivity setting and individual tools have timeouts. Large, silent operations may need smaller work units. No fixed total run duration is imposed by launch.py. The separate Windows watchdog is an optional process-tree experiment and was not used for these Linux runs.

## What failed and what changed

- p01–p03 exposed host binding and runtime problems. Resolve stored residual references, pass the language to Legis and provide the real reporter and Pyright. Parking p04 then delivered without the guard. p05 repeated with the guard.
- r01 failed in our independent examiner. The contract exposes module functions. The examiner now loads fresh modules, observes one successful ride before overflow and checks each expected refusal before checking the subsequent reset. r02 passed 56 checks. r03 added eight, including a second refused refund to detect lost ride history. No generated or frozen test was edited.
- c01 exposed a monitor error. Reports carry a list of birth records where the run state has a mapping. c02 exposed a referenced survivor packet. Both were fixed in the recovery host.
- c03 dispatched two writers for the same function because test failures and an Oracle finding reached Ariadne separately. The guard combines matching rulings for the same named node and scope. It also checks affected wiring rows in partial reports, matching Legis. c04 then delivered. c05 rejected a candidate charging 151 instead of 150. c06 reconfirmed recovery.
- The guard checks frozen suites, exact report identities, aggregate verdicts and tombstones. Four isolated guard tests use a small base class. The controlled fault runs exercise real Horus and Legis. Evidence Defect holds instead of editing a frozen suite.

## Limits

The host binds the pinned dispatcher and runs actual mechanical TestGen, CodeGen, Oracle, Legis and Horus. The six gate checks and examiner are scoped adapters. No authenticated Claude session was available. Conventional LLM fallback, free-text SpecGen, general healing, the chat installer and the earlier failed production runs remain unverified. The old runs lack the complete live evidence needed to date the regression.

The challenge deliberately changes the cap after a passing baseline. The first healer abstains to force survivor review. Two Ariadne callbacks check the same change against R05.1, previous passing test identities, failure text, owner and file hashes. This is a deterministic implementation for that fault only. It does not demonstrate the complete Legis audit procedure or autonomous discovery of an unknown fix. Horus restores externally changed bytes with put_back before trying a candidate. The valid candidate matches those restored bytes. The bad candidate proves that the rerun actually exercises the proposal and rejects a new regression. A rejected candidate still leaves the job held even after rollback.

The mechanical generator reported five Duration variants and two Card variants it could not distinguish. The additional checks address specific state behaviors. No claim of complete mutation coverage follows from delivery.
