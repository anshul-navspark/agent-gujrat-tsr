"""The render seam: extraction JSON -> .docx, with no model call.

These tests pin the two things that make the seam worth having:
  1. `gujtsr.render.render_tsr` refuses bad input with a sentence a lawyer can
     act on, instead of leaking a KeyError/TypeError traceback.
  2. There is exactly ONE render implementation — the PDF pipeline and the
     JSON-in path produce the same document. If someone copy-pastes the
     drafting logic, `test_pdf_pipeline_and_render_seam_agree` goes red.

No network, no LLM: the extraction step is mocked.
"""

import copy
import json
import re
import zipfile

import pytest

from gujtsr.render import render_tsr
from tsr_generator.api.tsr_generator_optimized import render_tsr_from_extraction
from tests.utils.compare_docx import get_docx_text


# ---------------------------------------------------------------------------
# Fixture: the shape build_unified_prompt() asks the model for. Documented in
# references/extraction-rules.md.
# ---------------------------------------------------------------------------

def _extraction():
    return {
        "land_details": {
            "village_name": "Trambo",
            "taluka_name": "Abdasa",
            "district_name": "Kutch",
            "survey_number": "150/p1",
            "old_survey_number": "",
            "total_area": "1-88-48",
            "nature_of_land": "Old Tenure, Agricultural",
            "owner": "Mer Deva Depa",
        },
        "entry_numbers": ["44", "607"],
        "mutation_entries": [
            {
                "entry_number": "44",
                "date": "14/05/2005",
                "type": "LOAN",
                "description": (
                    "That Mer Deva Depa took a loan of Rs. 20,000/- on land "
                    "bearing Survey No. 150/p1(215) from Bank of India, "
                    "Modhvada Branch."
                ),
                "entry_status": "certified",
                "certification_status": "certified",
                "certification_official": "C.O. Abdasa",
                "certification_date": "21/06/2005",
            },
            {
                "entry_number": "607",
                "date": "03/09/2011",
                "type": "SALE",
                "description": (
                    "That Mer Deva Depa sold Survey No. 150/p1 measuring "
                    "1-88-48 Hectare to Bhagubhai Ghohabhai for a "
                    "consideration of Rs. 200000/- (market value Rs. "
                    "295020/-) vide document no. 1421 dated 03/09/2011."
                ),
                "entry_status": "certified",
                "certification_status": "certified",
                "certification_official": "C.O. Abdasa",
                "certification_date": "12/09/2011",
            },
        ],
    }


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------

def test_render_tsr_writes_a_docx(tmp_path):
    out = tmp_path / "TSR_Kutch_Abdasa_Trambo_150p1.docx"
    result = render_tsr(_extraction(), str(out))

    assert result["success"] is True, result
    assert result["output_path"] == str(out)
    assert result["entries"] == 2
    assert result["size_bytes"] > 0
    assert out.exists()

    text = "\n".join(get_docx_text(str(out)))
    assert "Trambo" in text
    assert "150/p1" in text
    # Both entries reached the chain of title
    assert "Bank of India" in text
    assert "Bhagubhai Ghohabhai" in text


def test_render_tsr_creates_missing_output_directory(tmp_path):
    out = tmp_path / "nested" / "deeper" / "t.docx"
    result = render_tsr(_extraction(), str(out))
    assert result["success"] is True, result
    assert out.exists()


def test_render_keeps_the_live_word_cross_references(tmp_path):
    """The findings must cite the charge with a Word REF field, not a static
    number. That regeneration pass lives inside create_tsr_document and only
    fires when mutation_entries are forwarded — dropping them silently
    de-links the delivered report."""
    out = tmp_path / "t.docx"
    assert render_tsr(_extraction(), str(out))["success"] is True

    xml = zipfile.ZipFile(out).read("word/document.xml").decode()
    assert "{{XREF" not in xml, "marker leaked into the document as literal text"
    # Entry 44 is a certified LOAN with no release -> an active encumbrance.
    assert re.search(r"REF\s+chainEntry44\s+\\r", xml), \
        "findings lost the live cross-reference to the charge entry"


