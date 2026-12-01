# HOP product roadmap

HOP discovers complete hairpin preparations around a supplied stem. Use the
[task index](../../index.md) for supported workflows and the [installation guide](../../guides/install.md)
to choose a release. Record the runtime identity for results from a source checkout.

## Open correctness issue

Ordinary accepted candidates bypass the fragment-length check requested by
`source_cleanup`. The check runs during recovery from an extra actionable-site
conflict. Apply the declared removal rule to every candidate that requests it,
check its exact survivors and report infeasibility through the shared CLI and
API. The implementation is [source cleanup](../../../src/hop_design/design/construction/execution/cleanup.py).

## Published design-language contract

The published `v0.1.0a8` design-language contract is recorded in the
[tagged documentation](https://github.com/e-south/hop-design/tree/v0.1.0a8/docs).
Use a release's own schema and compatibility rules. Compact checkpoint storage
shipped in `0.1.0a11`. Check the [storage guide](../../reference/interface-survey-search/checkpoint-storage.md)
before migrating or continuing a checkpoint with a different producer.

## Molecular organization of conditional exploration

The browser and static exports share [parameter meanings and drawing locations](../../reference/molecular-parameters.md)
for source and association, folded hairpin, and released insert. Compare primers'
required footprints with available source flanks, and inspect contact bases
alongside their recorded class. Zero-length extents retain their boundary
anchors. The [conditional exploration guide](../../guides/explore-conditional-variants.md)
explains how to narrow the recorded choices or request a new search. Motion
follows correspondence between recorded states.

## Remaining product work

### Bounded scaffold completion

HOP records which permitted lengths and sequences a bounded search examined.
Interface surveys can seek a compatible handle under fixed pairing and product
constraints. The search can resume and interleave unfinished local groups with
other choices. Joint design of a source sequence and a required fragment partition
remains open. Use [search interpretation](../../discovery/overview.md) to read
coverage and unresolved results.

### Resumption within one local query

Checkpoints record completed independent queries. A local query still builds its
result in memory. Persisting partial query coverage and streaming realizations
would let an interrupted query resume at finer granularity.

### Bounded symbolic method assessment

The method compiler checks exact inputs. A symbolic assessment would need to
account for correlated DNA IUPAC choices and distinguish universal feasibility,
possible feasibility, exhaustive infeasibility, and a stopped search.

### Interoperability mappings

Add SBOL or PROV projections when a consumer needs them. Preserve HOP's object
identities and typed relations in the export.

## Release gate

Follow [Release HOP](../releasing.md) and its
[verification requirements](../performance/verification.md#choose-the-verification-boundary).

## Consumer adoption gate

Pin an immutable release and retain the verified features and identities in its
outputs. Keep execution, review and evidence policy in the
[owning system](../../ecosystem/ownership-boundaries.md). To roll back, deploy the
previous coherent revision and its matching HOP pin.
