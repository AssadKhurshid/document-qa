"""Read a law from gesetze-im-internet.de XML into one record per section (§).

Each law is one XML file of <norm> elements. A section looks like:

    <norm><metadaten><jurabk>BMG</jurabk><enbez>§ 17</enbez><titel>Anmeldung, Abmeldung</titel></metadaten>
    <textdaten><text><Content><P>(1) Wer eine Wohnung bezieht, ...</P><P>(2) ...</P></Content></text></textdaten></norm>

Norms without a § number (title page, table of contents, annexes) and repealed sections are skipped. One record per §
is the unit we retrieve and cite: small enough to point at, big enough to answer a question.
"""

import xml.etree.ElementTree as ET
from dataclasses import dataclass


@dataclass(frozen=True)
class Section:
    law: str  # short name, e.g. "BMG"
    number: str  # e.g. "§ 17"
    title: str
    text: str  # one line per paragraph (Absatz)

    @property
    def id(self) -> str:
        return f"{self.law} {self.number}"


def _flat(element: ET.Element | None) -> str:
    """All text inside element on one line. str.split() also splits on the non-breaking
    spaces the XML uses ("§\xa017"), so "§ 17" always has a plain space."""
    return "" if element is None else " ".join("".join(element.itertext()).split())


def parse_law(xml: bytes) -> list[Section]:
    sections = []
    for norm in ET.fromstring(xml).iter("norm"):
        number = _flat(norm.find("metadaten/enbez"))
        content = norm.find("textdaten/text/Content")
        if not number.startswith("§") or content is None:
            continue
        paragraphs = [line for line in (_flat(child) for child in content) if line]
        if not paragraphs:  # repealed: title "(weggefallen)", empty text, nothing to retrieve
            continue
        sections.append(
            Section(
                law=_flat(norm.find("metadaten/jurabk")),
                number=number,
                title=_flat(norm.find("metadaten/titel")),
                text="\n".join(paragraphs),
            )
        )
    return sections
