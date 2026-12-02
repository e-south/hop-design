"""Every physical enzyme footprint has its own nearby, addressed name."""

import json
from types import SimpleNamespace as NS
from xml.etree import ElementTree as ET

from hop_design.export.construction.molecular.recognition_sites import recognition_site_overlays


def test_compact_overview_names_distinct_footprints_of_the_same_enzyme():
    from hop_design.export.construction.molecular.teaching_annotations.layout import (
        OverviewLabels,
        compact_recognition_overlays,
    )

    points = {
        (strand, i): (100 + i * 16, 160) for strand in ("retained", "coincident") for i in range(20)
    }
    sites = []
    for name, strand, start in (
        ("first", "retained", 0),
        ("separate", "retained", 12),
        ("same-drawing", "coincident", 0),
    ):
        addresses = [NS(strand_id=strand, index=i) for i in range(start, start + 5)]
        sites.append(
            NS(
                site_id=name,
                enzyme_id="same",
                enzyme_name="Nickase",
                role="basal_nick",
                orientation="forward",
                presence="partial",
                substrate_eligibility="unassessed",
                orientation_path=addresses,
                recognition=addresses,
            )
        )
    projection = NS(
        operations=(),
        recognition_sites=sites,
        state=NS(state_id="state", pairings=(), phase=NS(value="adapter_ligated")),
        bases=(),
        layout_frame=None,
    )
    labels = OverviewLabels(points, width=560, size=24)
    root = ET.fromstring(
        "<svg>" + compact_recognition_overlays(projection, points, labels) + "</svg>"
    )
    addressed = {
        frozenset(json.loads(group.attrib["data-site-labels"]))
        for group in root.findall(".//*[@data-site-labels]")
    }
    assert addressed == {frozenset({"first", "same-drawing"}), frozenset({"separate"})}
    assert len(root.findall(".//*[@data-site-id]")) == 3
    assert len(root.findall(".//*[@data-site-leader]")) == 2


def test_repeated_sites_keep_both_addressed_footprints_and_names():
    sites = []
    points = {("strand", i): (100 + i * 16, 160) for i in range(20)}
    for index, start in enumerate((0, 12)):
        addresses = [NS(strand_id="strand", index=i) for i in range(start, start + 5)]
        sites.append(
            NS(
                site_id=f"site-{index}",
                role="basal_nick",
                enzyme_name="Nickase",
                orientation="forward",
                presence="complete",
                substrate_eligibility="eligible",
                orientation_path=addresses,
                recognition=addresses,
            )
        )
    projection = NS(
        operations=(),
        recognition_sites=sites,
        state=NS(state_id="state", pairings=(), phase=NS(value="duplex")),
        bases=(),
        layout_frame=None,
    )
    root = ET.fromstring("<svg>" + recognition_site_overlays(projection, points) + "</svg>")
    assert len([e for e in root.iter() if e.get("data-site-id")]) == 2
    assert len([e for e in root.iter() if e.get("data-members")]) == 2
    assert len([e for e in root.iter() if e.get("data-label-kind") == "recognition"]) == 2
    assert {e.get("data-label-for-site") for e in root.iter() if e.get("data-label-for-site")} == {
        "site-0",
        "site-1",
    }


def test_strand_aware_names_preserve_every_site_status_and_side():
    points = {
        (strand, i): (100 + i * 16, y)
        for strand, y in (("top", 100), ("bottom", 160))
        for i in range(20)
    }
    sites = []
    for index, (strand, start, presence) in enumerate(
        (
            ("top", 0, "partial"),
            ("top", 12, "partial"),
            ("bottom", 0, "partial"),
            ("bottom", 12, "complete"),
        )
    ):
        addresses = [NS(strand_id=strand, index=i) for i in range(start, start + 5)]
        sites.append(
            NS(
                site_id=f"site-{index}",
                role="basal_nick",
                enzyme_name="Nickase",
                orientation="forward",
                presence=presence,
                substrate_eligibility="eligible",
                orientation_path=addresses,
                recognition=addresses,
            )
        )
    projection = NS(
        operations=(),
        recognition_sites=sites,
        state=NS(state_id="state", pairings=(), phase=NS(value="duplex")),
        bases=(),
        layout_frame=None,
    )
    root = ET.fromstring(
        "<svg>" + recognition_site_overlays(projection, points, strand_labels=True) + "</svg>"
    )
    groups = {
        tuple(json.loads(e.get("data-site-labels")))
        for e in root.iter()
        if e.get("data-site-labels")
    }
    assert groups == {("site-0",), ("site-1",), ("site-2",), ("site-3",)}
    assert len([e for e in root.iter() if e.get("data-recognition-footprint")]) == 4
    assert sorted(e.text for e in root.iter() if e.get("data-label-kind") == "recognition") == [
        "Nickase",
        "Nickase*",
        "Nickase*",
        "Nickase*",
    ]


def test_short_partial_sites_keep_their_mapped_span_and_normal_band_height():
    address = NS(strand_id="source", index=0)
    site = NS(
        site_id="later-cut",
        role="end_generation",
        enzyme_name="Type IIS",
        orientation="forward",
        presence="partial",
        substrate_eligibility="unassessed",
        orientation_path=(),
        recognition=(address,),
        reference_base_count=12,
        mapped_reference_bases=1,
    )
    projection = NS(
        operations=(),
        recognition_sites=(site,),
        bases=(),
        layout_frame=None,
        state=NS(state_id="source", pairings=(), phase=NS(value="source_ssdna")),
    )
    root = ET.fromstring(
        "<svg>" + recognition_site_overlays(projection, {("source", 0): (80, 100)}) + "</svg>"
    )
    assert root.findall(".//*[@data-recognition-footprint]")
    assert root.find(".//*[@data-recognition-remnant]") is None
    assert "1 of 12 precursor bases" in root.find(".//title").text
    assert root.findall('.//*[@data-label-kind="recognition"]')
