# GitHub governance

## Main-branch rule

Merge through pull requests. The branch rule requires strict `Checks`,
`Dependency review` and `CodeQL` status checks, resolved conversations and
linear history. The rule applies to administrators and disables force pushes
and branch deletion. The rule requires zero approving reviews so a single
maintainer can merge after the checks pass.

`Checks` requires successful verification on Python 3.14. See the
[hosted CI policy](performance/verification.md#hosted-ci-policy) for scope
selection, required jobs and supported Python versions. Pull request checks
cover the revision before merge. Keep strict checks and administrator
enforcement in place when using that workflow.

## Repository security

- Set default workflow permissions to read-only.
- Require full commit SHA pins for Actions.
- Keep the SHA-pinned CodeQL workflow and stable `CodeQL` check. Repository
  tests check the Action allowlist, immutable pins and workflow schemas.
- Enable dependency graph, Dependabot alerts and security updates, secret
  scanning and push protection when the account plan supports them.
- Use GitHub Security Advisories for private vulnerability reports.
- Protect `v*` release tags from updates and deletion. Follow
  [Release HOP](releasing.md) to publish a version.

Check branch protection, tag rules and repository settings through the GitHub
API before changing merge or release policy.

## Hosted evidence

Use a hosted run to verify Linux behavior, workflow permissions, status
contexts, CodeQL and dependency-review access. Check fork behavior and branch
enforcement in GitHub. A local run covers its own environment and selected
verification scope. If Actions is unavailable, retain the rules and mark
hosted verification pending.

Codex review can surface findings in a pull request. Merge still requires the
branch rule's checks.
