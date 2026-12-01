# ![Hairpin Oligonucleotide Processing (HOP) Design: specify a stem, discover compatible flanks, retrieve oligos and processing](https://raw.githubusercontent.com/e-south/hop-design/main/assets/hop-design-banner.png)

[![CI](https://github.com/e-south/hop-design/actions/workflows/ci.yaml/badge.svg?event=pull_request)](https://github.com/e-south/hop-design/actions/workflows/ci.yaml)
[![codecov](https://codecov.io/gh/e-south/hop-design/branch/main/graph/badge.svg)](https://app.codecov.io/gh/e-south/hop-design)
[![PyPI](https://img.shields.io/pypi/v/hop-design?color=2a9d8f)](https://pypi.org/project/hop-design/)
[![Python 3.12–3.14](https://img.shields.io/badge/python-3.12%E2%80%933.14-264653)](https://github.com/e-south/hop-design/blob/main/pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2a9d8f)](https://github.com/e-south/hop-design/blob/main/LICENSE)

Hairpin Oligonucleotide Processing (HOP) Design finds compatible flanks and
enzymes for a specified DNA stem. Each preparation lists the source
oligo, adapter, primers, and steps to make a hairpin or release a duplex insert.

<p align="center">
  <a href="https://github.com/e-south/hop-design/blob/main/docs/guides/install.md">Install HOP</a> &nbsp; · &nbsp;
  <a href="https://github.com/e-south/hop-design/blob/main/docs/index.md">Documentation index</a> &nbsp; · &nbsp;
  <a href="https://github.com/e-south/hop-design/blob/main/docs/start/mental-model.md">How it works</a>
</p>

## First preparation

In an empty directory, use [uv](https://docs.astral.sh/uv/) and supply one stem
arm, 5′→3′ from the open end toward the loop.

```bash
# Create the environment used by both examples.
uv venv --python 3.12
source .venv/bin/activate
uv pip install "hop-design==0.1.0a11"

# Search from one stem arm and the requested product. Save choices in designs/.
hop-design design discover --stem ATAACTTCGTATAGCATACATTATACGAAGTTAT \
  --product released_insert --out designs --format text
# Record one choice in selection.json. Export its route and oligos to preparation/.
hop-design design sample designs --seed 1 --out selection.json
hop-design design retrieve designs --selection selection.json --out preparation
```

The example finds 32 complete preparations. Read `preparation/preparation/report.md`
for the selected route and `preparation/preparation/oligos.csv` for sequences
and required end chemistry.

Run `python` in the same shell to inspect the same preparation.

```pycon
>>> from csv import DictReader
>>> from hop_design.construction import load_design_choices
>>> # Read designs/ and selection.json. Write the preparation to preparation-python/.
>>> choices = load_design_choices("designs")
>>> receipt = choices.retrieve("selection.json", "preparation-python")
>>> receipt.endpoint
'clone_ready_duplex'
>>> # Look up the source PCR primers in the exported 5′→3′ sequences.
>>> with open("preparation-python/preparation/oligos.csv", newline="") as table:
...     sequences = {row["name"]: row["sequence_5prime"] for row in DictReader(table)}
...
>>> sequences["source_materialization_forward_primer"]
'ACGTACAGGTCTCA'
>>> sequences["source_materialization_reverse_primer"]
'TAAGCAAAGCTTAG'
```

The study atlas maps modeled preparations around one fixed stem.

<p align="center">
  <img src="https://raw.githubusercontent.com/e-south/hop-design/2e8f1a37e28019f8c2080ebaae917c35e30f9a28/assets/atlas-demo.webp" width="740" alt="The selected map point, hairpin, and trace show the same preparation.">
</p>

The highlighted trace lists the selected preparation’s lengths, sequences,
and enzymes. Color counts retained non-stem nucleotides across both insert strands.

## Contribute

See the [contributor guide](https://github.com/e-south/hop-design/blob/main/CONTRIBUTING.md) and
[agent instructions](https://github.com/e-south/hop-design/blob/main/AGENTS.md).

## Cite HOP

Cite HOP Design and record the software version or commit used.
Publication DOI pending.
