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
```

## How it works
_tbd_

## Limitations
_tbd_

## Data
German federal laws from [gesetze-im-internet.de](https://www.gesetze-im-internet.de/) (Federal Ministry of Justice). Laws are official works without copyright (§ 5 UrhG). Not stored in this repo.