# ---------------------------------------------------------------------------
# Bad input: an actionable sentence, never a traceback
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("mutate, must_mention", [
    # missing top-level keys
    (lambda e: e.pop("land_details"), "land_details"),
    (lambda e: e.pop("mutation_entries"), "mutation_entries"),
    # wrong types
    (lambda e: e.__setitem__("land_details", []), "land_details"),
    (lambda e: e.__setitem__("mutation_entries", {}), "mutation_entries"),
    (lambda e: e.__setitem__("mutation_entries", "44, 607"), "mutation_entries"),
    (lambda e: e.__setitem__("entry_numbers", "44"), "entry_numbers"),
    # a malformed entry inside an otherwise fine list
    (lambda e: e["mutation_entries"].__setitem__(1, "607"), "mutation_entries[1]"),
    (lambda e: e["mutation_entries"][0].pop("entry_number"), "mutation_entries[0]"),
    # nothing to report on
    (lambda e: (e.__setitem__("mutation_entries", []),
                e.__setitem__("entry_numbers", [])), "entry"),
])
def test_bad_input_returns_a_named_error(tmp_path, mutate, must_mention):
    extraction = _extraction()
    mutate(extraction)

    out = tmp_path / "t.docx"
    result = render_tsr(extraction, str(out))  # must not raise

    assert result["success"] is False
    assert must_mention in result["error"], result["error"]
    assert not out.exists(), "a rejected extraction must not leave a half-written file"


def test_non_object_extraction_is_rejected(tmp_path):
    for junk in ([], "land_details", 7, None):
        result = render_tsr(junk, str(tmp_path / "t.docx"))
        assert result["success"] is False
        assert "land_details" in result["error"]


def test_missing_output_path_is_rejected():
    result = render_tsr(_extraction(), "")
    assert result["success"] is False
    assert "output" in result["error"]


# ---------------------------------------------------------------------------
# Client resolution
# ---------------------------------------------------------------------------

def test_unknown_client_lists_the_valid_ids(tmp_path):
    from core.clients import get_client_library

    result = render_tsr(_extraction(), str(tmp_path / "t.docx"), client="acme_solar")

    assert result["success"] is False
    assert "acme_solar" in result["error"]
    for known in get_client_library().clients:
        assert known in result["error"], result["error"]


def test_known_client_renders(tmp_path):
    from core.clients import get_client_library

    known = next(iter(get_client_library().clients), None)
    if known is None:
        pytest.skip("clients.json defines no clients in this checkout")

    out = tmp_path / "t.docx"
    result = render_tsr(_extraction(), str(out), client=known)
    assert result["success"] is True, result
    assert out.exists()


# ---------------------------------------------------------------------------
# The regression that pins "one implementation"
# ---------------------------------------------------------------------------

def test_pdf_pipeline_and_render_seam_agree(tmp_path, monkeypatch):
    """generate_tsr_from_pdf_optimized must produce byte-for-text the same
    document as render_tsr_from_extraction for the same extraction.

    This is the whole point of the seam. If the drafting logic is ever
    copy-pasted back into the PDF pipeline, the two will drift and this fails.
    """
    from tsr_generator.api import tsr_generator_optimized as opt
    from tsr_generator.extractors.unified_extractor import UnifiedExtractionResult

    extraction = _extraction()

    fake = UnifiedExtractionResult()
    fake.success = True
    fake.land_details = copy.deepcopy(extraction["land_details"])
    fake.entry_numbers = list(extraction["entry_numbers"])
    fake.mutation_entries = copy.deepcopy(extraction["mutation_entries"])

    monkeypatch.setattr(opt, "extract_text_from_pdf", lambda _p: "irrelevant text")
    monkeypatch.setattr(opt, "extract_all_unified", lambda _t: fake)

    via_pdf = tmp_path / "via_pdf.docx"
    pdf_result = opt.generate_tsr_from_pdf_optimized(
        "does-not-exist.pdf", str(via_pdf), log_tokens=False)
    assert pdf_result["success"] is True, pdf_result

    via_json = tmp_path / "via_json.docx"
    json_result = render_tsr_from_extraction(copy.deepcopy(extraction), str(via_json))
    assert json_result["success"] is True, json_result

    assert get_docx_text(str(via_pdf)) == get_docx_text(str(via_json))
    assert pdf_result["entries_count"] == json_result["entries_count"]
    assert pdf_result["entry_types"] == json_result["entry_types"]
    assert pdf_result["land_details"] == json_result["land_details"]


