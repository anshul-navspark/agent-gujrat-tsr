# Gujarat TSR lessons (knowledge home)

Every lawyer correction and process lesson for Gujarat TSRs is recorded here and committed (standing rule, 21-09-2026:
TSR knowledge lives in the state's repo, never in a side folder). Other states keep theirs in `agent-raj-tsr`
(`tsr_spec/LESSONS.md`) and `agent-mp` (`docs/TSR_LESSONS.md`); nothing is shared across repos. None of these rules has
formal lawyer sign-off beyond the source quoted.

## Firm policy (Vijay)
- **G1. No SRO / EC search for Gujarat TSRs.** Encumbrances and legal cases are entered on the land record itself. Still
  run **one court-case search** per TSR "just to be sure". Free online copies are enough; do not pay for certified copies.
  Source: Rishabh relaying Vijay, 28-08-2026: *"SRO is not needed as they add encumbrance, for legal cases they are also
  mentioned, but he said to once look for cases just to be sure"*; *"we don't need certified copies, online copies
  suffice"*. (`skills/gujarat-encumbrance/SKILL.md` explains the free search is not an EC; this is the policy on top.)
- **G2. The Gujarat format is the firm's reference style.** Mittali (reviewing Maharashtra drafts, 03-09-2026): *"we prefer
  gujrat like formats, table no 2 is very long we don't mention all the documents"*. Keep the Documents table terse; it
  is not an exhaustive list of every paper read.

## Process rules (learned in Rajasthan/MP, apply unchanged here)
- **G3. No review notes inside the .docx.** Doubts go in a separate `AI Drafts - Issues for lawyer review (DD.MM.YYYY) -
  <LOT>.docx`. Lawyers deleting inline notes by hand introduced defects (truncated names, "reflects reflects", digits
  merged).
- **G4. One TSR at a time, end to end** (draft → gates → audit → blind re-read → requisition); no fan-out across TSRs, not
  even for reading. Keep a `STATUS.md` handoff; /clear about every 4 TSRs.
- **G5. Adding documents to an existing TSR = edit the lawyer's file in place and deploy it under its original name**;
  list the destination folder afterwards. An issues sheet alone is not delivery.
- **G6. A file the lawyer has edited is the spec.** Read it, never rewrite it; overwrite only when its md5 equals our last
  deploy. New versions go beside it as `(revised DD.MM.YYYY)`. A move is not an edit — diff before treating as reviewed.
- **G7. OCR per page, one agent per page, at most 8 image reads**; whole-PDF agents loop for over an hour. Scanned
  handwritten fields: Opus at high effort only (never Sonnet).
- **G8. Staff OneDrive folders get .docx only** — no .md/.txt, not even notes. OCR JSON and crops stay local.

## Drafting conventions read off the lawyer's file (18_p1.docx, Khirsara Kothara, 03-11-2026)
Rishabh, 04-11-2026: *"fix issues yourself, use 18_p1 as reference"* - so the delivered 18/p1 TSR is the spec for this lot
(G6). Where it differs from `references/extraction-rules.md` it is noted; the rules file was NOT changed, except for G9
(made the default on 17-11-2026).
- **G9. Entries absent from AnyRoR stay bare:** `Entry No. 40 Dated` (bold, nothing after). **The default everywhere
  since 17-11-2026** (user: *"G9 should be default"*, after Vayor 5): the extractor emits the marker `INDEX-ONLY: no
  detail row on AnyRoR`, and the renderer prints the bare header, also for the old "However, this entry is not shown on
  the website..." wording in saved extractions, and with no `Dated :` colon. The old wording asserted a "physical
  verification" nobody did. Guarded by the G9 tests at the end of `tests/test_render_seam.py`.
- **G10. Sale wording:** "That the said X sold his respective share in land bearing Survey No. 18/p1 area measuring 2-22-58
  Hectare to Y through a registered document no. 568, dated 26/03/2025 for a consideration." - no khata in brackets, no
  /year on the deed no., "for a consideration." when the entry states no amount, and **no Section 89 condition** sentence.
- **G11. Release wording:** "That upon receiving an application from the said X for removing the charge created on Survey
  Number 18/p1(197), 43(197) of <lender>, <place> branch." then "The said exemption of burden has been recorded." on its own
  line. Loans: "took a loan of Rs. X/- on the land bearing Survey No. ...(khata) from <lender>."
- **G12. Promulgation-error orders in one line:** "Vide order issued by Deputy Collector, Nakhatrana, vide Order No. Land/7-12
  Promulgation/Error/Worksheet/6/08 dated 05/06/2008 for land bearing [Survey] no. 18/p1 <the correction>." (18_p1 says
  "Khasra no." - a slip; Gujarat drafts keep "Survey No.").
