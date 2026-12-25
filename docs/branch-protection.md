# Recommended protection for main

This is a configuration proposal only. No GitHub repository settings are changed by this change.

## Required pull-request checks

Enable Require a pull request before merging and require these six exact check names.

### CI
- Quality and package build (Python 3.11)
- Quality and package build (Python 3.12)
- Quality and package build (Python 3.13)

### Tests
- Tests (Python 3.11)
- Tests (Python 3.12)
- Tests (Python 3.13)

Use strict required status checks (require the branch to be up to date). If this is a single-maintainer repository with no independent reviewer, configure zero required approvals to avoid a self-approval deadlock. Include administrators and do not permit routine bypass.

## Additional safeguards

- Block force pushes and branch deletion.
- Require linear history; use squash or rebase merges.
- Keep main as the protected integration branch.
- Do not require deployments or paid services for merge.
- Revisit approval count if independent maintainers are added.

Configure the six job-level checks individually rather than relying on workflow names alone.
