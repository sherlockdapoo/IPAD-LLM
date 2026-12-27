# Recommended protection for main

This is a configuration proposal. The repository's main branch was read as unprotected during the PR #4 hardening preflight. No repository protection settings were changed because the available GitHub connection supports reading, but not writing, branch-protection settings.

## Required pull-request checks

Enable **Require a pull request before merging** and require all nine job-level checks.

### CI — Ubuntu

- Quality and package build (Python 3.11)
- Quality and package build (Python 3.12)
- Quality and package build (Python 3.13)

### Tests — Ubuntu and Windows

- Tests (Python 3.11, ubuntu-latest)
- Tests (Python 3.12, ubuntu-latest)
- Tests (Python 3.13, ubuntu-latest)
- Tests (Python 3.11, windows-latest)
- Tests (Python 3.12, windows-latest)
- Tests (Python 3.13, windows-latest)

Require the branch to be up to date. Configure job-level checks individually rather than relying only on workflow names.

## Additional safeguards

- Block force pushes and branch deletion.
- Include administrators and avoid routine bypass.
- Require linear history; use squash or rebase merges.
- Keep main as the protected integration branch.
- Do not require deployments, model training, paid services or external datasets for merge.
- If independent maintainers are not available, configure zero required approvals rather than creating a self-approval deadlock; revisit when the maintainer group changes.

## Configuration status

**Not configured by this change.** An owner/admin must apply the policy in GitHub repository settings or through an administrative integration with branch-protection write access. Do not weaken unrelated repository policies when applying it.
