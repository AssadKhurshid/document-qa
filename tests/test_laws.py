import docqa
from docqa.laws import parse_law

# Same structure as a gesetze-im-internet.de file, made up and much shorter.
XML = """<?xml version="1.0" encoding="UTF-8" ?>
<dokumente>
  <norm><metadaten><jurabk>TG</jurabk><langue>Testgesetz</langue></metadaten></norm>
  <norm><metadaten><jurabk>TG</jurabk><enbez>Inhaltsübersicht</enbez></metadaten>
    <textdaten><text format="XML"><Content><TOC><P>§ 1 Zweck</P></TOC></Content></text></textdaten></norm>
  <norm><metadaten><jurabk>TG</jurabk><enbez>§ 1</enbez><titel format="XML">Zweck</titel></metadaten>
    <textdaten><text format="XML"><Content>
      <P>(1) Wer eine Wohnung <B>bezieht</B>,
         meldet sich an.</P>
      <P>(2) Die Frist beträgt zwei Wochen.</P>
    </Content></text></textdaten></norm>
  <norm><metadaten><jurabk>TG</jurabk><enbez>§ 2</enbez><titel format="XML">Frist</titel></metadaten>
    <textdaten><text format="XML"><Content><P>Siehe § 1.</P></Content></text></textdaten></norm>
  <norm><metadaten><jurabk>TG</jurabk><enbez>§ 3</enbez><titel format="XML">(weggefallen)</titel></metadaten>
    <textdaten><text format="XML"><Content><P/></Content></text></textdaten></norm>
</dokumente>
""".encode()


def test_package_imports():
    assert docqa.__version__ == "0.1.0"


def test_keeps_only_numbered_sections():
    sections = parse_law(XML)
    assert [s.id for s in sections] == ["TG § 1", "TG § 2"]  # no title page, contents or repealed § 3
    assert [s.title for s in sections] == ["Zweck", "Frist"]


def test_one_line_per_paragraph():
    first = parse_law(XML)[0]
    assert first.text.splitlines() == [
        "(1) Wer eine Wohnung bezieht, meldet sich an.",  # inline markup and line breaks flattened
        "(2) Die Frist beträgt zwei Wochen.",
    ]
