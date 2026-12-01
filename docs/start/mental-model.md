# From payload to hairpin construction

A DNA hairpin forms when one strand folds back and pairs with itself. A change
in one arm can disrupt stem pairing. Copying one variable arm gives each
variant a complementary partner. HOP searches for flanks and enzymes that
let you keep the stem you want to study.

<p align="center">
  <img src="../../assets/preparation-figure.webp" width="740" alt="Independent variation in the two arms can disrupt stem pairing. Copying one variable arm preserves complementarity.">
</p>

## What do you specify?

Supply one stem arm 5′→3′ from the open end toward the loop. HOP derives
its complement. The supplied stem is the **payload**. The **scaffold** is the
sequence and pairing around it, including the loop and any added paired bases.

Choose the **product** you need, such as the hairpin or the released duplex
insert. A **route** is the ordered series of steps that makes it. A
**preparation** specifies the route, enzymes, exact oligos, and required end chemistry.

[Discover preparations around a stem](../guides/discover-designs.md) to choose
a product and retrieve its oligos. Use a [substrate space](../guides/substrate-spaces.md)
to compile a library's intended sequences.

## How do local junctions become a construction?

The **foldback junction** closes the loop end. The **basal junction** lies at the
open end, where an adapter can pair with the source. A sequence that binds a
primer early can also pair with the adapter later. HOP checks local choices
together because they share bases, cuts, and material requirements.

In the study's worked preparation, copying the source makes a duplex containing
both stem arms. Cleavage and fragment removal expose the regions that fold back
and pair with the adapter. Ligation joins the retained DNA and adapter into one
strand. A second amplification makes a duplex from the hairpin. Cutting that
duplex releases the insert.

<p align="center">
  <img src="../../assets/preparation-route.webp" width="740" alt="Worked preparation from the source oligo through hairpin assembly and release of a duplex insert.">
</p>

Orange marks the supplied stem. Blue and green mark the basal and foldback
flanks. The [requested product](../guides/design-a-construction.md) determines
which steps and materials HOP must check.

## What can the search change?

HOP varies the loop, added pairing, ends, enzymes, and materials within the
request's permissions. You can fix a material to reuse it or let HOP fill in
permitted bases, such as a primer-binding handle. Inspect the
[resolved request](../guides/discover-designs/refine-the-search.md#control-the-construction-context)
to see the limits in effect.

On the released insert, `left_gap` and `right_gap` count paired bases between
each sticky end and the supplied stem. The
[parameter reference](../reference/molecular-parameters.md) defines these
measurements for each stage.

## What makes a complete preparation valid?

A complete preparation satisfies the declared sequence, geometry, and material
requirements through the requested product. HOP checks the selected junctions
together so that the same source, primers, and any adapter support every step.

Permissions govern which choices are eligible. Compactness and diversity can
guide which choices HOP tries first. A computing limit leaves unexamined
choices unresolved. See [how to interpret search results](../discovery/overview.md)
for coverage, exclusions, and stopping conditions.

## What can you conclude?

Compare products at the same molecular stage. Several preparations can yield
the same product through different materials or processing steps.

[Verification](../provenance/overview.md) checks that a saved preparation follows
from its inputs. For a released insert, check its sticky ends against the intended
cloning destination. Experimental observations establish how a preparation
performs in the lab.