- **G13. Charges:** 18_p1 reports "no charge subsisting" with village Bandhpala entry 352 left bare, and treats a Bank of
  Baroda release as clearing a Dena Bank loan. Old Bandhpala / Tagavi / Inamdar lines in the other-rights column are not
  reported; a recent unreleased charge entry (e.g. stamp duty recovery 2247, 2026) is. This is our reading, not a quote.

## Drafting path (learned 17-11-2026, Vayor 5)
- **G14. Draft through `gujtsr render` with an explicit client, never through `generate_tsr_from_pdf`.** The app path
  with no client renders the **legacy** layout (`tsr_document.py:105` defaults `tsr_profile` to `"legacy"`, despite the
  comment at `tsr_generator_optimized.py:123`) and addresses the hardcoded **ABREL** fallback. Vayor 5 came out with
  typed section numbers, a 3-letter village ref (`.../VAY/5`), "Agricultural Use" and "District- Kutch" instead of 18_p1's
  "Kachchh (Gujrat)". Read this file BEFORE drafting (CLAUDE.md); Vayor 5 was drafted first and checked after.
- **G15. Leave 18_p1's boilerplate alone; it is not an error.** "PFC" in findings 5 and 15 and the Table 2 rows (EC
  "Digital Certified copy", 8A, old scanned 7/12) are in the lawyer's own Tata Power file. Do not "fix" them per client.
- **G16. AnyRoR's "તા.… ની સ્થિતિએ" ("as on") stamp is the record's last-update time, not the save date.** Each stamp in
  the Savarkundla lot (18-11-2026) fell 1-2 days after that record's latest certification (Moldi 185/p10: certified
  30/03/2026, stamped 01/04/2026), and 185/p10's iRCMS section listed a revision filed on 23/06/2026 under that April
  stamp. Don't call a saved page stale from its stamp alone. The iRCMS section is live when the page is saved, so read it
  for cases filed after the stamp.
- **G17. Section headings are one auto-numbered list, as in 18_p1.** All four headings ("Description, nature ...",
  "Details/Description ...", "Chain of Title", "Findings & opinion ...") are items 1.-4. of a single Word list: style
  "List Paragraph", decimal "%1.", indent 720 / hanging 360, justified, line 276, bold, black, 12.5pt, no space before
  or after. User, 18-11-2026: *"look at 18p1, it has correct section heading and section numbering please fix it"*.
  Until then only Section 1 was numbered and Sections 2-4 rendered as blue, unnumbered 'Heading 1' (noted on 03-11 and
  left open). Fixed in the renderer and made the default for every profile, legacy included (user: *"please make it
  default"*): `docx_generator.add_section_heading` IS the 18_p1 heading (commit 6dc3da1), guarded by
  `test_section_headings_are_one_numbered_list_like_18_p1` for both profiles.

## Delivery checks (learned 01-12-2026, Parampujya Solar / Bemetara C.G.)
- **G18. Open every .docx in real Word on a Windows PC and look at it before calling it done.** User, 01-12-2026: *"please
  don't fuck up formatting, copy in windows pc, open it take screenshot and confirm"*. A python-docx dump passed while
  Word showed 5 defects: column widths breaking words mid-way ("Bhumisw-ami"), a table header stranded at a page foot,
  table rows split across pages, a numbered list wrapping to the margin (a cloned `w:ind` overrides the list indent),
  and a serial column reading "5." for row 6 (Word keeps one counter per abstractNum, so each independent list needs
  its own abstractNum). Also: keep-with-next on 18_p1's *floating* findings table (`tblpPr`) hung Word's layout;
  make that table inline (`tblInd -275`, same look) before adding pagination controls. Route that works without
  touching the staff member's own Word: `output/parampujya_cg/win/` (interactive scheduled task, own Word instance,
  PrintWindow capture, watchdog).
  **Not for Gujarat TSRs (user, 03-12-2026: *"ignore word checking for gujrat"*).** G18 came from a hand-built
  Chhattisgarh document; TSRs rendered by `gujtsr render` skip the Word check and go out after the source cross-check
  and the REF-field check.

