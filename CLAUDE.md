# document-qa (Bureaucracy Buddy v2)

What: help people understand German official letters. A question (or a letter) goes in; the
relevant law sections come back with a plain-language answer that cites them (e.g. "BMG § 17").
v1 (BureaucracyBuddy-MVP) was one Streamlit file sending text to an LLM, no retrieval, no tests.
Target employers: Siemens (GenAI). Dates: 24 Dec 2026 - 23 Jan 2027 (started early, 3 Dec).
Done when: FastAPI backend, TypeScript frontend, Azure deploy, GitHub Actions CI/CD, small eval
set with retrieval hit-rate. LangChain only if really used.

Data: German federal laws from gesetze-im-internet.de (XML per law). Official works, no copyright
(§ 5 UrhG). Start with laws that letters often cite: BMG (Anmeldung), AufenthG, ... Downloaded
by a script into data/, never committed. Tests use small synthetic XML; CI never downloads.
Letters: only synthetic sample letters in git, never real ones (names, addresses, IDs).
Not legal advice: the app must say so. Never Fraunhofer or BTU data or code.

Package: src/docqa/   Tests: tests/   Scripts: scripts/
Commands:
- install: pip install -e ".[dev]"
- test:    pytest
- lint:    ruff check .

Milestones (tick them in the 365 Build Log):
1. Law loader: gesetze-im-internet XML -> one record per § (law, number, title, text); download script
2. Eval set (30-50 questions, each with the correct §) + BM25 baseline: hit-rate@5
3. Embedding retrieval (multilingual) vs BM25, same eval set; hybrid if it helps
4. Cited answers: LLM behind one function (Groq/Ollama in dev, Azure OpenAI deployed); answer must
   cite the § it used
5. FastAPI backend + TypeScript frontend (question or synthetic letter in, answer + sources out)
6. Docker, Azure deploy via GitHub Actions, README (results, limitations). Create the Azure free
   account only in this week: its credit lasts 30 days

Current status: eval set drafted (63 questions, EN + DE, gold § checked against the 4 Dec text; second review pending). Next: BM25 on English vs German questions, hit-rate and recall @1/3/5/10.
