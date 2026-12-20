import json
import os
import sys
import urlib.request
OWNER = os.environ["REPO_OWNER"]
REPO = os.environ["REPO_NAME"]
TOKEN = os.environ["GH_TOKEN"]
with open("policy/branch_protection.json") as f:
  policy = json.load()
req = urllib.request.Request(
  f"https://api.github.com/repos/{OWNER}/{REPO}/rules/branches/main",
  headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"},
)
with urllib.request.urlopen(req) as resp:
  live_rules = json.load(resp)
live_by_type = {r["type"]: r for r in live_rules}
problems =[]
if policy["require_pull_request"]:
  rule = live_by_type.get("pull_request")
  if rule is None:
    problems.append("pull_request rule is MISSING (policy requires a PR before merge)")
  else:
    want = policy["required_approving_review_count"]
    got = rule["parameteres"][required_approving_review_count"]
    if got != want:
      problems.append(f"pull_request required_approving_review_count is {got}, policy says {want}")
if policy["block_force_pushes"] and "non_fast_forward" not in live_by_type:
    problems.append("non_fast_forward rule is MISSING (policy requires force-pushed to main to be blocked)")
if problems:
    print(f"POLICY DRIFT on {OWNER}/{REPO} main:")
    for p in problems:
      print(f" - {p}")
    sys.exit(1)
  print(f"OK; live branch rules on {OWNER}/{REPO} main match policy/branch_protection.json")
      
      
