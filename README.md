# ![Hairpin Oligonucleotide Processing (HOP) Design: specify a stem, discover compatible flanks, retrieve oligos and processing](https://raw.githubusercontent.com/e-south/hop-design/main/assets/hop-design-banner.png)

[![CI](https://github.com/e-south/hop-design/actions/workflows/ci.yaml/badge.svg?event=pull_request)](https://github.com/e-south/hop-design/actions/workflows/ci.yaml)
[![Code coverage for the verified source tree](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.codecov.io%2Fapi%2Fv2%2Fgithub%2Fe-south%2Frepos%2Fhop-design%2Fcommits%2F2345665c2c3fc167b27c86a757f13de1319d0c18%2F&query=%24.totals.coverage&suffix=%25&label=coverage)](https://app.codecov.io/gh/e-south/hop-design/commit/2345665c2c3fc167b27c86a757f13de1319d0c18)
[![PyPI](https://img.shields.io/pypi/v/hop-design?color=2a9d8f)](https://pypi.org/project/hop-design/)
[![Python 3.12–3.14](https://img.shields.io/badge/python-3.12%E2%80%933.14-264653)](https://github.com/e-south/hop-design/blob/main/pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2a9d8f)](https://github.com/e-south/hop-design/blob/main/LICENSE)

Given a DNA stem, Hairpin Oligonucleotide Processing (HOP) Design finds ways to
build the hairpin and release a duplex insert.

## Start here

[Install HOP](https://github.com/e-south/hop-design/blob/main/docs/guides/install.md) ·
[Run your first search](https://github.com/e-south/hop-design/blob/main/docs/guides/discover-designs.md)

### Define one preparation

Specify one stem arm and the desired product. HOP derives the paired arm and
returns the source, adapter, primers, and ordered steps for a compatible preparation.

<p align="center">
  <img src="https://raw.githubusercontent.com/e-south/hop-design/ea1f2c5b9b8affeaabfe28c4b6814abb8101200b/assets/preparation-figure.webp" width="740" alt="Figure 1. The design premise and one complete preparation from source oligo to released insert.">
</p>

### Compare the alternatives

A change in sequence can affect both pairing and where enzymes cut. HOP checks
these dependencies together. Around one fixed stem, the study found 32,452
modeled preparations yielding 14,317 distinct inserts.

<p align="center">
  <img src="https://raw.githubusercontent.com/e-south/hop-design/2e8f1a37e28019f8c2080ebaae917c35e30f9a28/assets/atlas-demo.webp" width="740" alt="Figure 2. The selected UMAP point, hairpin, and trace show the same preparation.">
</p>

For methods and results, see *Enzymatic DNA hairpin construction with automated
preparation design* by Eric J. South and Mary J. Dunlop.
[Study companion (access required)](https://gitlab.com/dunloplab/hairpin-construction-study).

## Documentation

- [How construction works](https://github.com/e-south/hop-design/blob/main/docs/start/mental-model.md) · [Browse saved designs](https://github.com/e-south/hop-design/blob/main/docs/guides/share-atlas-edition/molecular-map.md)
- [Compile a design](https://github.com/e-south/hop-design/blob/main/docs/guides/quickstart.md) · [Preview a substrate space](https://github.com/e-south/hop-design/blob/main/docs/guides/substrate-spaces.md)
- [Task index](https://github.com/e-south/hop-design/blob/main/docs/index.md) · [CLI](https://github.com/e-south/hop-design/blob/main/docs/reference/cli.md) · [Python API](https://github.com/e-south/hop-design/blob/main/docs/reference/python-api.md)

## Contribute

[Report a bug](https://github.com/e-south/hop-design/issues),
[report a vulnerability](https://github.com/e-south/hop-design/blob/main/SECURITY.md), [contribute](https://github.com/e-south/hop-design/blob/main/CONTRIBUTING.md), or
[work with a coding agent](https://github.com/e-south/hop-design/blob/main/AGENTS.md).

## Cite HOP

Please cite HOP Design and record the software version or commit used.
