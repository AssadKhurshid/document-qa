# document-qa

Understand German official letters by asking the law itself. A question such as "How long do I have to register after moving?" returns the law sections that answer it (BMG § 17: two weeks) and a plain-language answer that cites them. Retrieval quality is measured on a fixed question set, not guessed.

> Work in progress (Bureaucracy Buddy v2). Not legal advice.

## Results
| Retrieval | Questions | Hit-rate@5 |
| --- | --- | --- |
| _tbd_ | | |

## Run it
```bash
pip install -e ".[dev]"
pytest
python scripts/download_laws.py   # laws -> data/sections.jsonl, one line per §
```

## How it works
_tbd_

## Limitations
- **Federal laws only, six of them.** State law is not covered, so letters about the Rundfunkbeitrag (TV licence fee, a state treaty) or school matters find nothing to cite.
- **Current version only.** The site serves the law as it stands today; a letter from last year may refer to an older version.

## Data
Six laws that official letters often cite, split into one record per § (downloaded 4 Dec 2026, repealed sections left out):

| Law | Covers | Sections |
| --- | --- | --- |
| BMG | registering an address (Anmeldung, Abmeldung) | 58 |
| AufenthG | residence permits, visas | 200 |
| SGB II | Bürgergeld, Jobcenter | 141 |
| AO | tax office procedure and deadlines | 496 |
| VwVfG | how federal authorities decide (hearing, notice) | 130 |
| VwGO | objection (Widerspruch) and court action | 212 |
| **total** | | **1,237** |

German federal laws from [gesetze-im-internet.de](https://www.gesetze-im-internet.de/) (Federal Ministry of Justice). Laws are official works without copyright (§ 5 UrhG). Not stored in this repo.
