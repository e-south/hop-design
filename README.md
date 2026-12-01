# ![Hairpin Oligonucleotide Processing (HOP) Design: specify a stem, discover compatible flanks, retrieve oligos and processing](https://raw.githubusercontent.com/e-south/hop-design/main/assets/hop-design-banner.png)

[![CI](https://github.com/e-south/hop-design/actions/workflows/ci.yaml/badge.svg?event=pull_request)](https://github.com/e-south/hop-design/actions/workflows/ci.yaml)
[![PyPI](https://img.shields.io/pypi/v/hop-design?color=2a9d8f)](https://pypi.org/project/hop-design/)
[![Python 3.12–3.14](https://img.shields.io/badge/python-3.12%E2%80%933.14-264653)](https://github.com/e-south/hop-design/blob/main/pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2a9d8f)](https://github.com/e-south/hop-design/blob/main/LICENSE)

Given a stem sequence, Hairpin Oligonucleotide Processing (HOP) Design finds
compatible ways to construct a DNA hairpin and release a duplex insert.
Compare the alternatives, inspect the predicted products, or retrieve the
source, adapter and primer sequences with their required end chemistry.

## Start here

1. [Install HOP](https://github.com/e-south/hop-design/blob/main/docs/guides/install.md).
2. [Discover designs around your stem](https://github.com/e-south/hop-design/blob/main/docs/guides/discover-designs.md): define the
   product, inspect a preparation, and retrieve its oligos.

![The hairpin and design-choice trace follow selections on the preparation map.](assets/atlas-demo.webp)

If you already have a discovery directory, [reopen its saved choices](https://github.com/e-south/hop-design/blob/main/docs/guides/discover-designs.md#return-to-saved-results) to inspect or retrieve a preparation without repeating the search.

## Documentation

- [How construction works](https://github.com/e-south/hop-design/blob/main/docs/start/mental-model.md): inputs, construction steps and
  search limits.
- [Navigate a molecular map](https://github.com/e-south/hop-design/blob/main/docs/guides/share-atlas-edition/molecular-map.md): capture
  fixed coordinates, then browse complete preparations and their materials.
- [Task index](https://github.com/e-south/hop-design/blob/main/docs/index.md), [CLI commands](https://github.com/e-south/hop-design/blob/main/docs/reference/cli.md), and
  [Python API](https://github.com/e-south/hop-design/blob/main/docs/reference/python-api.md).
- For sequence anatomy without a preparation route, [compile an exact or DNA
  IUPAC design](https://github.com/e-south/hop-design/blob/main/docs/guides/quickstart.md) or
  [preview a substrate space](https://github.com/e-south/hop-design/blob/main/docs/guides/substrate-spaces.md).

## Contribute

[Report a bug](https://github.com/e-south/hop-design/issues),
[report a vulnerability](https://github.com/e-south/hop-design/blob/main/SECURITY.md), [contribute](https://github.com/e-south/hop-design/blob/main/CONTRIBUTING.md), or
[work with a coding agent](https://github.com/e-south/hop-design/blob/main/AGENTS.md).

## Cite HOP

Please cite HOP Design and record the software version or commit used.
