# Cobblestone Civic Data

A small civic-tech nonprofit's repo for the city's open-budget dataset. Two weeks ago, during an urgent same-day
fix, a maintainer briefly turned off "require a pull request" on `main` to push a one-line patch directly,
then forgot to turn it back on for three days before someone noticed in a routine audit.

`policy/branch_protection.json` declares the INTENDED branch policy, right next to the code, but right now
nothing checks it against reality. This repo needs a workflow that reads the repo's actual, live branch rules
via the API and compares them against that file on a schedule (and on demand), so that if anyone's live
settings quietly drift from what's committed, the next run fails and names exactly which rule is missing or
changed.

Policy on `main`:
- a pull request is required before merging
- force-pushes are blocked

The repo's `main-protection` ruleset (Settings > Rules > Rulesets) already matches this policy today — the gate
still needs to be built so drift gets caught automatically from now on.