## Client (learned 30-11 and 03-12-2026, Fatana and Khirsara / Kalyanpur)
- **G19. The client is a fact to look up or ask, never a default or a guess from mail.** Twice the drafts went out for
  Tata Power and had to be re-rendered for Aditya Birla: Fatana/Miyani (30-11, clients.json default) and Khirsara 587,
  583, 582 in Kalyanpur, Devbhumi Dwarka (03-12). The second time, mail pointed to Tata (a Kalyanpur TSR request for
  other villages went to Tata), and the user said: *"tata is incorrect , remove it, its aditya birla"*. Mail about a
  taluka does not settle the client of a survey. Order: (1) the client the user names; (2) the OneDrive folder that
  already holds the village; (3) if neither, ask before drafting. Aditya Birla Gujarat TSRs use the legacy layout
  addressed to "Aditya Birla Renewable Energy Ltd." (`gujtsr render --client abrel_spv_2`; ref
  `ABREL/GUJ/<DIST>/<TAL>/<VIL>/<survey>`), as in Fatana 41 and Hothiji Khadaba 478. The Porbandar lots and
  Khirsara (Kalyanpur, Devbhumi Dwarka) are Aditya Birla, but a taluka is not a client: a request mail that names the
  exact surveys and is addressed to the client's people does settle it when the user says to go by the mail: Raval 1446 and Suryavadar 694 (Kalyanpur, 03-12) were requested by Jashi
  Developers of Tata Power's Rahul Patil, Manoj Joshi and Hareram Mehta, so they are Tata Power (user: *"read mails and
  store the TSRs in appropriate location or new folder"*).

## Source and charge checks (learned 03-12-2026, Raval 1446 / Suryavadar 694, Kalyanpur)
- **G20. Check the print itself before drafting.** (a) The page header, not the file name, gives the survey: `695.pdf`
  was survey 694, as `12559.html` was 1259 on 30-11. (b) AnyRoR's entry table scrolls sideways, and a portrait Chrome
  print can clip it: Raval 1446 lost the end of every description line and the whole related-survey and
  certifying-officer columns, and the PDF holds no hidden text. Check that each detailed entry shows its survey(khata)
  margin and an officer with a date; if not, draft from what is visible, list the gaps in the issues sheet, and ask for
  a landscape or zoomed-out reprint. (c) Re-read `references/extraction-rules.md` before writing an in-session
  extraction, even when copying an earlier lot's script: the first Raval/Suryavadar pass broke four rules it states
  (release-certificate dates, death-certificate numbers, an inheritance closing sentence, "crop loan").
- **G21. Co-operative society charges need an explicit lender, and the Note row must match the Boja column.**
  `findings._extract_lender_name` only recognises names containing "Bank", so a Seva Sahakari Mandali release never
  clears its loan (Raval 4969 showed as live although 5999 released it; Suryavadar 1475 likewise). Set the structured
  `lender` on every LOAN and RELEASE entry in the extraction JSON: findings 5 and 18 then come out right, but the
  chain-of-title Note row (built in `docx_generator` from entry objects that drop `lender`) still lists the released
  loan and needs a post-edit. Compare the Note row and findings 5/18 with the Boja column before every delivery.
- **G22. No 'AI Drafts' subfolder on OneDrive; the file name says it is a draft.** User, 03-12-2026: *"do not make new
  AI draft folder from now on, the file name have ai draft is sufficient"*. Save straight into the village/lot folder
  as `AI Draft - TSR_<Village>_<survey> (DD.MM.YYYY).docx`, with the issues sheet (G3) beside it; never into a "Final
  Sent" folder, never overwriting. The 30-11 (Fatana, Miyani) and 03-12 (Khirsara, Raval & Suryavadar) deliveries
  predate this and sit in `AI Drafts <date>` subfolders.

