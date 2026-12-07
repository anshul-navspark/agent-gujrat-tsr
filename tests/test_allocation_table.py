"""Partition / distribution allocations must render as a table, not prose.

The lawyer rebuilt this table by hand on both the Bodki 44 and 44/p1 reports
(2026-07-28 review), so the generator emits it directly.
"""
import pytest

from tsr_generator.document.docx_generator import _parse_allocation_table

DESC = (
    "That the said Lachhiben Rukhadbhai Bhadarka, Nathiben Rukhadbhai Bhadarka, "
    "Najubhai Hamabhai Bhammar and Hiteshbhai Hamabhai Bhammar distributed their "
    "joint land bearing Survey No. 44(125), 208p2(125) measuring 3-68-27 Hectare "
    "among themselves as follows:-\n"
    "Lachhiben Rukhadbhai Bhadarka, Najubhai Hamabhai Bhammar and Hiteshbhai "
    "Hamabhai Bhammar (joint account) - Survey No. 208/p2 - 1-70-98\n"
    "Nathiben Rukhadbhai Bhadarka (independent account) - Survey No. 44 - 1-29-46\n"
    "Najubhai Hamabhai Bhammar and Hiteshbhai Hamabhai Bhammar (joint account) "
    "- Survey No. 44 - 0-67-83\n"
    "\n"
    "The distribution/Partition of the shares as mentioned above was recorded "
    "based on their application, deed of partition and affidavits before the Notary."
)


def test_parses_three_allocation_rows():
    parsed = _parse_allocation_table(DESC)
    assert parsed is not None
    _, rows, _ = parsed
    assert len(rows) == 3
    assert rows[1]["name"] == "Nathiben Rukhadbhai Bhadarka (independent account)"
    assert rows[1]["survey"] == "44"
    assert rows[1]["area"] == "1-29-46"


def test_areas_match_the_source_record():
    """Areas must sum to the stated joint total 3-68-27."""
    _, rows, _ = _parse_allocation_table(DESC)
    assert [r["area"] for r in rows] == ["1-70-98", "1-29-46", "0-67-83"]


def test_lead_in_and_closing_are_preserved():
    pre, _, post = _parse_allocation_table(DESC)
    assert pre.startswith("That the said")
    assert pre.rstrip().endswith("as follows:-")
    assert "affidavits before the Notary" in post


def test_numbered_rows_are_accepted():
    """_number_names_after_follows may prefix rows with '1.' before we parse."""
    numbered = DESC.replace("Lachhiben Rukhadbhai Bhadarka, Najubhai",
                            "1. Lachhiben Rukhadbhai Bhadarka, Najubhai")
    parsed = _parse_allocation_table(numbered)
    assert parsed is not None
    assert not parsed[1][0]["name"].startswith("1.")


def test_single_allocation_stays_prose():
    """One beneficiary is a sentence, not a table - matches the prompt rule."""
    one = ("That X distributed his land as follows:-\n"
           "Nathiben Rukhadbhai Bhadarka - Survey No. 44 - 1-29-46")
    assert _parse_allocation_table(one) is None


def test_non_allocation_description_is_untouched():
    assert _parse_allocation_table(
        "That Rukhadbhai Lakhabhai Bhadarka took a loan of Rs. 2,25,000/- on land "
        "bearing Survey No. 44(125) from Bank of India, Talaja Branch."
    ) is None


# --- Order inside the chain-of-title cell -------------------------------------
# User, 07-12-2026, on the Kindar Kheda drafts (619 Entry 3329, 624 Entry 2843):
# "first comes entry then table". The cell must read: the entry text, then the
# table, then the closing sentence, then the certification. The renderer used to
# put the table above the entry text.

def _cell_order(cell):
    out = []
    for child in cell._tc.iterchildren():
        tag = child.tag.split("}")[1]
        if tag == "tbl":
            out.append("TABLE")
        elif tag == "p":
            out.append("".join(t.text or "" for t in child.iter()
                               if t.tag.endswith("}t")))
    return out


def _render_one(description, entry_type="PARTITION"):
    from docx import Document
    from tsr_generator.document.docx_generator import add_chain_of_title_section
    from tsr_generator.extractors.entry_schema import GenericEntry

    doc = Document()
    entry = GenericEntry(entry_number="2843", date="07/05/2016", type=entry_type,
                         formatted_description=description, entry_status="certified",
                         certification_official="C.O. Porbandar",
                         certification_date="27/06/2016")
    add_chain_of_title_section(doc, [entry], ["2843"])
    cells = [c for t in doc.tables for r in t.rows for c in r.cells if c.tables]
    assert len(cells) == 1, "expected exactly one cell holding a nested table"
    return _cell_order(cells[0])


def test_entry_text_comes_before_the_allocation_table():
    order = _render_one(DESC)
    assert order[0].startswith("Entry No. 2843 Dated 07/05/2016 That the said")
    assert order[0].rstrip().endswith("as follows:-")
    assert order[1] == "TABLE"
    assert "affidavits before the Notary" in order[2]
    assert order[3] == "The Entry is certified by C.O. Porbandar on 27/06/2016."
    assert order[-1] != "TABLE"        # Word needs a paragraph to close the cell


def test_entry_text_comes_before_the_survey_correction_table():
    desc = ("That the survey numbers were corrected as follows: Survey No. / Error / "
            "Correction 98/p10 ! 98/p25 / Survey No. 98/p10.")
    order = _render_one(desc, entry_type="CORRECTION")
    assert order[0].startswith("Entry No. 2843 Dated 07/05/2016 That the survey numbers")
    assert order[1] == "TABLE"
    assert order[-1].startswith("The Entry is certified")
