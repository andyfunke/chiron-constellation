# Tests

Tests are the step between intent and code. Write or update the failing check before the implementation. This is never waived where behaviour is consequential (money, decisions that affect someone's rights, lasting state, sign-in, data migration, published proof).

- A test counts only after it has been seen to fail for the reason it names. A skipped or unwritten test is not a pass.
- Assert semantic identity: same command, same handler, same state transition. Similar strings are not a test.
- Input fails closed. Ambiguity leads to inspection, clarification or preparation, never to a consequential default.
- Changes of state are idempotent and auditable. A consequential operation carries an authorisation check, a stable command contract, an idempotency key and an audit record, and preparing it is separate from confirming it.
