# ![Hairpin Oligonucleotide Processing (HOP) Design: specify a stem, discover compatible flanks, retrieve oligos and processing](https://raw.githubusercontent.com/e-south/hop-design/main/assets/hop-design-banner.png)

[![CI](https://github.com/e-south/hop-design/actions/workflows/ci.yaml/badge.svg?event=pull_request)](https://github.com/e-south/hop-design/actions/workflows/ci.yaml)
[![codecov](https://codecov.io/gh/e-south/hop-design/branch/main/graph/badge.svg)](https://app.codecov.io/gh/e-south/hop-design)
[![PyPI](https://img.shields.io/pypi/v/hop-design?color=2a9d8f)](https://pypi.org/project/hop-design/)
[![Python 3.12–3.14](https://img.shields.io/badge/python-3.12%E2%80%933.14-264653)](https://github.com/e-south/hop-design/blob/main/pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2a9d8f)](https://github.com/e-south/hop-design/blob/main/LICENSE)

Hairpin Oligonucleotide Processing (HOP) Design finds preparations around a
specified DNA stem. It checks sequences and enzymes together, returning the
source, adapter, primers, and steps for making a hairpin or releasing a duplex insert.

## Start here

- [Install HOP](https://github.com/e-south/hop-design/blob/main/docs/guides/install.md)
- [Documentation index](https://github.com/e-south/hop-design/blob/main/docs/index.md)
- [How it works](https://github.com/e-south/hop-design/blob/main/docs/start/mental-model.md)

## First preparation

With [uv](https://docs.astral.sh/uv/), run in an empty directory. Supply one
stem arm, 5′→3′ from the open end toward the loop.

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install "hop-design==0.1.0a11"

hop-design design discover --stem ATAACTTCGTATAGCATACATTATACGAAGTTAT \
  --product released_insert --out designs --format text
hop-design design sample designs --seed 1 --out selection.json
hop-design design retrieve designs --selection selection.json --out preparation
```

`designs/` holds 32 complete preparations.
Open `preparation/preparation/report.md` for the route and
`preparation/preparation/oligos.csv` for sequences and end chemistry.

Run `python` in that shell to reuse the selection.

```pycon
>>> from hop_design.construction import load_design_choices
>>> choices = load_design_choices("designs")
>>> choices.explain()["matching_preparations"]
32
>>> receipt = choices.retrieve("selection.json", "preparation-python")
```

Each study atlas point is one modeled preparation around a fixed stem.

<p align="center">
  <img src="https://raw.githubusercontent.com/e-south/hop-design/2e8f1a37e28019f8c2080ebaae917c35e30f9a28/assets/atlas-demo.webp" width="740" alt="The selected map point, hairpin, and trace show the same preparation.">
</p>

The trace shows its lengths, sequences, and enzymes. Color counts non-stem DNA
across both released insert strands.

## Contribute

See the [contributor guide](https://github.com/e-south/hop-design/blob/main/CONTRIBUTING.md) and
[agent instructions](https://github.com/e-south/hop-design/blob/main/AGENTS.md).

## Cite HOP

Cite HOP Design and record the software version or commit used.
Publication DOI pending.