def test_request_metadata_overrides_survive_the_split(tmp_path):
    """The client/layout key injection and the survey override moved into
    render_tsr_from_extraction with the rest of steps 3-5."""
    extraction = _extraction()
    out = tmp_path / "t.docx"

    result = render_tsr_from_extraction(extraction, str(out), request_metadata={
        "survey_number": "150/p2",
        "village": "Vayor",
        "client_name": "Acme Solar Private Limited",
        # "" means "omit this line" — a missing key would re-insert the default
        "client_cin": "",
        "tsr_profile": "final_sample_v1",
    })

    assert result["success"] is True, result
    land = result["land_details"]
    assert land["survey_number"] == "150/p2"
    assert land["village_name"] == "Vayor"
    assert land["client_name"] == "Acme Solar Private Limited"
    assert land["client_cin"] == ""
    assert land["tsr_profile"] == "final_sample_v1"

    text = "\n".join(get_docx_text(str(out)))
    assert "Acme Solar Private Limited" in text
    # Descriptions were rewired onto the overridden survey number
    assert "Survey No. 150/p2" in text


def test_render_from_extraction_reports_errors_instead_of_raising(tmp_path):
    """A failure inside the document build comes back as a dict, so the CLI
    prints JSON rather than a traceback."""
    extraction = _extraction()
    # A directory where the .docx should be -> docx.save() cannot write
    (tmp_path / "t.docx").mkdir()

    result = render_tsr_from_extraction(extraction, str(tmp_path / "t.docx"))
    assert result["success"] is False
    assert result["error"]


# ---------------------------------------------------------------------------
# The documented contract must stay in the repo
# ---------------------------------------------------------------------------

def test_extraction_rules_reference_matches_the_prompt_constants():
    """references/extraction-rules.md exists so an agent doing the extraction
    follows the same drafting conventions as the CLI. If the Python constants
    move and the file does not, the two paths start drafting differently."""
    from pathlib import Path
    from tsr_generator.extractors import unified_extractor as ux

    doc = Path(ux.__file__).resolve().parents[2] / "references" / "extraction-rules.md"
    assert doc.exists(), f"missing {doc}"
    body = doc.read_text(encoding="utf-8")

    for name in ("ENTRY_TYPE_RULES", "FORMATTING_RULES",
                 "DESCRIPTION_EXAMPLES", "CERTIFICATION_PATTERNS"):
        constant = getattr(ux, name).strip()
        assert constant in body, f"{name} in unified_extractor.py has drifted from {doc.name}"


def test_extraction_rules_reference_documents_the_json_contract():
    from pathlib import Path
    from tsr_generator.extractors import unified_extractor as ux

    doc = Path(ux.__file__).resolve().parents[2] / "references" / "extraction-rules.md"
    body = doc.read_text(encoding="utf-8")
    for key in ("land_details", "entry_numbers", "mutation_entries",
                "certification_official"):
        assert key in body, f"the JSON contract in {doc.name} does not mention {key}"
    # the documented example must itself be valid JSON
    block = re.search(r"```json\n(.*?)```", body, re.S)
    assert block, "no ```json contract block in extraction-rules.md"
    parsed = json.loads(block.group(1))
    assert set(parsed) >= {"land_details", "entry_numbers", "mutation_entries"}


def test_index_only_and_vide_order_rows_are_not_rewritten(tmp_path):
    """The drafting rules start these two descriptions WITHOUT "That", and an
    index-only entry has no certification on AnyRoR. The renderer used to emit
    "That However, ... The Entry is certified." and "That Vide order ..."
    (survey 26, Khirsara Kothara, 03-11-2026)."""
    from tsr_generator.document.docx_generator import INDEX_ONLY_MARKER
    data = _extraction()
    data["entry_numbers"] = ["102", "973"]
    data["mutation_entries"] = [
        {"entry_number": "102", "date": "", "type": "", "description": INDEX_ONLY_MARKER,
         "entry_status": "", "certification_status": "", "certification_official": "",
         "certification_date": ""},
        {"entry_number": "973", "date": "19/09/2008", "type": "ORDER",
         "description": "Vide order issued by Deputy Collector, Nakhatrana, the corrections "
                        "in the rights record are as follows:- 2. Survey No. 26(244).",
         "entry_status": "certified", "certification_status": "certified",
         "certification_official": "C.O. Naliya", "certification_date": "10/12/2008"},
    ]
    out = tmp_path / "t.docx"
    assert render_tsr(data, str(out))["success"]
    text = "\n".join(get_docx_text(str(out)))
    assert "That However" not in text
    assert "That Vide" not in text
    row_102 = text.split("Entry No. 102")[1].split("Entry No. 973")[0]
    assert "certified" not in row_102


