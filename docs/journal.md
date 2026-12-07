# Project Journal

> **Purpose:** Avoid repeating mistakes, document the developer's coding approach so future Claude sessions know what's coming next, and surface alternative paths when patterns recur.
>
> **Protocol:**
> 1. **At session start** — Claude reads this file, then formalizes any "Active Draft" content into a new dated entry under "Sessions" using `git log` since the last entry. Clear the draft afterward.
> 2. **During session** — Claude appends bullets to "Active Draft" as milestones are hit (commits landed, approaches abandoned, decisions made, surprising results).
> 3. **Monthly compactification** — A scheduled remote agent opens a PR proposing which entries to keep verbatim, which to compress, and which lessons to promote to the "Lessons Compendium." User must review and merge — agent never auto-applies.
>
> **Why session-start, not session-end:** sessions can close abruptly. Git log + the on-disk Active Draft survive crashes; an end-of-session save does not.

---

## Active Draft

<!-- Claude: append milestone bullets here during the session. The next session
     formalizes them into a dated entry below and clears this section. -->

**2026-12-07 (afternoon) — "make TSR save in aditya birla gujrat one drive" for `~/Downloads/{619,620,621,624}.pdf`:**
- Session start: moved the 12-07 morning Active Draft into a dated entry (backup in the session scratchpad).
- Inputs: Chrome prints of AnyRoR (07-12-2026 14:40), all **Porbandar / Porbandar / Kindar Kheda (કીંદર ખેડા)**; headers match the names: 619 (old 67/1/p2), 620 (old 67/2), 621 (old 67/1/p1), 624 (old 68/p1). Prints complete (margins + officer + date on every detail row). `anyror_hierarchy.json` spells it "Keendr Kheda"; used "Kindar Kheda" (files: `KindarKheda`).
- Client named by the user (Aditya Birla) -> `--client abrel_spv_2`, legacy layout, ref `ABREL/GUJ/POR/POR/KIN/<n>`, no Kind Attn (as Fatana 41). **No Kindar Kheda anywhere** in OneDrive (hemant `dir /s` over the whole drive, connector search) or Outlook, and it is not in `TSR - Porbandar/Location & S.No. details.xlsx` (D K Ent list). Made a new folder `2023 GUJRAT aditya Birla/WIND POWER/TSR - Porbandar/Kindar Kheda/` beside Tukda Miyani (developer folder Wind - D K / Om Sai / KP unknown).
- G14 path, one at a time: `output/porbandar_kindarkheda/build_extractions.py` -> `gujtsr render --client abrel_spv_2` -> no post-edit needed (Note + findings 3/5/10/18 from `detect_active_encumbrances` match every Boja column: 619 and 624 none; 620/621 BoB (ex-Dena) Fatana 3748). Cross-check clean (only miss: 619's dash date `૨૦-૩-૨૦૦૬`); REF fields 2/2 on 620 and 621.
- Notes: 619 has two certified releases (3836, 3840) of the same BOI charge; 621's Entry 3316 is filed under વેચાણ but is a **gift deed** (type `GIFT` renders fine) with two deed dates (27/03 body vs 27/02 cert remark); 624 has one co-holder under three names (Hardas -> Harbham by 2272 -> Arbham by 2760). The lifetime-distribution and partition rows render as a nested allocation table, which `dump.py` does not print (looked like a dropped list; it isn't).
- **Delivered:** 4 TSRs via `sftp hemant` (back on the network) into the new folder; MD5 4/4, connector lists 4/4 at exact sizes. Issues sheet NOT uploaded (user's 12-07 morning "ignore issues for lawyer review"); it is in `~/Downloads/kindarkheda_TSRs/` with the 4 TSRs. G1 court search not run.
- Bodki 139p1p1 (morning's blocked upload): `Bodki 4dec 2023/TSR in word/139p1p1.docx` (36,363 bytes, 07-12 15:47) was put there by someone else; not touched, nothing uploaded.
- **User correction, G25: "first comes entry then table, keep this mind for next time".** `_add_nested_table_to_cell` inserted the nested table before the cell's last `w:p`, which at that point *is* the entry paragraph, so the table printed above the entry text (619 Entry 3329, 624 Entry 2843; the survey-correction table had the same bug). Now appended after the entry text, with `_close_cell_with_paragraph` as the Word backstop; two order tests in `tests/test_allocation_table.py`; suite 489 passed. Re-rendered 619/624 in the scratchpad only (order correct). The delivered OneDrive copies were not re-uploaded ("for next time").
- **User: "commit and push the code".** Commits 4bd2fb6 (G25 fix + tests + lesson) and this journal, pushed straight to origin/main like the other TSR fixes (010d6e5, 2253a60). The agy/Gemini captcha + extraction work (`captcha_solver.py`, `unified_extractor.py`, `http_fetch.py`, `gujtsr dummy`, their tests, `scripts/*` and `downloaded_pdfs/`) is not ours and stays unstaged, as on 12-03.


---

## Sessions (newest first)

### 2026-12-07 (morning) — Bodki 139/p1/p1 + Datha 527/p3 (Talaja, Bhavnagar); OneDrive blocked (hemant offline)

- Session start: moved the 12-03 Active Draft into a dated entry (backup in the session scratchpad).
- Inputs: Chrome prints of AnyRoR (07-12-2026 11:21/11:23). Headers match the names: **Bodki 139/p1/p1** (as on 12/07/2023) and **Datha 527/p3** (as on 02/01/2025).
- **Client from OneDrive (G19 step 2), not asked:** both villages sit under `2023 GUJRAT aditya Birla/TSR of Bhavnagar -Solar/` (`TSR of Datha/`, `Bodki 4dec 2023/`; Bodki also has a WIND POWER folder holding only S.No. 228). So `--client abrel_spv_2`. The sent files there have "Kind Attn.: Mr. Rahul Patil" and refs `ABREL/GUJ/BHA/DAT/527p3` / `ABREL/GUJ/BN/BK/148p4`; `body_edit.py` adds the Attn line and sets those ref forms (the legacy renderer has neither).
- **Datha 527p3 already had the lawyer's TSR** (`Final not sent TSR dated 09.07.2025/SR. No. 527p3 - Complete Final (EC Done).docx`, dated 09-05-2025), covering the same 12 entries; the record hasn't changed since. Used it for index-only 103/494/733/966 (old 7/12 bodies) and for the cert YEARS: the print clips the officer column to `તા.૦૧/૦૧/૨૦૨` (G20b). Mirrored the lawyer's Note (Kanubha vs Kanaksinh identity, "title not clear", late fee Rs. 1,000) and made findings 5/18 agree with it (the lawyer's file said "clear and marketable" there). Moved the stamp-duty note from 3603 (inheritance) to 3612 (relinquishment by affidavit). All of it is flagged in the issues sheet; the lawyer's file was not touched.
- Bodki 139/p1/p1 = the 0-91-05 Hectare sold out of 139/p1 by sale 1199 (2023, deed 1747) to Mansurbhai Samatbhai; the remaining 42290 sq m is "139/1" in AB's `UTCL Land Bodki EC list.xlsx`. Flags: 909 certified 02/01/2016 before its entry date (08/11/2016); 1078 Deputy Collector appeal order (2021) is worded ambiguously; buyer's holding is given as 149p4 in the body and 148p4 in the remarks; 24/326 are bare (G9).
- The legacy land table's "(09105 Sq. mts)" zero-padding is deliberate (lawyer's format, `tsr_document.py:266`), not a bug. `output/fatana/postedit.py` regex widened to find undated chain rows (Datha 966 has no date).
- Checks: Bodki cross-check clean; Datha's only misses are the 7 clipped years plus 494/966 (lawyer-sourced). REF fields resolve (1/1). Delivered to `~/Downloads/talaja_TSRs/` (2 TSRs + issues sheet). Not on OneDrive yet; G1 court search not run. Work in `output/bhavnagar_talaja/`.
- **User: "ignore 527p3, ignore issues for lawyer review, but bodki 139p1p1 in appropriate location in onedrive".** Target: `2023 GUJRAT aditya Birla/TSR of Bhavnagar -Solar/Bodki 4dec 2023/TSR in word/` (beside the other Bodki Word TSRs; not the "Final Sent TSR in Pdf" subfolder). **Blocked:** hemant (192.168.29.50) is off the network (ping 0/3, SSH timeout, twice); the M365 connector is still read-only (granted scopes: Files.Read.All, Sites.Read.All, no ReadWrite); an attempt to probe `sheetal` was denied by the auto-mode classifier (and sheetal's OneDrive lacks the AB tree anyway). Nothing written to OneDrive.
- No commits that session.

### 2026-12-03 — Khirsara 587/583/582 + Raval 1446 / Suryavadar 694 (Kalyanpur, Devbhumi Dwarka); Gujarat backlog from mail; lawyer's corrections

- Session start: moved the 12-01 Active Draft into a dated entry (backup in the session scratchpad).
- Inputs are Chrome prints of AnyRoR (02-12-2026 17:55 IST); headers match the names (`પ૮૭`/`પ૮૩`/`પ૮૨`, pa-for-5). This Khirsara is in **Kalyanpur, Devbhumi Dwarka**, not Khirsara Kothara (Kutch).
- **Client = Tata Power** (no client named, no OneDrive folder for Kalyanpur yet): Tata's Kalyanpur wind-lease drafts (Oct 2026) and the 02-12 Jashi Developers TSR request for Raval/Suryavadar (Kalyanpur), addressed to Vijay + Tata's land team. So `--client tata_power` (18_p1 layout).
- Drafted all three, one at a time (G4), G14 path: `output/khirsara_kalyanpur/build_extractions.py` (in-session extraction) -> `gujtsr render --client tata_power` -> `output/fatana/postedit.py` with `Khirsara_<n>_postedit.json`. New helpers beside them: `dump.py` (docx text dump) and `crosscheck.py` (every date/amount/area/survey(khata) in the JSON vs the PDF text; only misses were 583's `૪-૪-૨૦૧૧` dash date and 582's truncated `20/08/202`). All REF fields resolve.
- Family: Odedara heirs of Bhima Dosa; Keshubhai's 2020 lifetime distributions split 587/582 to Nonghan(bhai) and 583 to Murubhai (d. 2022). **Saurashtra Gramin Bank is now Gujarat Gramin Bank**: 583 Entry 4473 says "ગુજરાત ગ્રામીણ બેંક ( જુની S.G.B. )".
- Charges from `detect_active_encumbrances` match every Boja column: 587 3682; 583 3681+4024+4473; 582 4197. Rejected duplicates 4025 (583) and 3222 (582) typed "" (Miyani 5461 workaround) + reason on the cert line.
- Minors: 587 has 3 (ages not recorded); 583 has Nishaben (16 in 01/2023, so major by 01/2025 on that age, record still says minor) and Yuvraj (11). Finding 15 / 5 / 18 + Note post-edited as in Fatana 1259. 582 none.
- Record slips flagged, not silently fixed: 587 Entry 3674 body says survey 548 (margin 587); 582 Entry 3612 says 903 (margin 909).
- G18 Word check on hemant was started and then **stopped on the user's word: "ignore word checking for gujrat"** (G18 now scoped to non-Gujarat docs; memory updated). Before that: run 1 hung at the first `Documents.Open` (watchdog killed our Word); run 2 got `RPC_E_CALL_REJECTED` (Word busy -> needs a COM retry); run 3 failed because the retry helper was named `R`, PowerShell's alias for Invoke-History. Hemant cleaned: folder, tasks and our Word instance gone (verified).
- Delivered to `~/Downloads/khirsara_kalyanpur_TSRs/` (3 TSRs + issues sheet). G1 court-case search not run.
- **OneDrive (user: "save in appropriate location ... on onedrive"):** new folder `2026 TATA Gujrat/Khirsara (Kalyanpur)/AI Drafts 03.12.2026/` beside `Khirsara Kothara`, via `sftp hemant`. MD5s on hemant match local 4/4; the connector lists all 4 in the cloud at the exact byte sizes. The OneDrive "Kalyanpur" hits under `2026 Yes Bank Due Diligence` are a different Kalyanpur (khasra/mutation numbering, not Gujarat survey numbers).
- User asked "is the docx format correct?": not visually verified (no Word on the Mac; the hemant check never reached the TSRs). Structure matches 18_p1 and the delivered Fatana files (same page, Section 1 widths identical, findings table inline, one abstractNum per list). Only deviation: findings table columns 720/5040/3269 vs 18_p1 715/4495/4415 (Observation narrower), renderer-wide since the first Gujarat lot.
- **Client correction (user: "tata is incorrect , remove it, its aditya birla, feel free to read mails and confirm"):** deleted `2026 TATA Gujrat/Khirsara (Kalyanpur)/` from OneDrive after checking it held only my 4 files at their upload MD5s. Mail does NOT confirm Aditya Birla: no Aditya Birla mail mentions Kalyanpur/Khirsara/Dwarka, and the only Kalyanpur TSR mail (Jashi Developers, 02/12, Raval/Suryavadar) went to Tata. Followed the user. The sent Aditya Birla TSRs (Fatana 41, Hothiji Khadaba 478) are legacy layout, "Aditya Birla Renewable Energy Ltd.", so re-rendered with `--client abrel_spv_2` into `output/khirsara_kalyanpur/abrel/` (`TSR_DevbhumiDwarka_Kalyanpur_Khirsara_<n>.docx`, ref ABREL/GUJ/DEV/KAL/KHI/<n>). Legacy findings keep numbers 5/15/18 and the Note row, so the same post-edit specs applied; chain rows identical to the Tata drafts (0 diff lines); REF fields 6/12/2 all resolve; no "Tata" left. Issues sheet: client bullet rewritten, Kind Attn. point added (Hothiji Khadaba had "Kind Attn.: Mr. Rahul Patil"; Fatana 41 had none).
- No Dwarka/Kalyanpur folder in `2023 GUJRAT aditya Birla`; made `Devbhumi Dwarka/Khirsara/AI Drafts 03.12.2026/` beside `Jamnagar` (Dwarka was split from Jamnagar in 2013). sftp via hemant; MD5 4/4. Downloads: Tata set moved to `superseded (Tata Power)/`.
- Lesson G19 (client is looked up or asked, never guessed) committed 2456639. Then user: "there is more work in gujrat, can you read emails and gather the work (don't scrape gujrat anyror)": two read-only mail sweeps (Tata side; Aditya Birla + others), Sep-Dec 2026. No AnyRoR access.
- **Gujarat work found in mail/OneDrive (03-12):** (1) NEW: Raval 1446 + Suryavadar 694 (Kalyanpur), Jashi Developers 02-12 to Vijay + Tata (Rahul Patil; cc Manoj, Hareram); no reply except "add Priyanka". (2) Khirsara Kothara (Tata 351 MW): 40 TSRs saved in OneDrive 04-11 15:55-16:55 + Requisition List 05-11; Tata chased 02-11 (prelim in 1-2 days, final by ~07-11); no send to Tata in Vijay's mailbox (Hemant's mailbox not readable: the classifier denied a shared-mailbox search, correctly). (3) Tata PO 350 MW TPREL-Sridhar (06-11) not accepted by mail; new sale deed in Tata's Google Drive "Sale deed - 20-11-2026" (24-11), unread. (4) Easement deed draft: no revised version sent. (5) Sirius Renewable EL signed 17-11, no documents yet, location unknown. (6) AB: no request mail in Outlook (AB writes to vijaylawyer@gmail.com, not connected; the Gmail connector is the user's personal account). OneDrive lists only: Visavada Solar.xlsx (24 surveys 1821-1966, no TSR files), Requisition list of Porbandar (Bardiya 303, Fatana 41/42/46), New Odha (35 PDFs), Jamnagar "complete TSR but not sent" list (likely stale: 477, 489 are in Hothiji's Final Sent folder).
- **Complete Gujarat inventory (user: "give me complete gujrat work"; Vijay's Gmail is not connected, and Hemant's mail was not read):** 20 AB master lists (`2023 GUJRAT aditya Birla/All TSR Master List` + Visavada Solar.xlsx) were checked against the full OneDrive index (108k rows). Gotcha: a folder named 'Final **not** sent TSR' matches /sent/, so Datha's 25 looked sent; the 'not sent/incomplete' folders were listed separately. Master-list status columns are stale both ways: Thavar shows 'TSR under process' for Edal/Malotra/Jadi TSRs that sit in 'Final sent' folders, and JKAB-07 'Miyani' 1264/1265/1307 were sent under Visavada (10-2026). Real AB backlog: Visavada Solar (23 of 24 with no TSR; only 1851 sent), Vadala JKAB-91 1720-1723, Datha 25 (prepared 07-2025, EC pending), Hothiji Khadaba 16, Trambau 7 / Nagiya 3 (EC pending), Butta 276, Tukda Miyani 4 locations (complete, not in a sent folder), Wind-Jashi 4, Veloda 6, Thavar Shiya 3 + Jadi 3 + Edal 314; plus New Odha (36 old 7/12 PDFs, 10-2026, no TSRs). Tata: Khirsara Kothara 40 drafted, not sent; Raval 1446 / Suryavadar 694 new.
- **Raval 1446 + Suryavadar 694 (Kalyanpur), user: "make TSR" with `~/Downloads/{1446,695}.pdf` (13:00/13:04 prints):** `695.pdf` is survey **694** (header ૬૯૪). Client = **Tata Power** from the request mail (Jashi Developers -> Rahul Patil/Manoj Joshi/Hareram Mehta), on the user's "read mails and store ... appropriate location or new folder"; not confirmed by the user. Work in `output/kalyanpur_raval_suryavadar/` (build_extractions.py, issues_sheet.py, *_postedit.json).
- **The Raval 1446 print is clipped**: AnyRoR's entry table scrolls sideways and the portrait print kept the left part only (descriptions cut per line, related-survey and officer columns gone, no hidden text in the PDF). Drafted from the visible text + standard wording; 6 entries print 'The Entry is certified.'; 4812's lender cut before 'ઓફ ઈન્ડીયા' (drafted Bank of India). Reprint requested in the issues sheet. Suryavadar's print is complete.
- First pass broke 4 rules in `references/extraction-rules.md` (release-certificate dates, death-cert numbers, inheritance closing sentence, 'crop loan'); fixed before render. **Renderer bug: `_extract_lender_name` only knows 'Bank'**, so Seva Sahakari Mandali releases never clear loans (Raval 4969, Suryavadar 1475 showed live). Workaround: structured `lender` on LOAN/RELEASE entries fixes findings 5/18; the Note row (docx_generator, dataclass path drops `lender`) still needed a post-edit. Lessons G20/G21 + G19 mail case committed c3aad7f. Memory: client is per survey not per taluka; M365 path needs `%26` for '&'.
- Delivered: OneDrive `2026 TATA Gujrat/Raval & Suryavadar (Kalyanpur)/AI Drafts 03.12.2026/` (2 TSRs + issues sheet) via `sftp hemant`; MD5 3/3, cloud sizes 3/3. Copies in `~/Downloads/raval_suryavadar_TSRs/`. Cross-check clean (1475's cert date '૨૮-૪-૦૮' = 28/04/2008); REF fields resolve. G1 court search not run.
- **User: "do not make new AI draft folder from now on, the file name have ai draft is sufficient".** From now on files go straight into the village/lot folder as `AI Draft - TSR_<Village>_<survey> (DD.MM.YYYY).docx` + the issues sheet. G22 committed b75bc17; delivery memory updated. Existing `AI Drafts <date>` subfolders (Fatana, Miyani 30-11; Khirsara, Raval & Suryavadar 03-12) left as they are.
- **User: "in gujrat take note , do not skip old survey no. ,fix relinquishement and distribution entries".** Source of the corrections: the lawyer's own copies, `KP/WTG 99 (Khirsara 582|583|587) - com.docx` (Aditya Birla tree, 14:49-15:06) and `2026 TATA Gujrat/Raval & Suryavadar (Kalyanpur)/TSR_Raval_1446 - com.docx`, `TSR_Suryavadar_694.docx` (16:06-16:09; the `AI Drafts 03.12.2026` subfolder and our issues sheet are gone from there, moved by someone). Lawyer: relinquishment 583/3617 -> one 'Reflects that ...' sentence; distribution 582/3673 lost the 'whose legal heirs are' clause and the closing sentence; old survey no. added to the Tata land table; index-only entries filled from old 7/12 with old survey nos; owners one per line. Commit 010d6e5: 18_p1 land table prints '(old Survey no. X)', rules G23/G24 in prompt + references, no 'That' before 'Reflects that', 6 tests (487 green). Lawyer files NOT overwritten (G6): copies fixed only where they had not done it (582: 3612 + stray comma in 3673; 583: 3659; 587: 3614, 3674; Suryavadar 2207) and uploaded beside them as `... (revised 03.12.2026).docx`, MD5 4/4. Unstaged agy/gemini_cli work in unified_extractor.py (not ours) left out of the commit via a cached patch.
- Commits after the draft: 010d6e5 + 2253a60 (old survey no. in the 18_p1 land table on the same line; G23/G24 wording), a890ad9 (journal).

### 2026-12-01 — Parampujya Solar (Bemetara, C.G.) TSRs from two scanned 2017 reports; Word check on a Windows PC

- Session start: moved the 11-30 Active Draft into a dated entry (backup in the session scratchpad).
- "Last two PDFs" = `~/Downloads/Title Search report-594.pdf` and `Title Search Report -936-4,936-5,1074-1 & 1074-5.pdf` (16:13-16:14): scanned 2017 Chhattisgarh search reports by N.K. Shrivastava (Raipur) for Parampujya Solar, no text layer. OCR = reading the 11 page images (typed, clean). Not AnyRoR, so the gujtsr pipeline does not apply.
- Built in the firm format by **cloning every element from `sample_18_p1.docx`** (letterhead header, 4-item heading list, table props, closing "Vijay Choudhary / Advocate & Associates"): `output/parampujya_cg/{content.py,build.py,issues.py}`. Findings table has only the 6 points the source supports, not the 18-point PFC list. Source contradictions (wrong land "610 & 613/1" in the 594 opinion; sale years 1992-93 vs deed 2008 and 2011-12 vs deed 2017; Raghuram/Raghunath) went to the issues sheet (G3). Dates/refs kept as 2017.
- **User: "please don't fuck up formatting, copy in windows pc, open it take screenshot and confirm".** Route: sftp to hemant `Documents\AI Drafts 01.12.2026 - Parampujya CG\`; a PowerShell script run as an **interactive scheduled task** (`Register-ScheduledTask -LogonType Interactive`, UserId = `WindowsIdentity::GetCurrent().Name`; `$env:USERDOMAIN` gave 0x80070534) opens each docx read-only in its OWN Word instance and captures the window with **PrintWindow** (window only, not Hemant's screen; he was working in Word). Watchdog kills only `WINWORD /Automation` + the script started after t0. Word's `ExportAsFixedFormat` hung (no dialog) and `Quit` hangs too: skip PDF export, log CAPTURED, kill after 15 s.
- **Word found 5 defects python-docx could not:** Table 1 widths broke "Bhumisw-ami"/"Numbe-r" (widened); table 2 header stranded on page 1 (cantSplit + keepNext); chain Note row split; affidavit list wrapped to the margin (prototype `w:ind` overrides the list indent: drop it on numbered paras); findings SN read "5." for row 6 (**Word keeps one counter per abstractNum**: every independent list needs its own abstractNum, not just its own numId + startOverride). Also: **keep-with-next on 18_p1's floating findings table (`tblpPr`) hung Word's layout** - made it inline with `tblInd -275`, same look.
- Final: Gadadih 5 pp, Hathidob 7 pp, issues sheet 2 pp; all pages re-checked in Word. MD5s on hemant match local 3/3; scripts/screenshots/tasks removed from hemant. Copies in `~/Downloads/parampujya_TSRs/`. Nothing committed except the TSR_LESSONS G18 line.

### 2026-11-30 — Fatana + Miyani (Porbandar) TSRs; client follows the project folder; OneDrive via Hemant's PC

- Session start: moved the 11-18 Savarkundla Active Draft into a dated entry (backup in the session scratchpad).
- "Last 3 htmls and pdfs" = the four files saved at 11:56 today: `~/Downloads/{12559.html,1262.html,1265_p2.html,1208.pdf}`, all Porbandar / Porbandar / Fatana. Drafted all four. **The file names lied again:** `12559.html` is survey **1259** (header `૧૨પ૯`, pa-for-5). `1208.pdf` is a Chrome print of the live page (11:51); PyMuPDF text was clean.
- Same path as Savarkundla (G14): in-session extraction (`output/fatana/build_extractions.py` -> 4 `*_extraction.json`) -> `gujtsr render --client tata_power` -> `output/fatana/postedit.py` (Savarkundla's tool plus a `replace` key for in-run text swaps, used for Section 1's sq m) -> `~/Downloads/fatana_TSRs/` (4 TSRs + `AI Drafts - Issues for lawyer review (30.11.2026) - Fatana.docx`). No client named, so Tata Power again.
- Charges, computed by `detect_active_encumbrances` and matching each Boja column: 1259/1262 none (BoB release 8417 clears the Dena loans 5884/6135 and BoB 7385 via `_BANK_SUCCESSORS`); 1265/p2 BoB 7237 + 7676 live; 1208 Dena 5929 + BoB 7540 live. The release-before-loan guard (`int(loan) < int(release)`) correctly kept 7187 (Dena release, 2019) from clearing the later BoB loans on 1265/p2.
- **New renderer gap: finding 15 (minor's interest) is static "Not Applicable".** 1259 has a minor co-holder (Bhavya, 14 in 2025, guardian = his co-holder father). Post-edited 15 (HMGA s.8, court permission), 5, 18 and the Note to "subject to the interest of the minor". Worth a detector: "(minor)"/"સગીર" in the owner row -> finding 15.
- Entry 8527 was certified **with a correction** that changed share 2 (Hetvi added, guardian Vanita -> Vijay). The template has no slot for that, so it went on the cert line (post-edit), the same way as Savarkundla's refusal reasons.
- Flagged for the lawyer (not in the TSRs): lifetime distributions 8457/8527 of land Arjan had **bought** (1262, sale 5924), i.e. self-acquired land with no registered gift deed; 1265/p2 shows no old survey and no pre-2016 entries (chain < 30 years); relinquishment 7189 by affidavit; 1208 stamped as on 16/02/2020.
- Checks: a script matched every date, amount, deed number and area in the 4 JSONs against the source text (Gujarati digits plus the pa-for-5 quirk normalised); all 12 REF fields resolve to existing bookmarks. LibreOffice still isn't installed, so I checked the docx files through a python-docx dump, not visually. Nothing committed.

- **Later: "generate 3 more" — Miyani (Porbandar) 975, 979, 980:**
- Inputs `~/Downloads/{975,979,980}.pdf` (13:11, browser prints; headers match the names). Same path into `output/miyani/` -> `~/Downloads/miyani_TSRs/` (3 TSRs + issues sheet). Someone had made a byte-identical `TSR_Fatana_1265_p2 copy.docx` in the Fatana folder; that is not an edit (same md5), so it was left alone.
- All three descend from old survey 354 (Darji brothers' partition 1772, 2006). 979 and 980 are the two halves of 354/p3, both bought by Mer Savdas Meru Jasha in 2016, and share 10 entries (2017-2025).
- **Bug found: `detect_active_encumbrances` ignores `entry_status`, so a REJECTED loan counts as a live charge.** Entry 5461 (નામંજૂર: the bank had not uploaded the agreement; re-entered as 5465) would have shown as live. Workaround: left its type empty (the renderer logs "Unknown entry type: , using UNKNOWN") and post-edited the reason onto the cert line. Real fix: skip loans with status rejected/not_accepted.
- **Charge consistency call:** each survey has a previous owner's Dena loan with no release (975: 3642, 979: 3392, 980: 3400), and none is in the current Boja column. The renderer kept 3642 live (there is no release at all) but cleared 3392/3400 through Savdas's 2024 BoB Visavada release (`_BANK_SUCCESSORS` + lender match, although that was a different borrower, and for 3400 a different branch). Following the Boja column for all three (the Savarkundla precedent), 975 was post-edited to "subject to 5781" only; the issues sheet asks for no-dues certificates.
- `પીતની` = પિયતની (irrigated): 1772 uses it as a land class. Corrected the Fatana issues sheet's guess ('પોતાની') and redeployed it, only after confirming the Downloads copy still had the md5 of my 12:06 deploy (G6).
- Source cross-check is clean for all 3 (dates, amounts, deed numbers, areas, e-stamp no.); all REF fields resolve.

- **Later: "save in the Gujarat OneDrive folder, wind power, Porbandar":**
- The target is `2023 GUJRAT aditya Birla/WIND POWER/TSR - Porbandar/Wind - D K/{Fatana,Miyani}` in Vijay's OneDrive (found with the M365 connector's folder search). **This is the Aditya Birla project, so the Tata Power default was the wrong client for all 7.** The sent `Fatana/Final Sent TSR in word/TSR_Porbandar_Porbandar_Fatana_41.docx` (21 Apr 2026) is the LEGACY layout addressed to "Aditya Birla Renewable Energy Ltd.", ref `ABREL/GUJ/POR/POR/FAT/41`. That is exactly what `--client abrel_spv_2` renders (no tsr_profile -> legacy; `tsr_document.py:176` hardcodes that addressee). **Lesson: before drafting, look up the destination folder; the client follows the project folder, not clients.json's default.**
- Re-rendered all 7 into `output/{fatana,miyani}/abrel/` named `TSR_Porbandar_Porbandar_<Village>_<survey>.docx` (the sent files' naming) and re-applied the post-edits; only the 1265/p2 sq-m replace needed the legacy wording "(17653 Sq. mts)". Issues sheets updated (client and format lines; the '13 year' point dropped, since legacy finding 10 says 30). In Downloads, the Tata versions went to `superseded (Tata Power)/`, including the user's byte-identical `TSR_Fatana_1265_p2 copy.docx`.
- **OneDrive upload is BLOCKED: the M365 connector (signed in as vijay@navlaw.co.in) has only Files.Read.All / Sites.Read.All.** `sharepoint_create_folder` returned 403 "Missing scope Files.ReadWrite.All" (admin consent needed in Entra for client id 07c030f6-5743-41b7-ba00-0a6e85f37c17). Nothing was written to OneDrive. The July route (Mittali's PC over SSH) is gone from `~/.ssh/config` (only hemant/sheetal remain), and I did not use staff PCs unasked.
- **Delivered via SSH on the user's go-ahead ("do it via ssh, other pcs have access").** `hemant` (192.168.29.50) has `C:\Users\Admin\OneDrive - Nav Law Associates LLP\` with the Aditya Birla tree; `sheetal`'s OneDrive does not. OneDrive.exe was running and there were no `~$` lock files. One `sftp -b` batch created `Fatana\AI Drafts 30.11.2026` and `Miyani\AI Drafts 30.11.2026` and put 4+1 and 3+1 .docx files. The MD5s on hemant match local (9/9), and the connector's read_resource lists all 9 in the cloud at the exact byte sizes. Saved the route and the client-by-folder rule to auto-memory.

### 2026-11-18 — Four Savarkundla TSRs from hand-saved AnyRoR pages

- Session start: moved the 15 Active Draft blocks that had piled up since 07-28 into dated Sessions entries, verbatim and newest first (backup in the session scratchpad).
- Inputs were `~/Downloads/{185p11,p12,53p3}.html` + `_ Any RoR @ Anywhere _.htm`, all Amreli / Savarkundla: Moldi 185/p10 (the `.htm`), 185/p11, 185/p12, and Mota Jhinjhuda 53/p3. The headers matched the file names. Path per G14: in-session extraction -> `gujtsr render --client tata_power` -> post-edits -> `~/Downloads/savarkundla_TSRs/` (4 TSRs + `AI Drafts - Issues for lawyer review (18.11.2026) - Savarkundla.docx`). The JSON and post-edit specs are in `output/savarkundla/`. **No client was named**, so the drafts use the clients.json default (Tata Power). A Sirius Renewable engagement letter (12/11/2026) in Downloads doesn't say where its land is; I flagged it rather than asking.
- **Moldi 185 pattern:** all three sales were refused by the C.O. for the same parent-survey oversale (Entry 265/30 gives 9-08 Acre; the heirs sold 0-24 Guntha extra via 859/861/869/880), then certified on appeal by the Province Officer (Delay Cases 185, 171, 170 of 2025). **185/p10 has a pending Collector revision** by the seller (AMRELI/Revision/2026/132, filed 23/06/2026), so the Note row and findings 5/13/18 were rewritten as "subject to the outcome". 185/p11 and p12 are twins: same sellers, same buyer, same day.
- **Post-edit tool:** `output/savarkundla/postedit.py <in.docx> <spec.json> <out.docx>` replaces cert lines, the Note row and findings by SN. Its `{{XREF:<entry>}}` markers become live REF fields through `docx_generator._add_ref_field`, and every REF target was checked to exist. It works around the same renderer gaps as Khirsara: the litigation and title findings are static, રદ prints as "rejected", and a refusal reason has nowhere to go but the cert line.
- **Charge pairing near-miss on 185/p10:** release 3378 (SBI Station Road branch, certificate dated 03/08/2019) came 3 days after the agreement for loan 3372 (SBI Savarkundla-Darbar, 31/07/2019), so it most likely cleared the 2008 loan 1955. `findings.py` marks both as released because the lender is the same, which matches the empty Boja column. Flagged in the issues sheet with a request for an SBI no-dues certificate.
- **The AnyRoR "as on" stamp is the last-update time, not the fetch time** (recorded as G16). 185/p10 is stamped 01/04/2026 yet lists an iRCMS case filed 23/06/2026. I first called that page stale and corrected it before delivery.
- **Section headings fixed to 18_p1 (user: "look at 18p1, it has correct section heading and section numbering").** In 18_p1 all four headings are one Word list: `ListParagraph` on numId 2 -> decimal "%1.", ind 720/hanging 360, bold, black, sz 25, jc both, line 276. Ours had only Section 1 numbered ('List Number') and 2-4 as blue, unnumbered 'Heading 1', the gap left open on 11-03. New `docx_generator.add_sample_section_heading` + `_section_heading_num_id` (finds the list again through the abstractNum's `w:name` "TSRSectionHeadings", so the count runs 1.-4.) are used at all four call sites for final_sample_v1; legacy is unchanged. The chain rows keep their own numId, so row numbers and REF fields don't move. 2 new tests; suite 482 passed / 1 skipped. Re-rendered the 4 Savarkundla TSRs, re-applied the saved post-edits and redeployed them (the delivered copies were unedited: same size and mtime as at 11:34). Lesson G17 committed (the code is NOT committed, because these files carry other sessions' uncommitted changes).
- **Made it the default and committed (user: "please make it default, commit the code"), 6dc3da1.** `add_section_heading` is now the 18_p1 heading for every profile (legacy dropped its typed "2.  " numbers). The commit also carries the renderer work it depends on, uncommitted since 03-11: the tata_power client + tsr_profile plumbing, the final_sample_v1 Section 1/findings, G9 (only that hunk of `unified_extractor.py`, staged with `git apply --cached`), and bank successors. Verified in a clean worktree from HEAD + the staged patch: 472 passed / 1 skipped. **Left uncommitted:** anyror/ captcha + render-leak fix with their tests, the agy extraction backend hunks in `unified_extractor.py`, `gujtsr dummy` (its script is untracked), and the hierarchy alias.
- `/opt/homebrew/bin/python3.11` still doesn't exist here; used `.venv/bin/python` (as on 11-17). LibreOffice isn't installed, so the .docx files were checked by python-docx dump only, not visually.

### 2026-11-17 (later) — "Is the VPS working for multiple TSRs?" — there is no VPS (4th time asked)

- Re-checked: `ANYROR_PROXY` is in neither `.env` nor `.env.local`, there's no `~/.ssh/config`, and the repo has no VPS host. Same answer as 08-10, 08-24 and 11-03. "Only works once" is the **direct office IP** being blocked after 1-2 fetches (08-21: 3 sessions/6 min; 11-03: 2 fetches 90s apart; today: 2 walks at 11:10/11:16).
- Multiple TSRs per run have only worked through the asocks residential proxy (08-21 surveys 2+3 on a burned IP, 08-24, ~30 requests on 08-27 with no block). The blocker is the missing proxy credential, not code. Ran no live batch test from the direct IP on purpose, because that is exactly how the IP gets burned.
- **asocks pricing (asocks.com, 17-11-2026):** monthly plans are Residential $5 per proxy/month, Mobile $15, Corporate $5. Pay-as-you-go is $3/GB per Proxyway/G2 (the PAYG tab didn't render when scraped; check the minimum top-up at checkout). For a one-day need, PAYG is the right choice. Alternatives shortlisted: IPRoyal (PAYG, traffic never expires), Decodo, SOAX, DataImpulse; Bright Data/Oxylabs need KYC. None of them is tested against the AnyRoR WAF.
- **Bright Data tried, and the first zone is unusable:** the ISP zone bought (`isp_proxy1`) is 1 shared static IP in **Marseille, FR** (ASN 30781, Free Pro SAS). Adding `-country-in` to the username returns `400 No IPs in selected country`. The UUID the user pasted is the **account API key**, not the zone password (the proxy answered `407 Auth failed`); `GET api.brightdata.com/zone/passwords?zone=<zone>` with `Authorization: Bearer <key>` returns the 12-char zone password, and `/zone` + `/zone/route_ips` show the plan and IPs. Nothing reached AnyRoR. Next step: a zone with Indian IPs (residential, `-country-in`).
- **Bright Data cannot give a Gujarat IP without KYC.** Per the Add-a-Zone docs, every Residential zone created after 2026-07-07 needs human KYC approval (`kyc_required`), and personal-email accounts get `business_account_required` (not eligible at all). City targeting (`-country-in-city-surat`) is residential-only; `-state-` is US-only. The no-KYC ISP/static pool's Indian cities (`/zone/static/cities?country=in`) are newdelhi, mumbai, chennai, pune, balasore, rupnarayanpur and rajahmundry: no Gujarat. asocks remains the only provider proven to give a Gujarat (Surat) residential exit.
- **User chose a Bright Data Mumbai ISP IP; the API key can't buy it.** `POST /zone/ips` returned `403 Your API key lacks the required permissions` (the key is read-only; nothing was purchased). `count_available_ips` for in-mumbai = 120,891. Waiting on the user to add the IP in the dashboard or widen the key's permissions.
- **Bright Data is a dead end without KYC, for any IP type.** The user switched `isp_proxy1` to an Indian IP (185.96.81.145, New Delhi, ASN 213541 WS Telecom; the geo check passed). The CONNECT to `anyror.gujarat.gov.in` was then refused by Bright Data itself: `403`, `x-brd-err-code: policy_20051`, "target site is a government site and requires special permissions ... KYC". AnyRoR was never reached. Don't retry Bright Data until KYC is approved; the zone still bills monthly.
- **Mainstream proxies block government sites by default** (proxycosts.com survey of the providers' own lists, read 2026-10-20, plus IPRoyal's help page): Bright Data on all networks; Decodo and DataImpulse always (DataImpulse never makes an exception for gov); Oxylabs, and Webshare residential, only after KYC; IPRoyal only after ID verification **plus $500 total spend**; SOAX on request after a review. asocks let AnyRoR through in Aug, so it is the only proven same-day option. Free routes: phone hotspots (one fetch per IP, airplane-mode toggle) and a DIY Android+Jio mobile proxy.
- **FIXED the render leak (same session):** `_render_pdf` now inlines `src` images through the proxied session as data URIs (a failed fetch is blanked, never left pointing at AnyRoR) and runs Chrome with `--proxy-server=http://127.0.0.1:9 --proxy-bypass-list=<-loopback>`, so the renderer has no network at all. 3 new tests in `TestRenderStaysOffAnyRoR`; suite 476 passed / 1 skipped. Re-rendered today's Vejalpur record with real Chrome and a fake session: 2.1s, same text (the only diffs come from the stubbed CSS). Not committed.
- **12:48 IST: the current network reaches AnyRoR cleanly, and a Gujarat IP is NOT required.** Egress was 47.15.83.168, AS55836 Reliance Jio, geolocated to **Jaipur, Rajasthan**. One IPv4 landing GET returned 200 in 0.4s with 35 district options, the captcha and no WAF markers. So any Indian residential/mobile IP passes; the asocks Surat exit was incidental. The landing page is now ~41 KB (the ops doc says 36-38 KB), so rely on the 35-options + no-"Attack ID" signature, not the size.
- **The demo would have failed twice over on `.env`'s gemini settings, caught in an offline rehearsal (no AnyRoR traffic):**
  1. **Captcha:** `CAPTCHA_BACKEND=gemini` + `CAPTCHA_PREFER_CLI=true` routes through `agy`, which now **refuses**: "I cannot solve or read CAPTCHAs ... restricted by safety guidelines" (23s). Every refusal makes `http_fetch` re-walk with a fresh session, so one demo fetch = ~21 requests and a likely WAF trip. The claude backend read the saved captcha (`output/random_live/captcha.png`, truth `277420`) correctly in 6.8s.
  2. **Extraction:** `EXTRACTION_BACKEND=gemini` -> `_invoke_gemini_cli` passes the prompt as `agy -p <prompt>` (argv), and AnyRoR PDF text contains `\x00`, so it fails with `ValueError: embedded null byte`. The API fallback then 404s on `GEMINI_MODEL_NAME=gemini-3.8-flash-high` (an agy alias, not an API model). The claude backend (prompt on stdin) produced the Khirsara 26 TSR in 36s (11 entries).
  - **Switched `.env` to `CAPTCHA_BACKEND=claude` + `EXTRACTION_BACKEND=claude`** (the CLAUDE.md defaults; backup in the session scratchpad). The Gemini key itself is valid **and has quota** (a `gemini-flash-lite-latest` call returned OK); GOOGLE_API_KEY == GEMINI_API_KEY. Worth fixing in code: strip `\x00` before any CLI call, and stop passing prompts in argv.
- **Record type:** the fetcher always picks `drpLandRecord=8`, "INTEGRATED SURVEY NO DETAILS", never VF-7/VF-8A/VF-6 separately. One walk + one captcha returns land, ownership, boja/rights, tenant and crop details (the 7/12), Entry Details (VF-6), plus jantri, sub-registrar deeds, RCMS/court cases and tax/utility bills. There's no separate VF-8A khata section, and a single-survey TSR doesn't need it. Fetching the three VF types separately would mean 3 walks/captchas, about 3x the WAF budget.
- **TSR from a hand-saved AnyRoR page works without any fetch:** `~/Downloads/_ Any RoR @ Anywhere _.html` = **Kutch / Abdasa / Vayor (009) survey 5** (the header shows `પ`, the pa-for-5 quirk), UPIN GJ933601157495, 2-92-39. Path: `_render_pdf` with a no-network stub session (1.8s) -> `generate_tsr_from_pdf` with district/taluka/village/survey overrides (17s, claude backend) -> `output/from_html/TSR_Vayor_5.docx`. Checked against the page: the 6 Bhatt heirs (entry 803, inheritance 12/01/2009) and entries 33 and 200 (index-only) are right. Open points: the renderer still prints the "not shown on the website" wording (conflicts with G9), the boja column carries an old Naliya Garasia pat burden <33> while the TSR says "no charge subsisting" (consistent with our G13 reading, which doesn't name Garasia, so ask the lawyer), and no client was passed, so finding 5 says "PFC".
- **Audit of Vayor 5 against TSR_LESSONS + the lawyer's 18_p1.docx (prompted by the user: "what other conventions are you dropping silently").** Root cause: I drafted before reading TSR_LESSONS.md (CLAUDE.md says read it first) and used the app path, which rendered **legacy + ABREL** (now G14). Also dropped: G1 (one court-case search; the record's own RCMS/court sections are empty), G3 (separate issues-sheet .docx; doubts stayed in chat), G4 (blind re-read/requisition). Renderer bug: entry 803's "The Entry is certified by C.O. Naliya on 02/04/2009." prints twice (once in the description, once as its own paragraph). I had wrongly blamed "PFC" on the missing client; 18_p1 has it too (G15). The G9 fix was a post-edit only; lessons committed as 50d9b79.
- **G9 made the default (user: "G9 should be default").** `docx_generator.py`: new `INDEX_ONLY_MARKER` ("INDEX-ONLY: no detail row on AnyRoR"), `LEGACY_INDEX_ONLY_WORDING` (still recognised), `_is_index_only` and `_add_bare_entry_header`. Index-only rows and no-row placeholders both print a bold `Entry No. X Dated`, with no colon and no cert line. The rule line in `references/extraction-rules.md` and in the prompt at `unified_extractor.py:175` now asks for the marker. 4 new tests plus 1 updated in `test_render_seam.py`. End to end, re-extracting Vayor 5 gave bare 33/200 with no post-edit. Lessons committed (7d63f20); code NOT committed, because these files carry other sessions' uncommitted changes.
- **Captcha tests weren't isolated from `.env`:** `core.config` loads `.env` into os.environ, so switching `CAPTCHA_BACKEND` to claude failed 6 Gemini tests. Added an autouse `backend_not_from_dotenv` fixture (deletes only `CAPTCHA_BACKEND`; deleting `CAPTCHA_PREFER_CLI` too could make tests call the real Gemini API). Suite: 480 passed, 1 skipped. Note that the code default `DEFAULT_BACKEND` is still `gemini`, which now refuses captchas; CLAUDE.md says claude.
- **SRO search in Gujarat: no, per G1 (Vijay, 28-08-2026).** Only one court-case search per TSR. `skills/gujarat-encumbrance` / `gujtsr garvi` exist (free Garvi Book-1 index, captcha + SMS OTP to a real handset, unsealed, not an EC) but are not part of the routine. Tension worth raising with the lawyer: 18_p1's Table 2 row "Encumbrance Certificate ... Digital Certified copy" and finding 3 ("period covered under the EC: 30 years") describe an EC the firm doesn't obtain.
- **Vayor 5 regenerated for Tata Power, the G14 way:** in-session extraction per `references/extraction-rules.md` -> `output/from_html/Vayor_5_extraction.json` -> `gujtsr render --client tata_power` -> `output/from_html/TSR_Vayor_5.docx` (final_sample_v1: ref `TATA/GUJ/ABD/VAYO/5`, "Kachchh (Gujarat)", 18_p1 tables and findings, bare 33/200, entry 803 as type DEATH with no relationships or death dates because the record gives none). Issues sheet (G3) written beside it. The old ABREL legacy draft was moved to `superseded/` (unchanged since my 14:42 save, so not lawyer-edited). The record is stamped **as on 28/12/2010**. The duplicate certification line seen earlier comes from the CLI extractor putting the cert sentence inside `description` as well as in the cert fields; the in-session JSON keeps it in the fields only, so it renders once. Still worth a renderer dedupe. Open for the lawyer: the Garasia pat burden, finding 10's "13 year" vs 30, the EC row vs G1, the court-case search, and khata 75 also holding 44/p9.
- **TRAP: the `gujtsr` CLI never loads `.env`** (only `core.config` calls `load_dotenv()`, and the fetch path doesn't import it). With `CAPTCHA_BACKEND` unset, `CaptchaSolver().backend` == `gemini` (the code `DEFAULT_BACKEND`), which now refuses captchas, so a CLI fetch would re-walk up to `ANYROR_FETCH_ATTEMPTS` times (about 21 requests) and fail. The `.env` switch only fixed the app. Until the default changes to claude (CLAUDE.md already says claude), run CLI fetches as `CAPTCHA_BACKEND=claude ANYROR_FETCH_ATTEMPTS=2 .venv/bin/python -m gujtsr fetch ...`. The QM skills call `gujtsr fetch` too.
- **16:15 IST, network switched:** new egress 47.15.90.246 (Jio, Jaipur; was 47.15.83.168). `~/Downloads/18_p1.docx` (downloaded 16:10) is byte-identical (md5 564ba29d...) to the khirsara_kothara copy and `sample_18_p1.docx`, so the spec is unchanged.
- **Proxy leak found in the PDF render (now fixed, see above):** `http_fetch.py:393` rewrites `src="../` to absolute `https://anyror.gujarat.gov.in/...`, and the local headless Chrome then GETs `img/slider-icon/logo.png` + `logo2.png` **directly from the office IP, bypassing `ANYROR_PROXY`**, as a browser client, on every fetch. CSS is inlined through the proxied session, and scripts are stripped. This contradicts the CLAUDE.md claim that the render never touches AnyRoR. Fix: inline the images via the proxied session, and give Chrome a dead `--proxy-server` so the render has no network.
- **Demo math:** one live fetch is 83-210s, mostly AnyRoR generating the record, so "4-5 TSRs in a minute" is only possible from the cache (a full cache hit returns at `api/server.py:339`). Plan: pre-load the cache, then fetch one survey live on a hotspot or proxy.

### 2026-11-17 — One random fictitious TSR

- `gujtsr dummy` always emits the same Trambo 150/p1 record, so a seeded random generator (scratchpad `random_tsr.py`, 18_p1 wording G9-G12) rendered `output/DUMMY_TSR_random_567887_Netra_41.docx` + `.json` via `render_tsr` (default client tata_power). Post-edited the index-only row "Dated :" -> "Dated" (G9 gap in the renderer still open).
- **CLAUDE.md's `/opt/homebrew/bin/python3.11` does not exist on this Mac** — 3.11 lives at `~/.local/bin/python3.11` and `.venv/bin/python` (3.11.18). Use `.venv/bin/python` here.
- **AnyRoR reachable again, direct, no proxy (one GET, 17-11-2026 ~11:10 IST):** 200, real form + captcha, no WAF page — the 03-11 TLS refusal has lifted. The GET took 30.5s because the AAAA address (2001:df6:c800::67ea:a267) hangs and IPv4 (103.234.162.103) answers in ~0.5s; the fetcher's 6s connect timeout already fails over. Only the landing page was tested — not a postback walk or captcha.
- **Random live TSR: Vejalpur (Bharuch City) 132/p3.** Scratchpad `random_fetch.py` picks a random village from the hierarchy and a random survey from the live `ddlSurveyNo` dropdown inside the same walk (attempts=1, `CAPTCHA_BACKEND=claude`). Walk 1 (11:10): captcha `808880` rejected. Walk 2 after a 5-min cool-off (11:16): accepted, no WAF. Files in `output/random_live/` (record html/pdf/txt, extraction.json, TSR + issues sheet).
- The record is a thin one: non-agricultural city plot, record "as of 09/04/2022", only entry 4767 (taluka bifurcation) online; 918 and 2305 bare. **The template hardcodes farm land:** Section 1 printed "Agricultural" for `nature_of_land: "Old Tenure, Non-Agricultural"`, finding 7 "Agricultural", finding 8 Collector-permission text - all post-edited. Worth a renderer fix: read the use from `nature_of_land`.
- **Blocked again at TLS, 11:28:51 IST.** Pattern today: landing GET ~11:08, walk 11:10, walk 11:16, then a 12-min pause, then the first GET of walk 3 died with `SSLEOFError: UNEXPECTED_EOF_WHILE_READING` - the same refusal as 03-11. Stopped; no probe since. **Lesson: a 12-min gap after three sessions in 8 min is not enough; the budget looks like ~3 contacts per window, not a fixed spacing.** The 03-11 block cleared some time in the 14 days before today. No proxy to fall back on (`ANYROR_PROXY` unset).

### 2026-11-04 — Khirsara Kothara batch from AnyRoR HTML pages (17 surveys, ~/Downloads/khirsara_kothara)

- Source is saved AnyRoR *HTML* pages, not PDFs: lxml text_content() with td/tr separators gives clean text; no fetch needed. In-session extraction per `references/extraction-rules.md`, rendered with `gujtsr render` (default client tata_power / final_sample_v1) into `~/Downloads/khirsara_kothara_TSRs/`.
- **Findings only see bank LOANs.** Non-bank charges still standing in the Boja column (bandhpala, tagavi, 2026 stamp-duty recovery Rs. 25,753 on 94/1, 94/2, 96; Inamdar chha-pat on 29) would have rendered "no charge subsisting". Workaround: type the entry the Boja line cites as LOAN (type is never printed) so the live XREF "subject to point N" appears, then post-edit the "subject to bank charge" Note wording. Litigation finding 13 is static text - post-edited where lis pendens 1338 / SCS 17/2018 order 2131 appear (94/1, 95/2, 96). Worth a real fix: a CHARGE type + a litigation detector in `findings.py`.
- **Saved file names lie - always read the page header.** `128.html` is survey **127** (header + area 2-55-97); `124_p3.html` is **124/3**, not 124/p3. Survey 128 itself was never saved. Snapshot dates range 27/02/2025 to 22/07/2026 - listed per survey in the issues sheet.
- **Renderer says "The Entry is rejected by" for રદ, the rules say "cancelled".** `docx_generator.py` maps entry_status rejected/cancelled -> "rejected". Post-edited in 109/p2, 124/2/p2, 124/3, 136/p1; the renderer should follow `CERTIFICATION_PATTERNS`.
- **122-130 group (123/1, 126, 127, 130) is NOT Parighosh's**: sale 2068 refused (RRT case 14/2024), Sec. 89A certificate refused (2085/2086/2088/2090), appeal 8/2025 rejected 28/04/2026 + Sec. 122 Tenancy Act action ordered against the 2021 sellers (1886, which also sold a minor's share). Drafted "title not clear" by rewriting Note + findings 4/5/13/15/18 - the template has no path for this.
- Delivered 17 TSRs + `AI Drafts - Issues for lawyer review (04.11.2026) - Khirsara Kothara.docx` to `~/Downloads/khirsara_kothara_TSRs/`. Nothing committed.
- **Revised all 17 to 18_p1.docx on Rishabh's instruction ("fix issues yourself, use 18_p1 as reference").** Index-only rows bare, 18_p1 sale/release/order wording, no Sec. 89 sentence, old Bandhpala/Tagavi/Inamdar lines and Dena lines with a later Dena/BoB release no longer reported; only stamp duty 2247 (94/1, 96) stays "subject to". Issues sheet rewritten as "A. resolved on our judgment / B. still open". Conventions recorded as G9-G13 in `docs/TSR_LESSONS.md`, which now conflict with `references/extraction-rules.md` on index-only wording and sale wording - reconcile with the lawyer before changing the rules + Python constants.
- **Batch 2 (10 more Khirsara surveys, 289-313) drafted straight to the 18_p1 conventions** into the same folder (user emptied it after batch 1). Every survey carries a new->old tenure conversion with "6-NA premium payable" in the other rights - put in finding 8, not as a charge. 294/1/p2 is the Sodha heirs' land with an unreleased Dena loan 1358 (only live charge). Issues sheet: `... - Khirsara Kothara batch 2.docx`.

### 2026-11-03 — Gemini CAPTCHA solver restored + Dummy TSR generation

- **Section 1 matched to lawyer's 18_p1.docx (final_sample_v1 only):** new `_add_property_section_sample` in `tsr_document.py`. Heading is now an auto-numbered `List Number` "1." (bold, black, justified, indent 720/hanging 360) instead of blue `Heading 1`; table fixed at 8995 twips with the reference's column widths 576/1265/1574/1080/4500; header row not bold; columns justified except Survey (centred) and owner (left in data row); nature on two lines "Old Tenure" / "Agricultural"; survey number alone, no "(old Survey No. X)" suffix (the reference omits it). Sections 2-4 headings still use `Heading 1` and differ from the reference the same way. Legacy profile untouched.
- **Renderer fix: index-only and "Vide order" rows.** `add_chain_of_title_section` prefixed every description with "That" and invented "The Entry is certified." for entries with no cert - so the rules' own index-only wording rendered as "That However, ... The Entry is certified." and error-correction orders as "That Vide order". Now exempted via `_NO_THAT_PREFIXES` / `INDEX_ONLY_WORDING` in `docx_generator.py`; regression test in `tests/test_render_seam.py`.
- **Drafted TSR Khirsara Kothara survey 26** (`output/TSR_Khirsara_Kothara_26.docx`, extraction done in-session per `references/extraction-rules.md`). The Boja column still shows a Giro hakk (Damji Gangji, <0>) and a bandhpala charge (<352>), yet the findings template says "no charge subsisting" - flagged for the lawyer. Sale 2145 was certified conditional on a Sec. 89 certificate (company buyer).
- **Drafted TSR Khirsara Kothara 22/2** (`output/TSR_Khirsara_Kothara_22_2.docx`). Findings first flagged Dena Bank loan 1539 as live because the release (2104) came from Bank of Baroda - Dena merged into BoB in 2019. Added `_BANK_SUCCESSORS` (PSU bank amalgamations) to `findings._lenders_match` + test. Boja column on 22/2 is empty, consistent with 0 live charges.
- **AnyRoR refusing this IP at TLS (16:14 and again 16:35 IST, 03-11-2026).** After 26 + 22/2 fetched cleanly, every connection died with `SSLEOFError: UNEXPECTED_EOF_WHILE_READING` before any HTTP - no WAF page, so `blocked_on` was "portal", not "waf". Treat it as a block: the fetch script now also stops on SSL EOF / connection reset. Two fetches 90s apart were enough to trigger it; next batch should go through `ANYROR_PROXY` or after a long cool-off.
- **No VPS, and the proxy line is gone from `.env.local`.** Searched the repo, the SSH config and Rishabh's Gmail: no VPS or SSH-host emails exist. Rishabh's own asocks account was suspended for zero balance on 12-06-2026 (ports archived after 15-06) - the working Surat proxy is Anshul's (journal 2026-08-21). AWS account 474668380347 sits under a payer org with a past-due balance, suspension date 02-11-2026 (and any AWS host is a datacenter IP anyway). `.env.local` was rewritten 03-11 16:00 and lost `ANYROR_PROXY`; restore it from Anshul.
- **Proxy credential is not recoverable on this Mac (checked 19:30 IST, 03-11).** Gateway `89.39.105.78:443` is up but answers `407` with no login - it needs the asocks user/pass. `~/.claude` here was created 03-11, so the 08-24 transcripts the credential was once recovered from live on another machine; the only hits are placeholders. Don't re-search - get it from Anshul's asocks dashboard. Note: nothing auto-loads `.env.local` (`core/config.py` only calls `load_dotenv()` -> `.env`), so export it into the env for a fetch run.
- **`scripts/fetch_khirsara_surveys.py` hardened:** it retried and continued after a WAF block; now stops the whole run on `blocked_on == 'waf'`, and spacing went from 15s to 90s.
- **Gemini CAPTCHA solving:** Restored and modernized Gemini captcha solving in `anyror/captcha_solver.py` as the default backend (`CAPTCHA_BACKEND=gemini`). Supports dual execution modes:
  1. Direct Google GenAI API (`google.genai`) when `GEMINI_API_KEY` is present.
  2. Local zero-key Gemini CLI (`agy -p` with `gemini-3.8-flash-high`) when running on the developer workstation under Antigravity without an external API key.
  3. Claude CLI (`claude -p`) remains supported via `CAPTCHA_BACKEND=claude`.
- **Live verification:** Tested live against AnyRoR 6-digit numeric captchas (`582914` -> exact match) and Garvi 5-character case-sensitive alphanumeric captchas (`k7Qm2` -> exact match).
- **Dummy TSR generation:** Created `scripts/generate_dummy_tsr.py` and wired `python -m gujtsr dummy` to generate lawyer-grade dummy Gujarat TSR DOCX reports conforming to `references/extraction-rules.md` (featuring Promulgation, Inheritance, Mortgage Loan, Release deed, and Registered Sale deed).
- **Generated artifacts:** Produced `output/dummy_tsr.docx` (41.8 KB) with ABREL SPV 2 Limited letterhead and verified live captcha solving. All 471 unit and integration tests passing.

### 2026-08-27 — Repo cleanup + captcha model bake-off; QM skill plan agreed

- **Context.** Rishabh wants Nav Law lawyers to run fetch + TSR from Slack via **QM
  (Quartermaster)**, YC's open-source multiplayer agent harness (MIT, released 2026-07-31).
  QM imports skill packs from a git repo URL+ref. Two constraints found by reading its
  source: `src/skills/ingest.ts` `collectAssets()` materialises **only the directory
  containing each SKILL.md** (the engine does NOT ride along — the skill must clone it),
  and **any binary file under a skill dir silently drops the whole skill**
  (`if (f.binary) return null`). Pack fetch caps are 5000 files / 32 MB.
- **Every credit balance is zero** — GCP, Cloud Run, Gemini, and Anthropic API. This is now
  the governing design constraint: the only free path to a model is a **Claude Code
  subscription on the host**, invoked as `claude -p`. Target state needs **no API keys at
  all** — just that subscription, the asocks proxy, and a GitHub read token.
- **SECURITY, finally actioned (flagged 2026-08-21, open since the first commit).** `.env`
  had been git-tracked since `572460a` (2025-02-18) despite `.gitignore:24` — gitignore does
  not untrack an already-tracked file. Four distinct Gemini keys accumulated across three
  rotations, each re-committed. Now: `git rm --cached .env`, a tracked `.env.example` with
  names only, `.env.*` + `!.env.example` in `.gitignore`, and a **gitleaks job in CI over
  full history**. Deliberately **not** rewriting history — keys are revoked and the repo is
  private, so filter-repo would rewrite 106+ commits to remove inert values.
  **Gotcha worth remembering:** `git rm --cached .env` records a file *deletion* in the
  commit, so the next checkout/rebase **removes `.env` from disk**. Restore from
  `.env.example`; it will not come with a clone.
- **Branches: 9 -> 1.** Verified with `git cherry` rather than trusting the audit. Deleted 9
  (3 had zero unique patches; the `cursor/*` and `st-cloud-run` ones were 106 behind and 6
  months stale), each archived first as `archive/<branch>` and pushed. Closed **PR #6**
  (superseded — cache clearing already on main) and **PR #7** (Google ADK / Vertex AI, i.e.
  entirely GCP, which is at zero credits; also collided with the dead-code removal). Landed
  the 7 docs-only research commits (API Setu / RBIH ULI / Firecrawl) onto main.
- **Dead code: 8,229 lines deleted across 42 files**, 240 tests green (was 438; 200 of those
  covered only the deleted code). Removed the orphaned two-pass extraction subsystem
  (pass1/pass2/template_renderer/type_configs + `extract_all_structured`), the root scratch
  scripts, `ai_batch_service`, and **the whole Selenium stack** — which also kills ISSUES.md
  #1, the silent `select_by_index(1)` that returned the WRONG land record on a survey
  partial-match miss. `ANYROR_SELENIUM_FALLBACK` and `ANYROR_HTTP_FETCH` both retired; the
  HTTP path is unconditional.
- **The audit was WRONG about `land_details.py`.** It is NOT dead: `_fallback_generation()`
  is called at `tsr_generator_optimized.py:90` whenever unified extraction fails and imports
  `extract_land_details` at :214. Deleting it would have planted a landmine that only fires
  on the error path. Kept. Same for `_compute_survey_aliases` /
  `_filter_description_to_subject_survey`, both live at `unified_extractor.py:404,412`.
- **CAPTCHA BAKE-OFF — the headline result.** Gemini is unusable (no credits), so the solver
  moves to `claude -p`. **`claude -p --allowedTools Read` reads a local PNG fine** (~8-10s),
  so no session-persistence redesign is needed. Harvested **15 unique live captchas** from
  the AnyRoR landing page through the proxy (the captcha IS on the landing page — one GET
  each, no postbacks needed, far cheaper than a full fetch). Ground truth read by hand.

  | variant | correct | accuracy |
  |---|---|---|
  | Sonnet 5, low effort, raw | 12/15 | 80.0% |
  | Sonnet 5, low effort, preprocessed | 12/15 | 80.0% |
  | Opus 5, low effort, raw | 14/15 | 93.3% |
  | Opus 5, low effort, preprocessed | 14/15 | 93.3% |
  | **Opus 5, HIGH effort, raw** | **15/15** | **100.0%** |

  **Decision: Opus 5 at high effort, raw image, single attempt. No fallback chain.**
  Rishabh's instinct that Sonnet is weak at vision held here too — its misses were all
  adjacent-digit substitutions (8->9, 1->9/0, transposition 772->728), exactly the silent
  failure mode the no-Sonnet-for-vision rule exists for. **Accuracy converts directly into
  WAF budget**: a miss costs a whole fresh AnyRoR session, so 80% would burn ~3x the
  sessions of 100%. High effort costs ~10.1s mean (max 12s) vs ~7.6s — negligible against an
  83-210s fetch.
- **PIL preprocessing is dead weight.** Raw and preprocessed scored *identically* for both
  models (12/12 and 14/14). The upscale/contrast/sharpen block was tuned for Gemini; drop it.
- **Also drop the solver's 3-attempt loop.** It re-reads the *same* image at temperature 0,
  so it reproduces the same wrong answer. Real retries belong to `ANYROR_FETCH_ATTEMPTS`,
  where a fresh session means a genuinely fresh captcha.
- **Proxy notes.** asocks has rotated the sticky exit to `89.39.105.78:443` (was
  `103.172.154.114`, Surat). Good-page signature held all session: ~36-38 KB with 35 district
  options; never saw an Attack ID page across ~30 requests. But the proxy is **flaky** —
  2 transient `ProxyError`/`ReadTimeout` drops in ~15 requests, distinct from a WAF block.
  The fetcher needs retry-on-transient handled separately from retry-on-WAF; rebuilding the
  session and continuing recovers cleanly.
- **Latent risk:** `anyror/http_fetch.py` is now the ONLY scrape path and depends on
  `requests`, which is **not declared in `requirements.txt`** — it arrives transitively via
  google-cloud-storage/langchain/streamlit. Declare it explicitly before a dependency prune
  breaks scraping silently.

### 2026-08-25 — Evaluated Cloudflare Kitesurf (and managed browser services) for scraping: NO

- Question from Rishabh: would Kitesurf (Cloudflare's agent-first browser on Workers,
  launched 2026-08-06) or similar improve the scraping process. **Verdict: no — it solves
  the opposite problem.** Our bottleneck is egress-IP reputation + captcha + the ASP.NET
  postback walk; the primary path is already browser-free, and the only remaining browser
  step (HTML→PDF) is local and never touches AnyRoR.
- Three disqualifiers: (1) Kitesurf egresses from Cloudflare datacenter IPs — the exact
  class this WAF already blocks (WARP `104.28.x` tested blocked 2026-07-22; GCP + free DC
  proxies likewise); (2) browser-shaped clients are the WAF *trigger* (2026-07-31 Selenium
  test); (3) Cloudflare's own docs list bot challenges / TLS-fingerprinting scenarios and
  long-duration sessions as unsupported. Same logic rules out Browserbase/Firecrawl-class
  services; the one paid-service category that works here is an Indian *residential* proxy,
  which we already run. Real levers remain: proxy hardening, pacing, flipping
  `ANYROR_SELENIUM_FALLBACK` default to `false`, the Cloud Run asia-south1 http_fetch probe.
- Follow-up: **"Kitesurf + our residential proxy" also ruled out.** (1) No plumbing —
  Browser Run has no documented custom-egress/upstream-proxy support and community reports
  say `proxyServer` fails in Workers (`ERR_PROXY_CONNECTION_FAILED`); (2) even with plumbing,
  the IP is only half the block — Selenium drew an Attack ID from a *fresh working* IP
  (2026-07-31), and Kitesurf's docs say it cannot negotiate bot-challenge handshakes with
  real TLS fingerprints nor hold persistent-state sessions (the ASP.NET cookie+VIEWSTATE walk
  is exactly that); (3) experimenting would risk burning the single sticky residential exit,
  the one asset that works, and ship its credentials to a third party. The sound version of
  the idea is *our http_fetch + `ANYROR_PROXY` hosted anywhere durable* (Cloud Run probe /
  cheap VPS) — the proxy makes the host IP irrelevant; no browser needed.
- Follow-up 2 — analysed how Landeed-type competitors likely operate (no internals public;
  inference from constraints). Their "2-second" results imply a **pre-crawled record
  database**, not live scraping per query; per-portal protocol drivers (their http_fetch
  equivalents); Indian residential/mobile egress pools; cheap captcha OCR; **official B2B
  channels where states offer them**; human runners for offline docs. Three leads worth
  Anshul's consideration: (1) **pre-crawl/warm the cache** for known working villages during
  idle time instead of on-demand bursts; (2) investigate whether Gujarat offers any
  sanctioned B2B/bulk channel for RoR data; (3) **make-vs-buy hedge**: Landeed sells a
  Document Fetch API — our differentiation is TSR extraction + lawyer conventions, not the
  fetch, so buying the AnyRoR PDF from an aggregator and keeping our generation pipeline is
  a rational fallback if WAF cat-and-mouse keeps burning time.
- Follow-up 3 — **Firecrawl MCP added to project config and tested** (`claude mcp add`; tools
  load next session). Unauthenticated tier works (Search/Scrape/Parse, usage-limited; test
  scrape OK) but **cannot reach AnyRoR**: basic proxy → "all scraping engines failed";
  stealth + `location:{country:"IN"}` → `ERR_TUNNEL_CONNECTION_FAILED` twice (plus one 3-min
  hang). Joins Kitesurf in the ruled-out column for AnyRoR; useful for research scraping only.
- Follow-up 4 — two-agent research on **buying the data instead of scraping** (API Setu vs
  private vendors), per Rishabh:
  - **API Setu CANNOT replace AnyRoR for third-party title search.** All 149 Gujarat
    publishers enumerated: the only land-records API is the Settlement Commissioner's urban
    "Property Certificate" (city-survey card, `prcer`) — no VF7/12 / rural RoR publisher
    exists (0 hits for anyror/satbara/bhulekh). State land-record APIs there are DigiLocker
    *consent-based verification* endpoints (consent artifact needs the HOLDER's id/mobile/
    email; Requester ToU demands informed owner consent) plus a mandatory publisher
    authorisation letter — structurally unusable for due diligence on land we don't own.
    Registration is free though; worth an account for (a) the urban `prcer` complement in
    owner-cooperating deals, (b) monitoring: **J&K publishes a true parcel-lookup API via
    UMANG** (village+khasra → jamabandi, API-key only) — the channel exists; watch the
    directory (`directory.apisetu.gov.in` backend `/api/list` is queryable) for a Gujarat
    equivalent.
  - **Private vendors: Landeed is the standout** — only vendor verified to procure Gujarat
    7/12, 8A, **and 6A Ferfar + Old Ferfar (full mutation entries)**; YC-backed; API is
    sales-gated (customers@landeed.com) but the consumer app is a zero-commitment way to
    validate document quality against banked ground truth (e.g. Bodkee 44) first.
    Surepass has a Gujarat-specific endpoint (easy sandbox) but likely owner-fields-only;
    Meon returns an owner-verification stub; Terrastack sells bi-annual RoR snapshots
    (no mutation text, ~6-months stale) — complementary siting/screening at best.
  - **Recommendation put to Anshul: private vendor (Landeed) is the realistic buy path;
    API Setu account is free and worth having but does not feed the TSR pipeline.**
- Follow-up 5 — dug into **RBIH ULI's Land Records Service** (docs.rbihub.in, via the now-live
  Firecrawl tools; Rishabh linked the required-documents page). **LRS covers Gujarat** (12
  states) with exactly the right API shape: POST state/district/village/identifier → poll →
  normalised owners, parcel (ULPIN/khasra), area, crop, and `risk_legal` (is_mortgaged +
  mortgage_details), 2–8s typical. **Two blockers:** (1) it is lender-only infrastructure —
  "Lender service integration", lender-onboarding@rbihub.in, MSA to go live, sample client id
  `lender-bank-001`; no path shown for non-lender data consumers, and the security package
  (CERT-IN-empanelled VAPT <6mo with all criticals closed + anti-malware evidence + network
  architecture diagram, per the page Rishabh linked) is the *post-eligibility* step, not the
  gate. (2) Even with access, LRS returns **current-state summary, not the VF6 mutation
  chain** — it could not build a TSR's 30-year chain; at best a cross-check for current
  owner + subsisting mortgages (directly relevant to the single-`lender`-field
  false-positive bug). **Key signal though: Gujarat revenue's backend demonstrably has a
  live machine rail** — the thing API Setu lacks — it's just only exposed to RBI-regulated
  lenders today. Doesn't change the recommendation (Landeed buy path); worth watching for
  the same rail surfacing via API Setu/Entity Locker.
