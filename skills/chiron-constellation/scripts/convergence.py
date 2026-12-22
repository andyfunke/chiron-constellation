"""Optional CC-01.1 host adapter. No authority, scheduling or solver of its own."""
import json


def advance(rail, frame, state, act, status="stalled"):
    """Process one serialized occurrence. Host owns durable writes and reconciliation."""
    if status != "stalled":
        return status
    if frame.get("obstruction") and frame["obstruction"] in frame.get("ancestors", ()):
        return "return_to_parent"
    spec = rail["recovery"]
    node, ada, horus = frame["node"], spec["decision"], spec["supervisor"]
    edges = {(e["from"], e["emit"], e["to"], e["consume"], e["guard"])
             for e in rail["edges"]}
    required = {(node, "convergence_frame", dst, port, "convergence_stalled")
                for dst, port in [(ada, "frame"), (ada, "current_observations"),
                                  (horus, "convergence_frame")]}
    required.add((ada, "continuation_decision", horus, "continuation_decision", "recovery_selected"))
    if (node not in spec["origins"] or not required <= edges or
            not any(r["source"] == horus and r["output"] == spec["receipt"]
                    for r in rail["dynamic_routes"])):
        return "missing_binding"
    identity = {k: frame[k] for k in spec["identity"]}
    if any(v is None or v == "" for v in identity.values()):
        return "missing_identity"
    # A new evidence revision or attempt cannot release an uncertain external effect.
    owner = {k: identity[k] for k in ("run", "epoch", "node", "caller", "occurrence")}
    key = json.dumps(owner, sort_keys=True)
    prior = state.get(key)
    if prior and (prior["phase"] != "delivered" or prior["identity"]["attempt"] == identity["attempt"]
                  or prior["identity"]["evidence_revision"] == identity["evidence_revision"]):
        return "reconcile"

    def current(record):
        return isinstance(record, dict) and all(record.get(k) == v == frame.get(k)
                                                for k, v in identity.items())

    state[key] = {"identity": identity, "phase": "deciding"}
    program = act(ada, dict(frame))
    if not current(program) or not program.get("program"):
        return "reconcile"
    move = program.get("move")
    pin = program["program"]
    state[key] = {"identity": identity, "phase": "selected", "program": pin, "move": move}
    if move in spec["holds"]:
        return move
    if move not in spec["movements"]:
        return "hold"
    state[key] = {"identity": identity, "phase": "claimed", "program": pin, "move": move}
    effect = act(horus, dict(program))
    if not current(effect) or effect.get("program") != pin:
        return "reconcile"
    if effect.get("effect") == "changed_premise":
        return "reopen" if effect.get("result") is not None else "reconcile"
    if effect.get("effect") != "returned" or effect.get("result") is None:
        return "reconcile"
    state[key] = {"identity": identity, "phase": "delivering", "program": pin}
    result = act(node, dict(effect))
    state[key] = {"identity": identity, "phase": "delivered", "program": pin}
    return result