# ------------------------------------------------ G9: index-only entries stay bare
# docs/TSR_LESSONS.md G9, the default since 17-11-2026 ("use lawyer's convention"):
# an entry AnyRoR lists in its index with no detail row renders as a bold
# "Entry No. 40 Dated" and nothing else. The old "However, this entry is not shown
# on the website ... upon physical verification ..." wording asserted a physical
# verification nobody did.

def _chain_paragraphs(path, entry_no):
    """(text, [bold flags]) of every paragraph in the chain-of-title cell for entry_no."""
    from docx import Document
    for table in Document(path).tables:
        for row in table.rows:
            cell = row.cells[-1]
            if cell.text.strip().startswith(f"Entry No. {entry_no} "):
                return [(p.text, [r.bold for r in p.runs]) for p in cell.paragraphs if p.text.strip()]
    raise AssertionError(f"Entry No. {entry_no} not found in any table")


def _index_only_row(entry_no, description):
    return {"entry_number": entry_no, "date": "", "type": "", "description": description,
            "entry_status": "", "certification_status": "", "certification_official": "",
            "certification_date": ""}


@pytest.mark.parametrize("marker_source", ["marker", "legacy_wording"])
def test_index_only_entry_renders_bare_and_bold(tmp_path, marker_source):
    from tsr_generator.document import docx_generator as dg
    description = (dg.INDEX_ONLY_MARKER if marker_source == "marker"
                   else dg.LEGACY_INDEX_ONLY_WORDING)  # extractions saved before G9
    data = _extraction()
    data["entry_numbers"] = ["40"] + [e for e in data["entry_numbers"] if e != "40"]
    data["mutation_entries"] = [_index_only_row("40", description)] + [
        e for e in data["mutation_entries"] if e["entry_number"] != "40"]
    out = tmp_path / "g9.docx"
    assert render_tsr(data, str(out))["success"]
    assert _chain_paragraphs(str(out), "40") == [("Entry No. 40 Dated", [True])]
    text = "\n".join(get_docx_text(str(out)))
    assert "not shown on the website" not in text
    assert dg.INDEX_ONLY_MARKER not in text


def test_entry_number_without_any_row_renders_bare_without_colon(tmp_path):
    data = _extraction()
    data["entry_numbers"] = ["41"] + list(data["entry_numbers"])
    out = tmp_path / "g9_placeholder.docx"
    assert render_tsr(data, str(out))["success"]
    assert _chain_paragraphs(str(out), "41") == [("Entry No. 41 Dated", [True])]


def test_rules_and_prompt_ask_for_the_marker_not_the_old_wording():
    from pathlib import Path
    from tsr_generator.document.docx_generator import INDEX_ONLY_MARKER
    from tsr_generator.extractors import unified_extractor
    rules = Path("references/extraction-rules.md").read_text(encoding="utf-8")
    prompt_src = Path(unified_extractor.__file__).read_text(encoding="utf-8")
    for name, body in (("extraction-rules.md", rules), ("unified_extractor.py", prompt_src)):
        assert INDEX_ONLY_MARKER in body, f"{name} does not name the index-only marker"
        assert "upon physical verification we found this entry" not in body, \
            f"{name} still asks for the pre-G9 wording"


# ---------------------------------------------------------------------------
# Section headings follow the lawyer's 18_p1.docx in EVERY profile: the four
# headings are ONE Word list numbered 1.-4., style "List Paragraph", bold black
# 12.5pt, justified, indent 720 / hanging 360. Before 18-11-2026 only Section 1
# was numbered, Sections 2-4 rendered as blue, unnumbered 'Heading 1', and the
# legacy profile typed "2.  " by hand. Made the default on the user's request.
# ---------------------------------------------------------------------------

_SECTION_TITLES = (
    "Description, nature, and area of land with survey/plot numbers",
    "Details/Description of document scrutinized",
    "Chain of Title",
    "Findings & opinion based our title investigation:-",
)