## Lawyer's corrections to the Kalyanpur drafts (03-12-2026)
Source: the lawyer's own copies, `2023 GUJRAT aditya Birla/WIND POWER/TSR - Porbandar/KP/WTG 99 (Khirsara 582|583|587) -
com.docx` and `2026 TATA Gujrat/Raval & Suryavadar (Kalyanpur)/TSR_Raval_1446 - com.docx`, `TSR_Suryavadar_694.docx`.
User, 03-12-2026: *"in gujrat take note , do not skip old survey no. ,fix relinquishement and distribution entries"*.
- **G23. Never skip the old survey number.** The land table shows it in every layout: on the same line in the 18_p1
  (Tata) layout, "1446 (old Survey no. 713)", exactly as the lawyer typed it into Raval 1446 and Suryavadar 694 (that
  layout printed the survey alone, because 18/p1 has no old number); on a second line in the Aditya Birla legacy
  layout, as the lawyer kept it in the Khirsara files. Fixed in `tsr_document._add_property_section_sample` (tests
  `test_land_table_shows_the_old_survey_number`). Set `old_survey_number` from the page header or the promulgation
  entry; before the promulgation every entry says "old Survey No." (rule 17). When the lawyer fills an index-only entry
  from the old 7/12 they write its old survey numbers too ("old Survey No. 713, 715 & 767p").
- **G24. Relinquishment and life-time distribution entries are one plain sentence, no supporting-documents tail.**
  Relinquishment (Khirsara 583 Entry 3617, lawyer's text): *"Reflects that Lakhiben Bhima Odedara and Rupiben Bhima
  Odedara relinquished their respective share in land bearing Survey No. 583(264), 584(264), 911(264) in favour of
  Keshubhai Bhima Odedara."* No "out of the joint holders ... namely ..." list, no release-deed number/date/SRO (those
  go in the issues sheet), no "The relinquishment was recorded on the basis of ...". Life-time distribution (582 Entry
  3673): the lawyer deleted the "whose legal heirs are X (wife), Y (son) ..." clause and the closing "The life time
  distribution was recorded on the basis of the application, affidavits, genealogy (Pedhinamu) ..." sentence. Heirs
  added as co-holders (હયાતીમા હક દાખલ) take the same form: "made an application of life time distribution in his land
  bearing Survey No. X to add his legal heirs which are as follows:-" + the list, as in 18_p1 Entry 1475. Only
  PARTITION keeps its closing sentence. Rules updated in `unified_extractor.py` and `references/extraction-rules.md`;
  the renderer no longer prefixes "That" to "Reflects that".
- **Owners one per line.** The lawyer split "Bhikha Parbat Varotariya and Devshi Parbat Varotariya" into two lines:
  give `owner` comma-separated, never joined with "and".
- The lawyer's files were fixed only where they had not yet done it (582: 3612 and a stray comma in 3673; 583: 3659;
  587: 3614, 3674; Suryavadar: 2207), saved beside theirs as `... (revised 03.12.2026).docx` per G6.


## User's correction to the Kindar Kheda drafts (07-12-2026)
- **G25. First the entry, then the table.** User, 07-12-2026, on the Kindar Kheda (Porbandar) drafts: *"first comes
  entry then table, keep this mind for next time"*. In a chain-of-title cell the order is: "Entry No. X Dated ..." with
  the entry text ("... as follows:-"), then the allocation table (Sr.no. | Name | Survey Number | Area), then the
  closing sentence if any, then the certification. The renderer had been putting the nested table above the entry
  text (619 Entry 3329, 624 Entry 2843; the survey-correction table had the same bug). Fixed in
  `docx_generator._add_nested_table_to_cell` (tests `test_entry_text_comes_before_the_*_table`). When checking a
  draft, look at the cell order: `dump.py` does not print nested tables, so read `cell._tc` children.
