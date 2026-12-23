# Release and Git

A session folder or chat is scratch space. Work that is not committed and pushed to a remote does not count as saved.

- Before the first product change the tree is a Git repository with a remote. Create a missing one first, private unless the product is already public; creating the product's own repository needs no release instruction. A new repository is not the cure for a messy one: use a branch.
- At the start, check the tree, branch, remote and base commit. If the tree holds unexplained changes, stop and account for them. State what this piece of work will not do.
- One concern per commit, one bounded unit per commit. Commit and push before the session ends, before long inference and before anything that could destroy the tree.
- A commit message names the area and change, why, the proof (command and result, or "unverified") and the base commit.
- Include what the next worker needs to resume: tests, contract, migrations. Leave out build output, dependencies and local secret files. Check the diff for whitespace errors and add named paths.
- Deploy is separate from building. Name the one system that controls production and add no second. A schema change ships with its migration.
- Close by reporting the remote, branch, base and result commits, commands with pass or fail, what was deliberately left undone, and whether the tree is clean. Without these the work is not reported as done.
