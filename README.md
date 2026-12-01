# ![Hairpin Oligonucleotide Processing (HOP) Design: specify a stem, discover compatible flanks, retrieve oligos and processing](https://raw.githubusercontent.com/e-south/hop-design/main/assets/hop-design-banner.png)

[![CI](https://github.com/e-south/hop-design/actions/workflows/ci.yaml/badge.svg?event=pull_request)](https://github.com/e-south/hop-design/actions/workflows/ci.yaml)
[![codecov](https://codecov.io/gh/e-south/hop-design/branch/main/graph/badge.svg)](https://app.codecov.io/gh/e-south/hop-design)
[![PyPI](https://img.shields.io/pypi/v/hop-design?color=2a9d8f)](https://pypi.org/project/hop-design/)
[![Python 3.12–3.14](https://img.shields.io/badge/python-3.12%E2%80%933.14-264653)](https://github.com/e-south/hop-design/blob/main/pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2a9d8f)](https://github.com/e-south/hop-design/blob/main/LICENSE)

Given a DNA stem, Hairpin Oligonucleotide Processing (HOP) Design finds
compatible source, adapter, and primer sequences to build a hairpin and
release a duplex insert.

## Start here

[Install](https://github.com/e-south/hop-design/blob/main/docs/guides/install.md) ·
[Define a preparation](https://github.com/e-south/hop-design/blob/main/docs/guides/discover-designs.md) ·
[Explore saved results](https://github.com/e-south/hop-design/blob/main/docs/guides/share-atlas-edition/molecular-map.md)

<p align="center">
  <img src="https://raw.githubusercontent.com/e-south/hop-design/6f6938e3e82060aeb1fdd7a3a0cf141d696a0bbc/assets/preparation-figure.webp" width="740" alt="Copying one strand preserves the paired stem through hairpin construction and insert release.">
</p>

The map and trace show how geometry, sequences, and enzymes vary around one fixed stem.

<p align="center">
  <img src="https://raw.githubusercontent.com/e-south/hop-design/2e8f1a37e28019f8c2080ebaae917c35e30f9a28/assets/atlas-demo.webp" width="740" alt="The selected map point, hairpin, and trace show the same preparation.">
</p>

## Documentation

- [How construction works](https://github.com/e-south/hop-design/blob/main/docs/start/mental-model.md) · [Compile a design](https://github.com/e-south/hop-design/blob/main/docs/guides/quickstart.md) · [Preview substrate spaces](https://github.com/e-south/hop-design/blob/main/docs/guides/substrate-spaces.md)
- [Task index](https://github.com/e-south/hop-design/blob/main/docs/index.md) · [CLI](https://github.com/e-south/hop-design/blob/main/docs/reference/cli.md) · [Python API](https://github.com/e-south/hop-design/blob/main/docs/reference/python-api.md)

## Contribute

[Agent instructions](https://github.com/e-south/hop-design/blob/main/AGENTS.md) ·
[Verification guide](https://github.com/e-south/hop-design/blob/main/docs/dev/performance/verification.md#choose-the-verification-boundary) ·
[Contributing](https://github.com/e-south/hop-design/blob/main/CONTRIBUTING.md) ·
[Issues](https://github.com/e-south/hop-design/issues) ·
[Security](https://github.com/e-south/hop-design/blob/main/SECURITY.md)

## Cite HOP

Please cite HOP Design and record the software version or commit used.
For the paper, see *Enzymatic DNA hairpin construction with automated preparation design*
and its [study companion (access required)](https://gitlab.com/dunloplab/hairpin-construction-study).
