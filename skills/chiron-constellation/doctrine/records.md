# Records and hash keys

A reference is `key@revision`. The key says where an item sits in the one tree of the run: its kind, its number, its parent and where its children go, all read from the key by Supergit's `hashing.py position`. It stays the same while the item changes. The revision is the hash of its content.

Use references for anything reused, sent separately, joined with other text or consumed by a different actor: specification and rule slices, scripts, operators with their inputs and outputs, and every value one step hands to the next.

1. One entry, one key. The revision covers that entry alone, so it checks by itself wherever it sits. Joining entries adds no identity and removes none.
2. Link by reference. A link names its producer output, consumer input and recipient. If a reference does not resolve, report it as unresolved. Never guess it or rebuild it from nearby text.
3. The syntax tree is the record. Every transformation is a node: input references, operator, output references and step. That includes a reply, a repair, a change to a test and a ruling. History is read by walking references back from an output, so keep no second log. A walk that stops short of a source is a defect in whatever should have written the node. An event that transforms nothing, such as a silent worker, stays on that step's ticket, the host's entry for a call it is waiting on.
4. Code writes the hashes. The step that moves the bytes computes and records the reference. Do not rely on a model to retype one. Judge a lookup by what was served.

Never alter a sealed record to hide a failure. Append a correction that names the original. A claim that exists only in a conversation is not a record.
