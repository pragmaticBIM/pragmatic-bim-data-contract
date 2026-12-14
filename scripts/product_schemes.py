"""Notation prefix to SKOS scheme IRI base for the abstract product vocabularies.

Shared by the classification generators and by the (unpublished) cost tooling under
`temp/cost/scripts/`, so both resolve a product notation to the same concept IRI.
"""

from __future__ import annotations

SCHEME_IRI_PREFIXES = {
    "SWP-": "https://pragmaticbim.ch/c/wall-separator-product/",
    "SSP-": "https://pragmaticbim.ch/c/slab-separator-product/",
    "DCP-": "https://pragmaticbim.ch/c/door-connector-product/",
    "WICP-": "https://pragmaticbim.ch/c/window-connector-product/",
    "FCP-": "https://pragmaticbim.ch/c/floor-covering-product/",
    "WCP-": "https://pragmaticbim.ch/c/wall-covering-product/",
    "CCP-": "https://pragmaticbim.ch/c/ceiling-covering-product/",
    "FaCP-": "https://pragmaticbim.ch/c/facade-covering-product/",
    "RCP-": "https://pragmaticbim.ch/c/roof-covering-product/",
    "FDP-": "https://pragmaticbim.ch/c/foundation-product/",
    "SFP-": "https://pragmaticbim.ch/c/site-facility-product/",
    "CLP-": "https://pragmaticbim.ch/c/column-product/",
    "BMP-": "https://pragmaticbim.ch/c/beam-product/",
    "SRP-": "https://pragmaticbim.ch/c/stair-product/",
    "RAP-": "https://pragmaticbim.ch/c/railing-product/",
    "JTP-": "https://pragmaticbim.ch/c/joint-product/",
    "MUP-": "https://pragmaticbim.ch/c/mep-unit-product/",
    "MTP-": "https://pragmaticbim.ch/c/mep-terminal-product/",
}


def notation_to_iri(notation: str) -> str:
    for prefix, base in SCHEME_IRI_PREFIXES.items():
        if notation.startswith(prefix):
            return f"{base}{notation}"
    return notation
