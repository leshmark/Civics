# Civics

Indiana General Assembly reference plus national politics notes.

This is its own public repo ([github.com/leshmark/Civics](https://github.com/leshmark/Civics)), included in [leshmark/NOTES](https://github.com/leshmark/NOTES) as a git submodule at `Civics/`. `../prompt-library.md` links below resolve inside the NOTES checkout; standalone, the prompt library lives in the NOTES repo root.

- [Indiana 2027 Session.md](<Indiana 2027 Session.md>) — session facts, the published 2027 session calendar, bill statuses, and plain-language alternative titles/summaries for all 163 filed 2027 bills (114 Senate + 49 House, as of Dec 28, 2026; 40 of the Senate bills are placeholder "vehicle bills").
- [bill-texts/](bill-texts/) — cached full converted texts of those bills (SB0011–SB0132 and HB1011–HB1059, introduced version .1 only). Check here before re-fetching anything.
- [Indiana Laws Effective 2027.md](<Indiana Laws Effective 2027.md>) — every Indiana law with provisions that take effect in calendar 2027: the 20 acts of the 2026 session with deferred Jan 1 / Jul 1, 2027 dates (bail reform, straight-party voting, youth social-media rules, the DHS reorganization, "penny" phaseout…), four 2025 acts whose provisions flip in 2027, one-off dates and sunsets; each entry links to its IGA bill page and carries an alternative title and a Flag line written from the operative 2027 body text vs. the published digest (same convention as Indiana 2027 Session.md); compiled Dec 28, 2026 from the cached Acts PDF + Code HTML, with the gotchas for doing it right.
- [Indiana Flood Relief 2026.md](<Indiana Flood Relief 2026.md>) — government remedies (FEMA/SDRF/SBA/IRS) for the record August 2026 central-Indiana flooding; status as of Dec 18, 2026.
- [Congress 2027 Agenda.md](<Congress 2027 Agenda.md>) — the national House (Jeffries) and Senate (Schumer) opening agendas for the 120th Congress, as announced Dec 18, 2026, plus the 60-vote/veto hurdles.
- [BernieSanders-HowWeTakeOnTrumpIn2027.md](BernieSanders-HowWeTakeOnTrumpIn2027.md) — Bernie Sanders' Dec 18, 2026 speech on the 2027 fight: summary, 13 action items with why/how and supporting legislation, each cross-checked against the Schumer Senate agenda (see above), a tiered fact-check of the speech's claims with linked sources, and the full transcript.
- [Indiana Public Notices and Meetings.md](<Indiana Public Notices and Meetings.md>) — statutory compilation of required public notices, meetings, and comment periods (publication plumbing in IC 5-3-1/5-3-5, Open Door Law IC 5-14-1.5, APA rulemaking, budget/zoning/annexation/tax-sale notices), every cite verified against the 2026 Indiana Code, plus a schema for a notice-subscription database. Includes a "Cite traps" table of Indiana cites that handbooks still get wrong.
- [code-texts/](code-texts/) — **local cache, gitignored**: the iga.in.gov bulk HTML export of the full Indiana Code (2026) plus the Constitution/Noncode Statutes/Acts PDFs. Check here before fetching code text; re-download recipe in [`../prompt-library.md`](../prompt-library.md).
- [tools/](tools/) — `icextract.py` (pull a section's text / list a citation series) and `where.py` (find which sections contain a phrase) for querying `code-texts/`.

To fetch or summarize bills, use the "Summarize Indiana General Assembly bills" prompt in [`../prompt-library.md`](../prompt-library.md).