@pytest.mark.parametrize("profile", ["final_sample_v1", "legacy"])
def test_section_headings_are_one_numbered_list_like_18_p1(tmp_path, profile):
    import docx
    from docx.oxml.ns import qn

    out = tmp_path / "headings.docx"
    result = render_tsr_from_extraction(_extraction(), str(out),
                                        request_metadata={"tsr_profile": profile})
    assert result["success"] is True, result

    d = docx.Document(str(out))
    headings = [p for p in d.paragraphs if p.text.strip() in _SECTION_TITLES]
    assert [p.text.strip() for p in headings] == list(_SECTION_TITLES)
    assert not [p.text for p in d.paragraphs if p.style.name.startswith("Heading")]

    num_ids = set()
    for p in headings:
        assert p.style.name == "List Paragraph", p.text
        num_pr = p._p.pPr.find(qn("w:numPr"))
        assert num_pr is not None, f"{p.text!r} is not auto-numbered"
        assert num_pr.find(qn("w:ilvl")).get(qn("w:val")) == "0"
        num_ids.add(num_pr.find(qn("w:numId")).get(qn("w:val")))
        assert all(r.bold for r in p.runs if r.text.strip()), p.text
        assert p.paragraph_format.space_before == 0 and p.paragraph_format.space_after == 0
    assert len(num_ids) == 1, "the four headings must share one list, numbering 1.-4."
    (num_id,) = num_ids

    numbering = d.part.numbering_part.element
    num = next(n for n in numbering.findall(qn("w:num"))
               if n.get(qn("w:numId")) == num_id)
    abs_id = num.find(qn("w:abstractNumId")).get(qn("w:val"))
    lvl = next(a for a in numbering.findall(qn("w:abstractNum"))
               if a.get(qn("w:abstractNumId")) == abs_id).find(qn("w:lvl"))
    assert lvl.find(qn("w:numFmt")).get(qn("w:val")) == "decimal"
    assert lvl.find(qn("w:lvlText")).get(qn("w:val")) == "%1."
    assert lvl.find(qn("w:start")).get(qn("w:val")) == "1"
    ind = lvl.find(qn("w:pPr")).find(qn("w:ind"))
    assert (ind.get(qn("w:left")), ind.get(qn("w:hanging"))) == ("720", "360")


# ---------------------------------------------------------------------------
# G23: the old survey number is never skipped (user, 03-12-2026)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("profile", ["final_sample_v1", "legacy"])
def test_land_table_shows_the_old_survey_number(tmp_path, profile):
    import docx

    data = _extraction()
    data["land_details"]["old_survey_number"] = "64/p1"
    out = tmp_path / "old.docx"
    result = render_tsr_from_extraction(data, str(out), request_metadata={"tsr_profile": profile})
    assert result["success"] is True, result
    cell = docx.Document(str(out)).tables[0].rows[1].cells[3].text
    # 18_p1 layout: one line, as the lawyer typed it (Raval 1446). Legacy: two lines,
    # as the lawyer kept it in the Aditya Birla Khirsara files.
    expected = (["150/p1 (old Survey no. 64/p1)"] if profile == "final_sample_v1"
                else ["150/p1", "(old Survey no. 64/p1)"])
    assert cell.split("\n") == expected, cell


def test_land_table_without_an_old_survey_shows_the_survey_alone(tmp_path):
    import docx

    out = tmp_path / "plain.docx"
    result = render_tsr_from_extraction(_extraction(), str(out),
                                        request_metadata={"tsr_profile": "final_sample_v1"})
    assert result["success"] is True, result
    assert docx.Document(str(out)).tables[0].rows[1].cells[3].text == "150/p1"


def test_rules_carry_the_lawyers_relinquishment_and_distribution_wording():
    from tsr_generator.extractors import unified_extractor as ux

    ex = ux.DESCRIPTION_EXAMPLES
    assert "Reflects that [Relinquisher1] and [Relinquisher2] relinquished their respective share" in ex
    assert 'DO NOT list the distributor\'s other legal heirs in a "whose legal heirs are' in ex
    assert "Only PARTITION entries end with a closing sentence" in ux.FORMATTING_RULES


def test_relinquishment_opening_reflects_that_is_not_prefixed(tmp_path):
    data = _extraction()
    data["entry_numbers"].append("2207")
    data["mutation_entries"].append({
        "entry_number": "2207", "date": "18/03/2020", "type": "RELINQUISHMENT",
        "description": ("Reflects that Satiben Parbat relinquished their respective share in land "
                        "bearing Survey No. 150/p1(155) in favour of Bhikha Parbat."),
        "entry_status": "certified", "certification_status": "certified",
        "certification_official": "C.O. Raval", "certification_date": "26/06/2020",
    })
    out = tmp_path / "rel.docx"
    result = render_tsr_from_extraction(data, str(out), request_metadata={"tsr_profile": "final_sample_v1"})
    assert result["success"] is True, result
    text = "\n".join(get_docx_text(str(out)))
    assert "Dated 18/03/2020 Reflects that Satiben Parbat relinquished" in text
    assert "That Reflects" not in text
