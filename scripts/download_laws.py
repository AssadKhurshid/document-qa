"""Download the laws below from gesetze-im-internet.de and write one JSON line per §.

    python scripts/download_laws.py      # -> data/laws/<slug>.xml and data/sections.jsonl

Laws change: the site always serves the current version, so note the download date with results.
"""

import dataclasses
import json
import pathlib
import urllib.request
from datetime import date

from docqa.laws import parse_law, xml_from_zip

# URL slug on the site -> what letters it answers. Federal laws only: the Rundfunkbeitrag (TV
# licence fee) is a state treaty and is not on this site.
LAWS = {
    "bmg": "registering an address (Anmeldung, Abmeldung)",
    "aufenthg_2004": "residence permits, visas, foreigners' authority",
    "sgb_2": "Buergergeld and the Jobcenter",
    "ao_1977": "tax office procedure and deadlines",
    "vwvfg": "how federal authorities decide (hearing, notice, deadlines)",
    "vwgo": "objection (Widerspruch) and court action against a decision",
}
URL = "https://www.gesetze-im-internet.de/{}/xml.zip"
DATA = pathlib.Path("data")

(DATA / "laws").mkdir(parents=True, exist_ok=True)
sections = []
for slug in LAWS:
    with urllib.request.urlopen(URL.format(slug), timeout=60) as response:
        xml = xml_from_zip(response.read())
    (DATA / "laws" / f"{slug}.xml").write_bytes(xml)
    law_sections = parse_law(xml)
    sections += law_sections
    print(f"{slug}: {len(law_sections)} sections ({law_sections[0].law})")

lines = (json.dumps({"id": s.id, **dataclasses.asdict(s)}, ensure_ascii=False) + "\n" for s in sections)
(DATA / "sections.jsonl").write_text("".join(lines), encoding="utf-8")
print(f"{len(sections)} sections from {len(LAWS)} laws, downloaded {date.today()}")
