import io
import zipfile

import docqa
from docqa.laws import parse_law, xml_from_zip

# Same structure as a gesetze-im-internet.de file, made up and much shorter.
XML = """<?xml version="1.0" encoding="UTF-8" ?>
<dokumente>
  <norm><metadaten><jurabk>TG 2026</jurabk><amtabk>TG</amtabk><langue>Testgesetz</langue></metadaten></norm>
  <norm><metadaten><jurabk>TG 2026</jurabk><enbez>Inhaltsübersicht</enbez></metadaten>
    <textdaten><text format="XML"><Content><TOC><P>§ 1 Zweck</P></TOC></Content></text></textdaten></norm>
  <norm><metadaten><jurabk>TG 2026</jurabk><enbez>§ 1</enbez><titel format="XML">Zweck</titel></metadaten>
    <textdaten><text format="XML"><Content>
      <P>(1) Wer eine Wohnung <B>bezieht</B>,
         meldet sich an.</P>
      <P>(2) Die Frist beträgt zwei Wochen.</P>
    </Content></text></textdaten></norm>
  <norm><metadaten><jurabk>TG 2026</jurabk><enbez>§ 2</enbez><titel format="XML">Frist</titel></metadaten>
    <textdaten><text format="XML"><Content><P>Siehe § 1.</P></Content></text></textdaten></norm>
  <norm><metadaten><jurabk>TG 2026</jurabk><enbez>§ 3</enbez><titel format="XML">(weggefallen)</titel></metadaten>
    <textdaten><text format="XML"><Content><P/></Content></text></textdaten></norm>
</dokumente>
""".encode()


def test_package_imports():
    assert docqa.__version__ == "0.1.0"


def test_keeps_only_numbered_sections():
    sections = parse_law(XML)
    # official short name "TG", not "TG 2026"; no title page, contents or repealed § 3
    assert [s.id for s in sections] == ["TG § 1", "TG § 2"]
    assert [s.title for s in sections] == ["Zweck", "Frist"]


def test_one_line_per_paragraph():
    first = parse_law(XML)[0]
    assert first.text.splitlines() == [
        "(1) Wer eine Wohnung bezieht, meldet sich an.",  # inline markup and line breaks flattened
        "(2) Die Frist beträgt zwei Wochen.",
    ]


def test_xml_from_zip_ignores_images():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("BJNR0001.xml", XML)
        archive.writestr("table_1.jpg", b"\xff\xd8 not really a jpeg")
    assert parse_law(xml_from_zip(buffer.getvalue()))[0].id == "TG § 1"