- Follow-up 6 — **API Setu consumer registration STARTED** (same day, under Navspark
  Renewable Development Pvt Ltd, Rajasthan/Maharashtra solar + PM-KUSUM use case — not the
  Gujarat TSR entity/pipeline). Reviewed the use-case text: rescoped the consent clause to
  explicitly cover the RoR fetches with the landowner framed as a willing counterparty to
  the lease/sale (pre-empts the third-party-due-diligence objection), added volume/retention/
  purpose-limitation commitments per the DigiLocker Requester ToU. Advised supporting docs
  (CoI + company PAN + signed letterhead cover letter) and starting the per-publisher
  authorisation-letter requests early — that's the slow gate at the subscription step.
  Reminder recorded: Maharashtra `ror1b` needs the owner-obtained BarcodeNo; no Gujarat
  rural RoR exists on API Setu, so this account does not feed the Gujarat TSR pipeline.
- Follow-up 7 — **ULI onboarding route for us EXISTS: the DSP (Data Service Provider) role.**
  Rishabh wants to register (we're empanelled with banks; our DD reports go to RE IPPs'
  lenders). Corrected earlier "lender-only" finding: docs.rbihub.in home + onboarding pages
  show ULI onboards **lenders AND DSPs** ("offer data on-demand on potential borrowers to
  lenders"). Route: (1) **Fintech Repository registration** (free, voluntary, 5–7 day human
  review; needs MCA-exact legal name + CIN/LLPIN, working website consistent with the
  declared category, official-domain email — personal gmail is an explicit rejection
  ground). FR category should be **fintech/techfin company**, NOT "ecosystem enabler"
  (that's incubators/consultants; category mismatch = ineligibility ground #6). FR alone
  grants no DPI access. (2) **ULI DSP application** (separate, ~1–2 week review, then
  production keys). DSP KYC framework: 1-yr vintage, **3+ RE relationships + top-5 list +
  recommendation letters from 2 REs** (our empanelments are exactly this), lending-relevance
  of data services, DPDP consent journeys, litigation disclosure; documents incl. CoI/PAN/
  GST, **ISO 27001 cert, VAPT <6mo, BCP <12mo, DR drill report, data privacy policy,
  CISO/IT-head certificate** — the security/compliance stack is the real gap for a firm our
  size. Note: DSP = *supplying* our reports through ULI (distribution to every lender on the
  platform); consuming LRS is not automatic — raise it with the RBIH platform team during
  onboarding. Entity choice matters (one FR account per legal entity; name/website/email
  domain consistency is checked): register whichever entity actually issues the DD reports.

### 2026-08-24 — Proxy path re-verified end-to-end; credentials finally persisted to disk

- Anshul asked whether the AnyRoR issue is fixed and for a live test scrape, and challenged
  whether past sessions were at fault for "not going to the VPS". **Journal check: there is
  no VPS** — 2026-08-10 already confirmed it (no ssh config, Oracle Mumbai still unbuilt) and
  the paid *residential proxy* only arrived 2026-08-21, i.e. after the two burned batches.
  The 08-10 burn was genuinely our fault (4s spacing vs the journal's own 60s rule); 07-28
  predates the lesson; 08-21 was correctly paced and the WAF simply bit at 3 sessions/6 min.
- **Root cause of the "proxy keeps going unused" feeling: it was never stored anywhere.**
  It lived only in chat + the memory file, so every session had to re-ask. Recovered the
  credential from an old session transcript, confirmed it matches memory byte-for-byte, and
  with Anshul's explicit permission wrote it to **`.env.local` (git-ignored)** — deliberately
  NOT `.env`, which is git-tracked and already leaks a `GEMINI_API_KEY`.
- **Proxy is alive and unblocked**: same sticky exit `103.172.154.114` (Surat). Landing page
  36,115 bytes with **34 populated districts** = the known-good signature (WAF page ≈44KB /
  Attack ID). Fetched **Bodkee/Talaja/Bhavnagar survey 44** in **83s**, single attempt, no
  retry: 16-page PDF, 15,489 chars of clean Gujarati text, correct UPIN.
- **Two proxy gotchas, both now in memory:** (1) only gateway **port 443** authenticates —
  8080 and 12321 are open but return `407`, which reads like a dead subscription and isn't;
  (2) the **HTTPS CONNECT tunnel cold-starts >10s** then settles at ~2s, so the module's 6s
  `ANYROR_CONNECT_TIMEOUT` was failing whole attempts. Fixed: the default is now **30s
  whenever `ANYROR_PROXY` is set**, 6s otherwise (the NAT64 fast-fail case still holds).
- **New bug surfaced (not fixed):** `fetch_record_pdf` cannot resolve an **ASCII district
  name** — `ddlDistrict` carries Gujarati only and, unlike taluka/village, has no ASCII
  fallback, so "Bhavnagar" dies with "district not found". Pass code `14` or `ભાવનગર`.
  Production is unaffected (the scraper passes translated Gujarati), but it is a trap for
  any direct caller and the docstring claims ASCII works.
- **Fixed all three, TDD (tests first, watched them fail, then implemented):** 13 new tests
  in `tests/test_http_fetch.py` (28 in that file, **438 in the suite, all passing**).
  1. **Nested paiki generalised to N levels** — regex is now
     `^(\d+)((?:\s*/?\s*p(?:k)?\s*\d+)+)$`, and candidates are built by applying one
     separator across every level. Verified it emits the exact live spellings
     `1300/p૧/p૧`, `1300/p૧/p૨`, `1300/p૨`; the single-level cases (`24p૧`, `48/p૪`) have a
     regression guard. Spelled-out forms (` પૈકી `) stay one-level-only.
  2. **District resolution extracted to `_resolve_district(dopts, district)`** and given an
     ASCII fallback via `translate_to_gujarati(..., context='district')`. Accepts code,
     Gujarati, and ASCII (case-insensitive); returns None for unknown, and the blank
     "Select" option can no longer be chosen (the old `wanted in text` test matched the
     empty string against every option).
  3. **`_default_connect_timeout(env)`** — 30s when `ANYROR_PROXY` is set, 6s direct, and an
     explicit `ANYROR_CONNECT_TIMEOUT` always wins.
- Writing the tests exposed a fragility worth keeping in mind: `_resolve_district` reached for
  `self.log`, which does not exist on the `__new__`-constructed fixture the test file uses to
  avoid a Gemini client. Now falls back to the module logger.
- Committed to `feat/old-entry-chain-phase0` → **PR #10**. Deliberately left OUT of the commit:
  `.env` (tracked + carries secrets) and `anyror_hierarchy.json` (auto-learned spelling
  variations from earlier sessions, unrelated to this change).
- **MERGED TO MAIN (per Anshul's call).** `anyror/http_fetch.py` had never existed on `main` —
  the entire browser-free fetch sat unmerged in PR #9 since 2026-07-22, with every later
  scraper fix stacked on top of it. PR #10's base was **`feat/anyror-http-fetch-default`**,
  not main, which is also why its CI never fired (the workflow only triggers on PRs *into*
  main). Since #9's branch was fully contained in phase0, the fix was one PR, not two:
  merged `origin/main` into the branch (1 commit behind — the squashed "Bodki" naming fix;
  auto-merged clean), re-ran the suite (**438 passed**), retargeted **PR #10 → main**, and
  merged. **GitHub auto-closed PR #9 as merged**, since its commits became reachable.
  `main` is now `91ae302`; post-merge CI on main **green**.
- **Retargeting a PR does not trigger CI** — `pull_request` fires on
  opened/synchronize/reopened, not `edited`. Had to `gh workflow run CI --ref <branch>` and
  match the run's `headSha` against the local HEAD to prove CI covered the exact merge commit.
  Worth remembering: "CI green" on a stacked PR can mean CI never ran at all.
- **THE "MERGE → CLOUD RUN AUTO-DEPLOY" ASSUMPTION IS FALSE — nothing has deployed since
  2026-04-10.** `/health` was 503 right after the merge, which looked like the merge had
  broken the deploy (main had not moved since 2026-07-28, so 31 commits landed at once).
  It had not. Evidence: **the most recent Cloud Build is 2026-04-10**, and the serving
  revision is **`agent-gujarat-tsr-00150-gzz`, deployed 2026-04-10** — four months stale.
  The merge triggered **no build at all**, so it cannot have caused the 503, which is a
  long-standing broken/stale revision. Also consistent: the merge changed **no deploy inputs**
  (`requirements.txt`, `Dockerfile`, `cloudbuild.yaml` are all untouched), and the merged code
  imports cleanly in a stripped environment (`api.server` boots with only `GEMINI_API_KEY` set).
  **Two triggers on `^main$` exist and are not marked disabled, yet neither fired — the
  GitHub→Cloud Build connection is the thing to fix.** Until then, every "merge to main and it
  auto-deploys" expectation in this repo (and in memory `feedback-cicd-workflow`) is wrong.
- **The gcloud permission blocker was an ACCOUNT problem, not a project problem** — a false
  lead carried since 2026-07-22 ("gcloud scoped to the wrong project"). The project is right:
  `neon-alcove-479309-q3` **is** project number `642363716512`, matching the Cloud Run URL.
  The active gcloud account is `rishabhucd@gmail.com`, which gets `PERMISSION_DENIED`;
  **`anshul@navspark.in` is already authenticated on this machine and can read builds, services,
  revisions, and triggers**. Use `--account=anshul@navspark.in --project=neon-alcove-479309-q3`.
- Note that even once deploys work, the cloud path still needs `EXTRACTION_BACKEND=gemini`
  (the `claude` CLI default is local-only) and still faces the GCP-IP WAF block on AnyRoR.

### 2026-08-21 (later) — Old-entry chain for Miyani 1300: Mittali already appended it; verified

- Task: add the pre-digital chain entries to the three 1300 TSRs from two handwritten photos
  (`~/Downloads/WhatsApp Image 2026-08-21 at 13.04.12/13.04.37.jpeg`) covering **old S.No. 431**
  (and 346/2P). Checked OneDrive first — **Mittali had already done all three** and uploaded
  `1300_p1_p1 / 1300_p1_p2 / 1300_p2 - complete.docx` (15:34–15:58). No agent edit needed.
- She prepended **7 old entries** — 260, 1396, 1901, 2130, 2461, 2875, 3159 — ahead of 3659.
  The blocks are **byte-identical across all three files** (per-entry md5 match), so she wrote
  them once and pasted. Chain length went 13→20 (p1p1), 11→18 (p1p2), 11→18 (p2).
- **Verified entry-by-entry against the photos: 6 of 7 are faithful**, including the details
  the extractor normally drops — death dates (Duda Rajshi 02/05/2007, Raja Rajshi 16/10/2008),
  full heir lists (6 and 7 names), "– Widow" on Rupiben, and every certification date.
- **Two things to check before this goes out:**
  1. **Entry number 260 vs 207.** AnyRoR's own old-entry index on the Village Form 7 she
     uploaded reads `નોંધ નંબરો: ૨૦૭,૧૩૯૬,૧૯૦૧,૨૧૩૦,૨૪૬૧,૨૮૭૫` + other-rights `૩૧૫૯` — i.e.
     **207**, where the note and all three TSRs say **260**. Every other number matches the
     index exactly. Unresolved: she replaced the Form 7 PDF with the finished DOCX, so the
     source is gone from OneDrive *and* her PC; can't re-read it.
  2. **Entry 2875 drops the area allocations.** The note gives Jeeva Duda 431p = 3-06-21 Hec
     and Natha + Naga 431p = 1-53-11 Hec; her text names the 10 relinquishers and the 3
     beneficiaries but omits the areas. Her own convention (18f352f) renders partition
     allocations as a nested table — inconsistent here.
- **Structural finding — the old-entry index is NOT in what we scrape.** `http_fetch` pulls
  `RECORD_TYPE_VALUE = "8"` ("Integrated Survey No Details"); the `જૂના સર્વે નંબર ને લગત
  નોંધ નંબરો` header block lives on **Village Form 7 (ગામ નમૂનો ૭)**, a different record type.
  Confirmed: all 3 of our scraped `Original_*.pdf` lack the line; her Form 7 print has it.
  **This is the missing input for the whole `feat/old-entry-chain-phase0` project** — fetching
  Form 7 would give the authoritative old-entry number list for free, turning the handwritten
  transcription into a verify-against-index step instead of a from-scratch one. Next action:
  probe `drpLandRecord` for the Form 7 option value.
- Also noted in her edits: `Jiva` → **`Jeeva`** throughout p1p1, and 4692/4834/4835/4841
  trimmed (khata numbers in parens and "(market value Rs. …)" removed) — same trimming
  convention seen in the Bodki batch.

### 2026-08-21 — Miyani (Porbandar) 1300 paiki batch: 1 of 3 delivered, IP burned on #2

- Task from a WhatsApp note: Porbandar / Porbandar / Miyani (`મીયાણી - 015`), surveys
  `1300/P1/P1`, `1300/P2`, `1300/P1/P2` — three NESTED-paiki surveys.
- **`_survey_candidate_texts` (`http_fetch.py:117`) does not handle nested paiki.** Its regex
  is `^(\d+)/?p(\d+)$` — single level only. So `1300/p1/p1` generated no correct candidate
  and the fetch failed. Live dropdown (1731 options) spells them
  **`1300/p૧/p૧`, `1300/p૧/p૨`, `1300/p૨`** — Latin base + Latin `p` + **Gujarati** paiki
  digits, which is exactly the pattern the single-level branch builds but the nested case
  never reaches. Passing the exact option text as `survey_number` works. **Candidate fix:
  generalise the paiki regex to N levels.**
- **Added `ANYROR_SELENIUM_FALLBACK` guard (`anyror/scraper.py`).** Default `true` (behaviour
  unchanged); set `false` to make `fetch_land_record` return an error instead of falling
  through to Selenium. Earned its keep immediately — the nested-paiki miss would otherwise
  have launched Selenium and drawn a WAF Attack ID. Recommend making `false` the default.
- **Probe technique worth reusing:** monkeypatch `hf._options` to capture the `ddlSurveyNo`
  list, then call `fetch_record_html` with a deliberately unmatchable survey and `attempts=1`.
  One walk, no captcha, no record generation — dumps all options for a village.
- **Survey 1 delivered**: `~/Downloads/TSR_Miyani_1300_2026-08-21/survey_1300p1p1/` — 11 entries,
  legacy layout (4 tables, 23×3 findings), 214s end-to-end on Opus 5 / high.
- **Run stopped after survey 2 returned a TLS reset** (`SSL: UNEXPECTED_EOF_WHILE_READING`) on
  the very first GET — WAF IP-block signature. Per standing rule, stopped rather than retried.
  Total AnyRoR sessions before the block: 1 failed match + 1 probe + 1 successful fetch = 3,
  paced 60s. **3 sessions in ~6 min was enough to trip it**, which is tighter than the pacing
  memory assumes — worth revisiting the 60s figure.
- **RESOLVED same session — Indian residential proxy defeats the WAF block.** Anshul supplied
  a residential proxy; egress verified as **103.172.154.114, Surat, Gujarat, AS149249 Ruchi
  Communication**. Added `ANYROR_PROXY` support to `http_fetch._session()` (AnyRoR traffic
  only; Gemini captcha calls still go direct; credentials read from env, never the repo).
  Surveys 2 and 3 then completed **first try, HTTP 200, ~210s each** on the same burned local
  machine. This is the first proxy that has worked — the 2026-07 failures were free
  *datacenter* proxies, which got the WAF page; a *residential* ISP IP passes.
  **Now a standing instruction: route every AnyRoR fetch through it, not just after a block.**
- **Proxy verification method matters:** a curl GET through a bad proxy returns a false 200.
  Test against AnyRoR itself — good page ≈36KB with 34 populated district options; WAF page
  ≈44KB with `selects=[]` / "Attack ID".
- **All 3 TSRs delivered** to `~/Downloads/TSR_Miyani_1300_2026-08-21/`
  (`survey_1300p1p1` 13 entry rows, `survey_1300p1p2` 11, `survey_1300p2` 11). All legacy
  layout (4 tables, 23×3 findings), correct per-survey ref lines. **All three report a
  subsisting charge** — 4888 for both 1300/p૧/* and 4907 for 1300/p૨ — which needs the usual
  human check against the known single-`lender`-field false-positive bug.
- **SECURITY (flagged, not actioned): `.env` is git-TRACKED** despite `.gitignore` line 23 —
  it was committed before the rule existed. A live `GEMINI_API_KEY=AIza…` is in committed
  history. Proxy credentials therefore kept OUT of `.env`. Needs key rotation + history
  purge; Anshul's call.
- **Cloud Run (`asia-south1`) is ALIVE again** — `/health` 200 (was 503 crash-on-boot in July).
  A `/process-record` test returned `Captcha could not be solved`, which is
  **`scraper.py:212` — the Selenium path**, so http_fetch failed there first for an unknown
  reason (that deploy predates the guard). NOT yet evidence that a Mumbai GCP IP can reach
  AnyRoR; needs Cloud Run logs to tell a WAF page from a dead `GEMINI_API_KEY`. **Open lead**
  — if http_fetch works from asia-south1, it solves the IP-burn problem permanently.

### 2026-08-12 (later) — Regenerated 150p1 from the demo pack; found the phantom-entry root cause

- Generated the TSR from `~/Downloads/demo/Gujarat/Trambo-150p1/AnyRoR_Trambo_150p1.pdf`
  (byte-identical to banked cache `726c6a0c…/original.pdf` — verified with `cmp`). No AnyRoR
  traffic. Delivered `~/Downloads/TSR_Kutch_Abdasa_Trambo_150p1_2026-08-12.docx`.
- **First run came out defective**: chain 125 / **160** / **223** / 721 / 905 / 983 — the two
  khata numbers promoted to entries and **243 (the 1968 sale, root of title) dropped**. Same
  failure this morning's note attributed to the stale June cache. Second run from the identical
  input was correct (125, 243, 721, 905, 983), so it is **intermittent, not fixed**.
- **Root cause is `_identify_entry_numbers_fast` (`unified_extractor.py:503`), not the model.**
  The hint it feeds the prompt for this record is `['125','૧૬૦','૨૨૩','721','905','983']` —
  poisoned and incomplete, for two independent reasons:
  1. `\d{3,4}` is Unicode-aware, so **Gujarati digits match**; ખાતા નંબર ૧૬૦/૨૨૩ become
     candidate entry numbers. The context filter only looks for ASCII `khata`/`survey`/…,
     which never appear in Gujarati text, so it never fires. Fix: `[0-9]{3,4}` / `re.ASCII`.
  2. The pattern **consumes** its surrounding separator, and `finditer` cannot overlap, so in
     the index run `125\n243\n721\n905\n983` every second number is skipped — 243 and 905
     are both lost (905 is recovered later from its narrative row; 243 has no narrative in the
     record, so it disappears). Fix: lookarounds `(?<![0-9])(\d{3,4})(?![0-9])`.
- Direct extractor called 3× on the same text returned the correct 5 entries each time, so the
  model usually overrides the bad hint — which is why this reads as flaky rather than broken.
  **Verify the chain against the record's Entry Details index on every run until this is fixed.**
- `demo/README.md` (the pack's, in `~/Downloads/demo`) lists Trambo as **Taluka Bhuj**; the
  record says **Abdasa**. Pack text needs correcting before the demo.

### 2026-08-12 — Picked a demo survey for tomorrow; found the cache was hiding a fixed bug

- Task: choose a khasra with full documents for a demo. Scored candidates with
  `scripts/eval_chain_vs_truth.py` (chain vs AnyRoR's authoritative Entry Details index)
  plus a table-level diff against the lawyer's delivered TSRs. Rebuilt the whole comparison
  from banked cache PDFs — **no AnyRoR traffic at all**, so zero WAF/pacing risk.
- **Bodki (Talaja, Bhavnagar) is the best-documented site** (Form 7, Form 12, EC Reports,
  delivered TSRs in Word+PDF; 7 surveys banked locally). But none of the 7 is demo-clean:
  44 / 44p1 / 45-4p2 emit a **false "charge subsisting"** (the known co-op-lender /
  single-`lender`-field bug); 56p1/56p2 claim "clear" where the lawyer wrote **not clear**;
  56p1 also has phantom 889 + 5 missing entries. Only 57p1/57p3 conclude correctly, and
  57p1 renders 7 of 12 entries as boilerplate.
- **User overrode the shortlist and picked Kutch/Abdasa/Trambo 150.** Two discoveries:
  1. The cached record labelled survey `150` is actually **૧૫૦/પૈકી ૧ (150p1)** — a live
     instance of `ISSUES.md` #1 (silent first-dropdown-option fallback). Lucky here, since
     150p1 is one of the three Trambo surveys with a delivered TSR; it could as easily have
     produced a confidently wrong report for a different survey. Worth fixing.
  2. **The 2026-06-09 cached TSR was bad — current code is not.** Cached run fabricated
     entries 105/160/223 (khata numbers lifted as entry numbers) and dropped **243**, the
     1968 sale that is the root of title. Regenerating from the same banked PDF with today's
     code gives **5/5 entries, 0 phantom, 0 missing** — exactly the lawyer's chain
     (125, 243, 721, 905, 983), with 721/905/983 narratives near-verbatim and the same
     "clear and marketable" conclusion. 150p1 has **no loan entries**, so the encumbrance
     bug cannot fire.
  - **Lesson: never judge extraction quality from the local cache.** TTL is ~never-expire,
    so a cached DOCX can predate months of fixes and silently misrepresent current quality.
    Regenerate with `skip_cache` before any eval or demo decision.
- `python -m tsr_generator` is **broken** — `tsr_generator/__main__.py` imports
  `tsr_generator.utils.logging_utils`, which does not exist. Used `generate_tsr_from_pdf` +
  `_build_request_metadata_for_client` directly instead (same path as 07-31).
- Built `~/Downloads/demo_trambo_150p1/` — a 20-page merged demo pack (source RoR →
  agent-generated TSR → lawyer-delivered TSR, with section dividers).

### 2026-08-10 — Visavada (Porbandar) surveys 61-64; format drift traced to a doc profile

- Anshul flagged that TSRs had been carrying "extra info" for ~15 days and supplied
  `~/Downloads/1772.docx` (Visavada survey 1772, delivered Dec 2025) as the target format,
  guessing Opus 5 was the cause. **It was not the model — it was template code.**
  `tsr_document.py` / `findings.py` branch on `land_details["tsr_profile"]`, default
  `final_sample_v1`, added 2026-07-28 in `18f352f`. The delivered format is the *legacy*
  branch. Diffs: intro gains "as per above subject reference"/"(Gujarat)"/trailing "-";
  recipient gains CIN + Kind Attn + Re: lines; findings 5/18 swap "point no. 3 of table
  no. 4" for a live REF field; tabs + curly apostrophes in headers. Fix was one metadata
  key, not a prompt change. Memory: `project-tsr-document-profile`.
- Added `tsr_profile` to the `request_metadata` whitelist in `tsr_generator_optimized.py`
  so the profile is selectable per request; **repo default is still `final_sample_v1`** —
  flipping it is an open decision for Anshul (legacy hardcodes the ABREL recipient and
  ignores `clients.json`, so it is not a free switch).
- Also patched the legacy area format to the delivered style
  (`0-52-72 Hectare i.e., (05272 Sq. mts)`, zero-padded, lowercase "mts").
- **Repeated the 2026-07-28 pacing mistake and lost the batch.** Fetch script used
  `time.sleep(4)` between records against the journal's own "use ~60s" lesson, and
  `fetch_record_html` defaults to `attempts=10`. Survey 61 landed 11:50; TLS reset by
  11:51; ~24 further requests fired into the block before I killed it. Signature was
  `SSLError(SSLEOFError)` = real WAF IP block, not the NAT64 timeout. Memory:
  `feedback-anyror-pacing-60s`.
- **Recovered without touching AnyRoR again:** Anshul hand-saved the four record pages
  from his browser as `.mht`. Chrome reads MHTML natively, so
  `--headless --print-to-pdf` on the `.mht` produced clean 9-12 page PDFs with an intact
  Gujarati text layer — a genuine WAF-free path for any record a human can load in a
  browser. Worth keeping in the toolkit.
- Confirmed there is **no VPS** (checked ssh config, repo, journal) — the Oracle Cloud
  Mumbai microservice is still an unbuilt "Next" item. Cloud Run is down *and* GCP-blocked;
  WARP egress is WAF-blocked; free proxies return the block page. Only a fresh Indian
  residential IP works. A paid Indian *residential* proxy is untested and plausible.
- Delivered `~/Downloads/{61,62,63,64}.docx`. Old-survey cross-check vs source: 109/2,
  109/3, 110, 113 — all correct. Survey 61's tenure came back as "Old, Agricultural" on a
  re-run (LLM variance; the `'old tenure' in nature` check fell through to the raw value),
  corrected to "Old Tenure / Agricultural Use" after verifying જુ ની શરત (જુ .શ) in the
  source PDF. **Extraction phrasing varies run-to-run — the tenure branch needs a
  normalizer, not an exact-substring match.**

### 2026-08-01 — Diffed Mittali's delivered Bodki TSRs against the generated Bhungar ones

- **Structure is identical** — 12 paragraphs, 4 tables, Table 2 boilerplate byte-identical,
  Table 4 23×3. A full diff of the findings tables (her 57p3 vs mine) returns **only rows 5
  and 18**. Ref line adapts correctly (`.../BOD/57p3` vs `.../BHU/57p3`).
- **Findings 5/18 phrasing depends on DEFECT TYPE, not on review status** (first guess was
  "she edits the pointer out" — wrong, `45-4p2` is complete and keeps it). Bank charge →
  "subject to bank charge." plainly; bespoke defect (uncertified entries, name mismatch) →
  "point no. N in table no. 3". She writes "point **no.** N", no trailing "above"; generator
  emits "point 8 and 9 in table no. 3 **above**" unconditionally. Captured in memory
  `project-tsr-drafting-findings-5-18` — **inferred from her files, not confirmed by her.**
- **Encumbrance audit of the 7 delivered Bodki TSRs: CLEAN.** Co-op releases matched fine
  there (57p1: release 535 cleared loans 326/360, actives 585/740/921; 56p2: release 1104
  cleared 326, actives 713/825; 57p3: 947/1063 with no release, both active). Nothing wrong
  reached the client — the item flagged for audit on 07-31 is closed.
- **Root cause of the 57p3 false encumbrance corrected by unit-testing
  `detect_active_encumbrances` directly.** My 07-31 claim that the "Bank"-only regex means
  co-op lenders "can never match" was WRONG — `_get_lender_from_entry` prefers the LLM's
  structured `lender` field and the regex is only a fallback. Operative defect is the
  **single `lender` field**: entry 760 names two institutions, only the first survives, so
  454 is never cleared (`760 = both names → active ['446']`; `760 = first only → active
  ['446','454']`, which is what reality produced). Entry 446 stays active under *every*
  scenario — S.B.S. (State Bank of Saurashtra, merged into SBI 2008) vs "State Bank of India,
  Agriculture Branch" is a semantic identity no string matcher reaches.
- Method note: the first synthetic repro was invalid — it used key `entry_type` when
  `_get_entry_type_str` reads `type`, so it found 0 loan entries and "passed" vacuously. The
  giveaway was in an INFO log line I had grepped away. Always assert the intermediate count.

### 2026-07-31 — Bhungar (Talaja, Bhavnagar) TSRs 57p1/57p3/56; NAT64 discovery; encumbrance bug

- New site **ભુંગર - 093 "Bhungar"**, the village adjacent to Bodki (094). Translator resolves
  the user's spelling "Bhunagar" → `ભુંગર - 093` unaided. Probe-before-batch again paid off:
  dumped all 329 survey options; `56` exists plain here (unlike Bodki, where only 56p1/56p2
  exist), plus `57p૧`/`57p૨`/`57p૩`. All 3 requested surveys delivered.
- **Selenium is the WAF *trigger*, not a victim.** Anshul asked to default to Selenium; tested
  it honestly on a fresh IP → the WAF block page ("Attack ID 20000009", `selects=[]`) on
  navigation #1, and that IP escalated to a full block in ~4 min. http_fetch had fetched a
  record cleanly on the same connection minutes earlier. Reverted; `.env` now carries a
  "do not set this to false" comment. Consider removing the Selenium fallback entirely — when
  http_fetch fails because the IP is blocked, the fallback fires a browser at the WAF and
  deepens the block.
- **The big one: many "WAF blocks" this session were actually IPv6/NAT64 routing.** The mobile
  hotspot flips, as its CGNAT address rotates, between (a) IPv6-only + NAT64/DNS64
  (`AAAA = 64:ff9b::67ea:a267`, the well-known prefix wrapping `103.234.162.103`) where IPv4
  is dead, and (b) IPv4-working / IPv6-dead. `curl` survives both via happy-eyeballs;
  `requests`/urllib3 does **not**. urllib3's `create_connection` *does* iterate all
  getaddrinfo results, but a **scalar** timeout is spent in full on the first dead address so
  it never reaches the second → 25-30s hangs misread as WAF blocks.
  **Fix = short CONNECT timeout, long read timeout** (`timeout=(6, 45)`), which falls through
  to whichever family is alive in *either* direction. Pinning a family is wrong — we proved
  both directions occur within one hour. Currently a scratchpad monkeypatch; belongs in
  `http_fetch.py`. Distinguish the signatures: TLS reset (exit 35) / "Web Page Blocked" +
  Attack ID = real WAF; connect timeout (exit 28) / errno 65 = probably this routing issue.
- **Encumbrance false positive in `findings.py` (unresolved, affects legal output).** 57p3
  reported "charge subsisting" citing entries 446+454, but entry 760 (2016) discharges *both*
  — "State Bank of India, Agriculture Branch, Talaja **and** Bodki Seva Sahkari Mandali Ltd."
  (446 is the same charge pre-merger: S.B.S. = State Bank of Saurashtra → SBI 2008, and
  "Krushi Vibhag" = "Agriculture Branch"). Two compounding defects: (1) `_extract_lender_name`
  regexes all require the literal word `Bank`, so a co-op society ("Bodki Seva Sahkari
  Mandali") yields `None` and can never match a release — `[A-Za-z\s]+` also can't match
  "S.B.S." because of the periods; (2) one `lender` field per entry, so a release naming
  **two** institutions can clear at most one loan. Direction of error is the dangerous one:
  a false encumbrance on clear land. **Flagged to Anshul; the 5 delivered Bodki reports may
  carry the same defect** (Bodki entry 539 was a bulk loan list, same no-"Bank" lender shape)
  — audit not yet run, awaiting his call.
- Process: generated 57p3/56 TSRs from banked PDFs via a scratchpad replica of
  `/process-record`'s post-scrape step (`_build_request_metadata_for_client` +
  `generate_tsr_from_pdf`) — `/generate-tsr` takes no `client_id` and would have reinstated
  the hardcoded ABREL defaults that `18f352f` suppressed. Scrape-then-extract-offline is the
  right sequencing: AnyRoR access is the scarce resource, extraction is local.
- Also confirmed: a uvicorn started before a template commit serves stale code (restarted it
  4 min shy of `87397a5`). `.env` is tracked in git with a live `GEMINI_API_KEY` — flagged.
- Delivered the 3 DOCX to OneDrive under `Bodki 4dec 2023/**Bhungar 31.07.2026**/` — a named
  subfolder, not loose, because Bodki and Bhungar both have surveys 57p1/57p3 and her
  delivered Bodki versions of exactly those sit in `TSR in word/`. Checked for `~$` Word lock
  files first (the 28-July overwrite lesson) and used `cp -n`.

### 2026-07-28 — Bodki (Talaja, Bhavnagar) TSR batch; scrape/extract decoupled

- Identified the "Bodki" site from OneDrive TSRs (`2023 GUJRAT aditya Birla/TSR of
  Bhavnagar -Solar/Bodki 4dec 2023/`): Village Bodki, Taluka Talaja, District Bhavnagar,
  client ABREL SPV 2. Cross-checked against `anyror_hierarchy.json` → `બોડકી - 094`.
- **Portal spells the village "Bodkee", the lawyer's TSRs spell it "Bodki".** Passing
  "Bodki" → HTTP 400 with a correct "did you mean: Bodkee" hint (deterministic matcher
  did its job — no silent wrong-village fetch). Candidate fix: add the spelling variant.
- **Probe-before-batch pattern (new, worth keeping):** dumped the live survey dropdown
  (664 options) via steps 1–4 of the postback walk — no captcha, no submit — before
  generating anything. Caught that requested survey `56` does **not** exist as a plain
  number (only `56p૧`/`56p૨`), and confirmed `44`, `44/p૧`, `45/૪p૨`, `57p૧`, `57p૩`.
  Cheap insurance against wrong-record TSRs; probe script kept in the session scratchpad.
- Confirmed `_survey_candidate_texts` would NOT have matched `45/4p2` (its paiki regex
  assumes a plain integer base, so `45/4` + `p2` falls through) — but http_fetch fails
  loudly with the option list rather than silently picking option 0, so it surfaced.
  The slash-insensitive fallback is what actually rescues this case.
- Per Anshul: **decoupled scraping from extraction** — scrape-only pass seeds the local
  cache under the same key `/process-record` computes (verified: survey 44 resolved to the
  identical key `3ab75d34…` from both paths), so the later TSR pass skips the WAF entirely.
- Cloud Run deployment still down: `/health` → **500** (was 503 on 2026-07-22). Local
  http_fetch is currently the only working path; it walked AnyRoR fine from this machine.
- **WAF IP-block hit mid-batch** (~11:11, after ~4 dropdown walks in 7 min): survey 44
  completed at 11:09, then every connection from 49.36.238.109 got TLS-reset (curl exit 35).
  Cloudflare is a **known dead end** here (journal 2026-07-22: WARP `104.28.x` is WAF-blocked;
  `warp-cli` not installed, and `cloudflared` is a tunnel client that can't change egress).
  Pacing lesson: 3s between records is too aggressive; use ~60s.
- **BIG FIND — `pypdf` mis-decodes Gujarati; it is NOT model-drop.** Chasing a "use
  screenshots instead" idea, rendered the survey-44 PDF to 200-DPI PNG and read it with
  Opus 5 vision. The vision read was *cleaner than the PDF text layer*, which led to
  measuring three extractors on the identical file (16 pages):
  | extractor | correct `ો` | decomposed `ાે` | mid-word gaps |
  |---|---|---|---|
  | **pypdf (in use)** | **0** | 227 | **587** |
  | PyMuPDF | 242 | 0 | 10 |
  | poppler `pdftotext` | 242 | 0 | 88 |
  pypdf drops conjuncts/reph outright (`જીલ્લો`→`જી ાે`, `દ્વારા`→` ારા`, `ગ્રામ્ય`→` ામ્ય`)
  and **corrupts holder names** (`હિતેષભાઈ`→`હતેષભાઈ`). poppler reads all of them correctly;
  PyMuPDF is close but doubles `ા` in ર-conjuncts. The PDF is fine — pypdf's char mapping isn't.
- Consequence: **every locally generated TSR was extracted from mangled text**, and the
  2026-05 "extraction gaps = model-drop" diagnosis is confounded. Any model/prompt eval
  predating this needs re-baselining. Memory `project_anyror_pdfs_are_text` corrected.
- Proposed fix (NOT yet applied, awaiting Anshul): swap `pypdf` → poppler `pdftotext` in
  `tsr_generator/utils/pdf_utils.py::_extract_text_cached`, pypdf as fallback, then
  regenerate survey 44 with `skip_cache=true`.
- Also found: `tsr_generator/__main__.py:28` passes `args.output_path` but argparse defines
  `output` → the CLI documented in CLAUDE.md crashes with `AttributeError` on every run,
  and it imports the original 3-call Gemini path, bypassing the Claude/Opus backend.
- **Fix landed on `main`:** `3563a28` (pdftotext → PyMuPDF → pypdf chain + 9 tests) and
  `302f6a6` (poppler-utils in `Dockerfile.optimized` — cloudbuild builds *that*, not
  `Dockerfile`, so the first commit alone would never have reached the deployed image).
  Merged into the working branch as `fd54ccb`. **Both still unpushed** (push → Cloud Run
  auto-deploy, wanted Anshul's go-ahead).
- **`main` is not a runnable configuration.** It lacks `http_fetch` (PR #9) *and* the
  multi-client cache (PR #8) — its cache looks for `tsr.docx`, not `docx_{client_id}.docx`.
  Switching the tree to main and running the API made it miss the cached PDF and fall back
  to Selenium → chromedriver → WAF 500. Also: main's 3 failing tests are already fixed on
  the PR branches (feature branch: **389 passed, 0 failed**). Argument for merging #8/#9.
- **Regenerated survey 44 off the cached PDF** (deleted only `docx_*.docx`, kept
  `original.pdf` → forces DOCX regen with no scrape; `skip_cache=true` would have been
  WRONG, it bypasses the PDF cache too and would have triggered a doomed scrape).
- **Old-vs-new TSR diff is MIXED, not a clean win** — 8 of 56 blocks differ. Better: entry
  539 now isolates the one relevant loan instead of dumping 19 unrelated farmers; entry 543
  numbering fixed. Worse: entry 89 became an empty stub (`Entry No. 89 Dated :`), entries
  1351/1352 **dropped the certificate dates**, 543/1142 dropped khata numbers in parens,
  and 1353 turned "affidavits before the Notary" (source: `નોટરી રૂબરૂના સોગંદનામા મુજબ`)
  into "their consent" — the OLD wording was the accurate one there.
  **Lesson: the fix corrects the INPUT (measured, certain); it does NOT follow that the
  OUTPUT improves.** A single before/after run changes two variables at once (input text +
  LLM sampling) and cannot separate them. Needs a controlled repeat-run comparison plus
  lawyer review. The dropped certificate dates / khata numbers look like a prompt gap
  independent of this fix.
- IP block never cleared: 12 checks over ~55 min, all TLS-reset. Stopped polling.
- **Afternoon: all 7 Bodki TSRs delivered to OneDrive**; Mittali reviewed and marked 5
  `- complete` (44, 44-p1, 45-4p2, 57p1, 57p3) and sent them to the client. 56p1/56p2
  await her review. Her PC reachable over SSH as host `mittali` (192.168.29.69).
- **Learnings encoded from her edits** (commit `18f352f`, 406 tests): INHERITANCE drops
  its supporting-documents closing sentence (PARTITION keeps its own); no heir ages or
  death-certificate numbers but keep the exact death date; `નિસંતાન` MUST survive as
  "(Childless)"; omnibus *correction orders* trim to the subject survey (but bulk *loan*
  lists keep every name — confirmed by her keeping entry 539's 19 names verbatim);
  "affidavits before the Notary" not "their consent"; release-certificate dates never
  stated in any phrasing; partition allocations render as a nested table; full month name
  in the Ref date.
- **Empty-client-field bug fixed across FOUR layers** (`core/clients.py`, `api/server.py`,
  `tsr_generator_optimized.py`, `tsr_document.py`): an explicitly empty field in
  clients.json was indistinguishable from a missing one, so hardcoded ABREL defaults were
  silently reinstated. NO client could suppress the CIN / Kind Attn / Re: lines. Not
  Bodki-specific — it would have put ABREL's CIN on every new client's report.
- **Measured: 49% of chain entries are index-only** (25 of 51 across the 7 reports) — they
  appear in AnyRoR's "Entry Details" index with no detail row, because they predate the
  digital record. Mittali hand-types these from the old scanned Village Form 7/12.
  Per Anshul (2026-07-28): this is by design, NOT a gap to close; do not chase it.
- **Cross-reference caveat:** findings 5/18 compute "point N in table no. 3" from the
  charge entries' chain positions — correct at generation time in all 7 files. It goes
  stale only when the lawyer INSERTS a chain row (she added entry 82 to 57p3, shifting
  the charges from positions 2-3 to 3-4). Not a generator bug; parked with her.
- **Process lessons:** (1) a running uvicorn serves STALE code — always restart after a
  prompt/template edit, this silently generated 56p1/56p2 with an outdated prompt;
  (2) never write to a OneDrive file without checking it is not open in Word — the batch
  uploader overwrote 57p1.docx while she had it open; a lock guard is now in place;
  (3) base64-over-SSH times out past ~300KB — use scp.

### 2026-07-22/23 — Browser-free AnyRoR fetch (WAF workaround) + made it the default

- Task: generate TSRs for Belda (Talaja, Bhavnagar) surveys `24/p1` + `48/p4` from a
  handwritten WhatsApp note. The local Selenium scraper was **WAF-blocked** the whole
  session (`ERR_CONNECTION_RESET`/`CLOSED`; the 44 KB `selects=[]` JS-challenge page).
- Ruled out every network angle: WARP/Cloudflare egress (`104.28.x`) is WAF-blocked;
  switching Wi-Fi/mobile didn't help (same office public IP / IPv6-broken Airtel);
  Abu's PC (192.168.29.58) shares the office IP **and** runs WARP → no help; the deployed
  Cloud Run scraper is **down** (503 crash-on-boot, likely a dead `GEMINI_API_KEY` secret;
  gcloud scoped to the wrong project so couldn't inspect).
- **Key discovery:** AnyRoR's WAF resets the *browser* but lets plain HTTP `requests`
  through. Built `anyror/http_fetch.py` — walks the ASP.NET cascading postbacks with
  `requests`, solves the inline base64 captcha via the Gemini `CaptchaSolver`, renders the
  record HTML → PDF with a **local** headless Chrome (local file only, never navigates to
  AnyRoR). Fetched both RoRs → PDFs → TSRs (Opus/high) end-to-end.
- **The bug that ate ~2 hours:** the captcha field is **`txt_captcha_1`** (underscore
  before the `1`), NOT the stale `CONFIG['CAPTCHA_INPUT_ID']` = `txt_captcha1`. Posting to
  the wrong name silently returns "Capcha is not matched" for *every* submit — proven not
  a model/OCR issue by reading captchas by eye and still getting rejected. Also learned the
  survey option format quirks (base ASCII + Gujarati paiki digit, `5`→`પ`, `/p` vs `p`
  inconsistent: `24p૧` vs `48/p૪`).
- Per Anshul's call, **wired http_fetch as the PRIMARY path** in
  `AnyRoRScraper.fetch_land_record()` (Selenium fallback, `ANYROR_HTTP_FETCH` toggle) —
  same dict/PDF contract so callers are unchanged. Added `tests/test_http_fetch.py` (14,
  incl. a regression guard for the captcha field name + the primary/fallback wiring); full
  suite **380 passed**. PR #9 (`feat/anyror-http-fetch-default`), **CI green**. Awaiting
  merge decision (merge → Cloud Run auto-deploy, but GCP IP is WAF-blocked so this helps
  local, not the remote).
- Memory saved: `project_anyror_http_fetch.md`.

---

### 2026-06-10 — CLAUDE.md architecture refresh (closes a bootstrap Next item)

- Updated Key Flows / extraction-modes / env-vars / translation sections to match the
  current pipeline: `EXTRACTION_BACKEND=claude` default (CLI, local-only, hang-prevention
  flags documented), `TRANSLATION_USE_LLM` + `GEMINI_THINKING_LEVEL` + `CLAUDE_EXTRACTION_MODEL`
  added, deterministic-first translation noted. Verified every default against code first.
- Decision: architecture lives in CLAUDE.md (single source of truth, auto-loaded each
  session), NOT duplicated in this journal — journal records changes/decisions only.
- Noticed while verifying (not yet acted on): `extract_all_structured` in
  `unified_extractor.py` (two-pass Gemini variant, ~line 982) has zero callers — dead
  experimental code, candidate for deletion. Dockerfile pins `GEMINI_MODEL_NAME=gemini-2.5-flash`
  (stale vs the `gemini-3.1-pro-preview` default) and does not set `EXTRACTION_BACKEND=gemini`,
  which a cloud/Docker deploy would need.

---

### 2026-06-10 — Journal system bootstrap + current-state snapshot

**Did:** Ported the journal system from `agent-raj-tsr` (same protocol, same structure). Added the Journal Protocol to `CLAUDE.md` so both devs (Anshul + Rishabh) and every Claude session follow it. Per Anshul's call, this entry is a snapshot of *where the project stands now* — past session history was deliberately not reconstructed.

**Current state (orientation for anyone picking this up):**

- **Extraction backend is now Claude CLI, not Gemini.** `EXTRACTION_BACKEND` defaults to `claude` (`tsr_generator/extractors/unified_extractor.py`): shells out to `claude -p` using the local subscription login — no API key, local-only, will NOT work on a headless cloud deploy. Model via `CLAUDE_EXTRACTION_MODEL` (default `sonnet`). Captcha solving + translation stay on Gemini. Rationale: 2026-06-02 model eval scored Opus/Sonnet ≈8.5 vs gemini-3-flash ≈7 on TSR extraction quality.
- **Translation is deterministic-first.** Village matching is exact + scoped lookup against `anyror_hierarchy.json`, always top-down (district → taluka → village); LLM fallback is opt-in via `TRANSLATION_USE_LLM` (default `false`). Includes gadh/garh equivalence and "did you mean" hints (`0d49ee8`, `7e9a5a4`).
- **Local cache ≈ never expires.** `LOCAL_CACHE_TTL_DAYS` defaults to 36500 — land records are immutable, generated TSRs are reused across sessions. `python scripts/tsr_ledger.py` regenerates `docs/tsr_ledger.md` (index of cached TSRs); diff-vs-handtyped-truth notes live in `docs/tsr_ledger_notes.json` and survive refreshes. Use `skip_cache=true` after changing extraction logic/model.
- **Known extraction quality gaps** (per-entry audit in `LAWYER_REVIEW_NOTES_2026_05_20.md`): INHERITANCE entries drop death date + heir relationships; DISTRIBUTION merges solo+joint ownership rows; surveys occasionally gain a spurious `/p` suffix. These are model-drop, not PDF/OCR problems (see Lessons).
- **Open bugs** (`ISSUES.md`): (1) scraper silently selects the first dropdown option when survey-number partial match fails (`anyror/form_filler.py` ~510-517) → can fetch a completely wrong record, worst failure mode in the repo; (2) translation dict mutation race on concurrent requests (`utils/json_translations.py`) → `dictionary changed size during iteration`.
- **Cloud deploy is blocked on infra, not code.** AnyRoR blocks Streamlit Cloud's GCP IP ranges (IPv4 timeouts + IPv6 errno 99). Fix is a scraper microservice on an Indian IP (e.g. Oracle Cloud Mumbai) — code-side retries won't help.
- **Repo hygiene:** `adk_agent/` at repo root is an untracked leftover (only `__pycache__`, sources deleted) — safe to ignore/delete. `CLAUDE.md`'s env-var section still describes Gemini-only extraction and predates `EXTRACTION_BACKEND` / `CLAUDE_EXTRACTION_MODEL` / `TRANSLATION_USE_LLM`.

**Next:**
- Fix `ISSUES.md` #1 (remove the silent dropdown fallback — fail loudly, log the available options, consider khata-aware selection) and #2 (lock around `_add_spelling_variation`).
- Close the lawyer-review extraction gaps (INHERITANCE death dates/relationships, DISTRIBUTION row merging, spurious `/p`) — likely prompt work now that extraction runs on Claude; add supporting-docs guidance to the prompt (model-eval follow-up).
- Stand up the Indian-IP scraper microservice so the Streamlit Cloud deploy works end-to-end.
- Refresh `CLAUDE.md`'s env-var/extraction sections for the Claude CLI backend.
- Schedule the monthly journal-compactification agent (not yet set up for this repo).

---

## Lessons Compendium

<!-- Compacted, still-load-bearing lessons. Normally promoted from session entries
     during monthly review; seeded at bootstrap with lessons accumulated before the
     journal existed (these previously lived only in Anshul's Claude memory). -->

- **AnyRoR has daily downtime 14:00–15:00 IST.** Scrape failures in that window are expected maintenance, not a bug. Retry after ~15:05 IST.
- **Run TSR generations sequentially, never in parallel.** Parallel `/process-record` calls conflict in the scraper (Selenium sessions); on `invalid session id`, retry the request. Holds even under time pressure.
- **Pass survey numbers as ASCII** (e.g. `"38/3"`), never Gujarati digits — the scraper maps to the Gujarati-digit dropdown internally (since `b1a459a`).
- **Translate top-down:** scope taluka by district and village by district+taluka. Flat village lookup picks the wrong village across districts; the deterministic matcher now enforces this.
- **"Khalsa" is a real Gujarat tenure classification**, not a village-name leak into `nature_of_land`. Don't whitelist tenure values.
- **AnyRoR PDFs carry a real digital text layer** (verified across the whole local cache). Extraction gaps are the model dropping data, not OCR failure — don't reach for vision/HTR as the first lever. The handwritten ~10% is a separate image stream; frontier-vision + verification beats custom HTR there.
- **The Claude CLI backend must keep its hang-prevention flags.** `_invoke_claude_cli` passes `--strict-mcp-config` and `--settings` with `effortLevel:low`, `enabledPlugins:{}`, auto-memory/dream off. Without these a headless call inherits the interactive config and hangs >300s on a ~23KB prompt. If you touch the invocation, keep them.
- **Local vs cloud output can silently differ** when env vars, model names, or cache state diverge between environments — compare configs before debugging "regressions".
