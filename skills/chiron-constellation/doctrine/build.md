# Building

Before writing an implementation, these must exist: a stable contract, typed inputs and outputs, required and forbidden claims, output shape and bounds, validation and rejection rules, the deterministic fallback, and a test that fails if the contract is missed. If one is missing, report it as a gap for the owner and do not invent it. Otherwise complete that declared pattern. Do not rediscover the product on each turn.

Prefer enumeration, lookup, normalisation, compilation and deterministic ranking over a live model call. Use a model only where pattern recognition beats the deterministic way. Every model output is collapsed into a schema before it can affect any result or stored state. Decisions with real consequences follow transparent rules; a score may order the options but never decides.

Each product has one authoritative state machine. Every surface is an adapter: it parses input and renders output, and never owns rules, computes outcomes separately or changes canonical state. Pass meaning between parts as semantic objects, never by scraping rendered text. If a new surface needs the core to change, stop and extract the missing shared contract.

Read the product's own agent instructions and rules, where present, before changing it.

Never use a model to make up for missing structure: build the structure first.

Content reaches production only through versioned, reviewed manifests. Unreviewed model output, scratch data and pasted chat are not production authority, and a chat transcript is not the specification.
