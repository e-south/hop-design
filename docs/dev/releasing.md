# Release HOP

A release publishes the same verified wheel and source archive to GitHub and
PyPI. The workflow checks the package version, protected-main ancestry,
Python compatibility and clean-install behavior before publication.

## First PyPI setup

Create a pending [Trusted Publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
in the owner's PyPI account with these values.

| Setting | Value |
| --- | --- |
| Project | `hop-design` |
| GitHub owner | `e-south` |
| Repository | `hop-design` |
| Workflow | `release.yaml` |
| Environment | `pypi` |

The matching GitHub `pypi` environment permits only `v*` release tags. The PyPI
job receives a short-lived OIDC identity and verified files, with no checkout or
stored API token. Build and GitHub publication jobs cannot publish to PyPI.

## Publish a version

Before tagging, confirm that GitHub Actions allows the pinned actions in
`release.yaml`. Release tags are immutable.

1. Merge the release version and documentation through a green pull request.
2. On that exact `main` commit, create and push a tag formed by prefixing the
   version in `pyproject.toml` with `v`. The tag starts the release workflow.
3. Check the workflow with `gh run list --workflow release.yaml --limit 1`.
   Confirm that GitHub and PyPI serve the verified distribution files.
4. In a clean environment outside the checkout, install the released version and
   check `hop-design --version` and the Python import.

After publication, advance to the next development version and refresh
`uv.lock`. Checkpoint compatibility for a new producer requires qualification.

The release build runs extended qualification on the exact distributions and
records their checksums. Python 3.12/3.13 compatibility runs alongside it. The
GitHub job attaches those files before publishing; the PyPI job downloads the
same files and verifies their checksums again before upload.

## Recover a failed publication

Inspect the failed stage before retrying. A GitHub rerun refuses to replace an
existing release or incomplete draft. Resume a failed PyPI job with **Re-run
failed jobs** after correcting its setup, preserving the already verified files.
PyPI does not permit replacement of uploaded distributions. Correct a bad package
with a new version; retain the original release and its provenance.

Keep exploratory inputs and downstream migration policy outside this repository.
