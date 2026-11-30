"""Turns a result directory slug (``<planes>__<families>__<lump>``) into English.

Every heading, table row, figure title, axis tick and legend entry goes through
:func:`case_sentence` or one of the shorter forms here.
"""

from __future__ import annotations

from dataclasses import dataclass

#: Word the reports use for each free-family letter.
FAMILY_WORD = {
    "k1": "gradients",
    "b": "bends",
    "dy": "offsets",
    "t": "rolls",
    "k0s": "skew dipole errors",
    "k1s": "skew gradient errors",
    "g": "BPM and corrector gains",
    "r": "BPM rolls",
}

#: Parametrisation: ``bpm-family`` ties the quadrupoles by cell and QFO/QDE family (48 quadrupoles, 16 cells).
LUMP_PHRASE = {
    "bpm-family": "lumped to 32 knobs by cell",
}

#: Knob count per lump, for narrow table columns.
LUMP_COUNT = {
    "bpm-family": "32",
}


@dataclass(frozen=True)
class Case:
    """One fitted option, with every name a report might need."""

    slug: str
    planes: str
    families: str
    lump: str

    @property
    def family_list(self) -> list[str]:
        return [part for part in self.families.split("+") if part]

    @property
    def families_phrase(self) -> str:
        """``k1+t`` -> ``gradients and rolls``."""
        words = [FAMILY_WORD.get(part, part) for part in self.family_list]
        if not words:
            return "nothing free"
        if len(words) == 1:
            return words[0]
        return ", ".join(words[:-1]) + " and " + words[-1]

    @property
    def lump_phrase(self) -> str:
        return LUMP_PHRASE.get(self.lump, self.lump)

    @property
    def heading(self) -> str:
        """The section heading: ``Gradients and rolls, one knob per magnet``."""
        text = f"{self.families_phrase}, {self.lump_phrase}"
        return text[0].upper() + text[1:]

    @property
    def short(self) -> str:
        """A figure tick label: short enough for an axis, still English."""
        return f"{self.families_phrase}, {LUMP_COUNT.get(self.lump, self.lump)}"

    @property
    def sentence(self) -> str:
        """The full description."""
        return f"{self.families_phrase} free, {self.lump_phrase}, fitted with delta orbits"


def parse_case(slug: str) -> Case:
    """``none__k1+t__bpm-family`` -> the :class:`Case`; a non-three-part slug (start model) gets empty fields."""
    parts = slug.split("__")
    if len(parts) != 3:
        return Case(slug=slug, planes="", families="", lump="")
    return Case(slug=slug, planes=parts[0], families=parts[1], lump=parts[2])


#: Options that are not a POCO case slug, and their names.
OTHER_OPTIONS = {
    "start-model": "start model",
}


def display_name(slug: str) -> str:
    """Any option name as something a reader can read, start model included."""
    case = parse_case(slug)
    if not case.families:
        return OTHER_OPTIONS.get(slug, slug)
    return case.short


def case_heading(slug: str) -> str:
    """The section heading for a case, as a plain-English sentence."""
    case = parse_case(slug)
    return case.heading if case.families else display_name(slug)


def case_sentence(slug: str) -> str:
    """The full one-line description of a case, orbit-matching mode included."""
    case = parse_case(slug)
    return case.sentence if case.families else display_name(slug)


@dataclass(frozen=True)
class Page:
    """One report page: the options it compares, and how they are named."""

    slug: str
    title: str
    lede: str
    cases: tuple[str, ...]

    @property
    def case_objects(self) -> list[Case]:
        return [parse_case(slug) for slug in self.cases]

    def label(self, slug: str) -> str:
        """What this page calls one of its options, in a heading or on an axis."""
        case = parse_case(slug)
        if not case.families:
            return display_name(slug)
        return case.heading


#: Fitted options, in page order. Delta orbits only: a reference orbit is subtracted from both planes.
DELTA_FAMILIES = ("k1", "k1+t", "k1+t+g", "k1+t+g+r")

#: What each option frees beyond the one before it, and why it is there.
LEDES = {
    "k1": (
        "A reference orbit is subtracted from both planes, so this is a pure response measurement. "
        "A constant kick cancels, so bends and quadrupole offsets are not fitted. "
        "Only the quadrupole gradients are free."
    ),
    "k1+t": (
        "A reference orbit is subtracted from both planes. A quadrupole roll does not cancel: "
        "its skew kick goes as the beam position at the magnet, which the correctors change. "
        "Gradients and rolls are free."
    ),
    "k1+t+g": (
        "Gradients and rolls as in the previous option, plus a gain per BPM and plane and per corrector. "
        "The rolls are always free here: without them the vertical BPM gains absorb the vertical "
        "dispersion error. The mean DVT gain is held at zero, so the vertical BPM gains carry the "
        "common scale."
    ),
    "k1+t+g+r": (
        "The previous option plus one roll per BPM, which mixes the horizontal and vertical "
        "readings of that BPM. The BPM roll is fitted only together with the gains."
    ),
}


def page_slug(families: str) -> str:
    return families.replace("+", "-")


def _page(families: str) -> Page:
    case = f"none__{families}__bpm-family"
    return Page(
        slug=page_slug(families),
        title=parse_case(case).heading,
        lede=LEDES[families],
        cases=(case,),
    )


#: One page per fitted option, in nav order.
PAGES = tuple(_page(families) for families in DELTA_FAMILIES)

#: Every fitted option together, for the scenario comparison.
SCENARIO_PAGE = Page(
    slug="scenarios",
    title="Scenario comparison",
    lede="",
    cases=tuple(case for page in PAGES for case in page.cases),
)


def every_page_case() -> list[str]:
    """Every POCO case any page shows, deduplicated, in page order."""
    return list(
        dict.fromkeys(
            slug
            for page in PAGES
            for slug in page.cases
            if slug not in OTHER_OPTIONS
        )
    )


#: Fit mode the perturbation figures' fitted half is drawn from; fixed across campaigns.
LOCO_OPTICS_MODE = "multi"

#: ``(slug, case, what the fit could move)``; the slug names the figure folder and page.
LOCO_OPTICS_FITS = (
    ("gradients", "none__k1__bpm-family", "gradients only"),
    ("rolls", "none__k1+t__bpm-family", "gradients and rolls"),
    ("gains", "none__k1+t+g__bpm-family", "gradients, rolls, BPM and corrector gains"),
    ("bpm-rolls", "none__k1+t+g+r__bpm-family", "gradients, rolls, BPM and corrector gains and BPM rolls"),
)

#: Default fit.
LOCO_OPTICS_CASE = LOCO_OPTICS_FITS[0][1]
