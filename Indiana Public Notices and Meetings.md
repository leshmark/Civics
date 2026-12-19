# Indiana public notices, meetings & comment periods — statutory compilation

Goal: a working inventory of what Indiana Code requires be publicly noticed, posted, published, or opened for comment — as the seed for a **subscription database** that pushes notices/meetings to users by area.

Status: **verified Dec 19, 2026 against the Indiana General Assembly's 2026 Indiana Code bulk HTML export** (`Civics/code-texts/`, from `https://iga.in.gov/ic/2026/2026-Indiana-Code-html.zip` — recipe in `prompt-library.md`). Every cite below was read in that text today. Anything still marked ⚠️ is *not* verified from the code; treat it as a lead, not a business rule. The first draft of this note was written from memory and had a lot of wrong cites — see **"Cite traps"** before trusting any Indiana cite from any secondary source, including the older revision of this file.

---

## Read this first: the publication plumbing (IC 5-3-1 and IC 5-3-5)

Most local notice duties do **not** state their own timing — they say "notice shall be published under IC 5-3-1." So IC 5-3-1 is the master clock, and it also tells you *where* the notice will physically appear, which is what a scraper needs.

**IC 5-3-1-2 — publication timing table** (version effective until 7-1-2027; a new version is effective 7-1-2027):

| Event | Publication |
|---|---|
| Public hearing or meeting (any matter not listed below) — **(b)** | **1 time, ≥10 days before** |
| Election — **(c)** | 1 time, not later than 21 days before election day |
| Sale of bonds, notes, warrants — **(d)** | 2 times, ≥1 week apart; first ≥15 days before sale, second ≥3 days before |
| Receiving bids — **(e)** | 2 times, ≥1 week apart; second ≥7 days before bids received |
| Establishing a cumulative/sinking fund — **(f)** | 2 times, ≥1 week apart; second ≥3 days before the hearing |
| Submitting a cumulative/sinking-fund proposal to DLGF — **(g)** | 1 time, when DLGF directs |
| Publication of an ordinance — **(h)** | 1 time within 30 days after passage |
| Any notice required *after* the event — **(i)** | 1 time within 30 days after the event |
| IC 36-1-11-5(e), 36-7-14-22.6, 36-7-15.1-15.6 — **(j)** | 1 time ≤10 days after the determination and ≥10 days before offers are received; **may be published solely on the subdivision's official website** under IC 5-3-5 |
| No willing newspaper — **(k)** | Posting printed notices in **3 prominent places** in the subdivision suffices |
| Newspaper took the ad but dropped it — **(l)** | Cured by, within the same window, posting in 3 prominent places **or** on the subdivision website (easily accessible and identifiable) |
| Repeat publications — **(m)** | First publication in the newspaper(s); **all subsequent publications may be on the subdivision's official website** under IC 5-3-5 |

**Where the text actually lands:**
- **IC 5-3-1-1.5** — if a newspaper or "locality newspaper" has a website, a notice published in it **must also be posted on that website the same day**; the **State Board of Accounts sets a standard form** for those web postings; the paper **may not charge** for the web posting. → Per-newspaper legal-notice pages are a quasi-standardized feed; the SBOA standard form is the parsing target. (Effective 7-1-2027 the export carries a re-titled version, `5-3-1-1.5-b`, "Publication of notice in print edition, electronic edition, or on website.")
- **IC 5-3-1-4** — normally **two newspapers published in the political subdivision**; single-paper fallbacks for counties (b), cities/towns/school corporations (c), other units (d); multi-county subdivisions have their own ladder (e); (f) allows discretionary supplementary publication at public expense. **⚠️ This section is repealed effective 7-1-2027** — expect notice to consolidate onto fewer papers + websites.
- **IC 5-3-1-6** — state notices must also be available **electronically through the computer gateway administered by the office of technology** (IC 4-13.1-2-1).
- **IC 5-3-5-x** — publication on a **political subdivision's official website** in lieu of newspaper publication: notice must be **easily accessible and identifiable** and stay up **≥7 days after the last required posting date** (5-3-5-5); printed copies on request (5-3-5-6); proof of publication (5-3-5-7); responsible official (5-3-5-8); errors/omissions (5-3-5-9); "official website" defined at 5-3-5-2.
- Definitions that decide whether a notice is valid at all: **IC 5-3-1-0.1** "electronic edition", **-0.2** "locality newspaper", **-0.4** "newspaper", **-0.6** place of publication, **-0.7** "qualified publication"; **5-3-1-1.6** publication where the paper has a limited print edition.
- **IC 5-3-1-8** — cross-reference for utility (IURC) hearing notices.

**Design consequence:** three harvest surfaces, in priority order — (1) the state OTI gateway and the DLGF gateway (structured, statewide), (2) each agency's own website (increasingly the *legal* location of the notice), (3) newspaper legal-notice pages (still where first publications of most local hearings appear).

---

## Tier 1 — statewide, already centralized (build here first)

### 1. Legislative committee hearings (comment on bills)
| | |
|---|---|
| Rule | Hearing calendars are posted under chamber rules; the Open Door Law **expressly does not apply to the general assembly** (IC 5-14-1.5-5(g)) ✅ |
| Feed | IGA Public API `/{year}/calendars` and `/laws/{year}/committees/{name}/meetings` ✅ |

### 2. Executive-agency rulemaking (APA) — IC 4-22-2
| | |
|---|---|
| Proposed rule + first comment period | Notice published in the **Indiana Register**, containing the statement of authority, the regulatory analysis, and hearing information; the notice must be published **at least 30 days before** the public hearing under IC 4-22-2-26 — **IC 4-22-2-23** ✅ |
| Second comment period | Required when substantive comments are received (or the rule is more stringent/burdensome than federal law) — **IC 4-22-2-24**; the two comment periods run 30 days each ✅ |
| Public hearings | **IC 4-22-2-26**; remote/electronic hearing and public access to rules — **IC 4-22-2-17** ✅ |
| Docket / agency response | Rulemaking docket **IC 4-22-2-22.5**; the agency's published summary response to comments **IC 4-22-2-27.5** ✅ |
| Interim / provisional / readoption | Provisional and interim rules **IC 4-22-2-37.1 / -37.2**; automatic readoption cycle with its own comment windows **IC 4-22-2.6** (see -5 / -5-b) ✅ |
| ⚠️ Trap | **IC 4-22-2-5 and IC 4-22-2-7 are Repealed.** Old handbooks (and this note's first draft) cite them for the comment period and the "hearing on request" threshold. Current law: -23, -24, -26. |
| Feed | IGA Public API `/iar/registerDocs` (Indiana Register) ✅ — the single best statewide comment-period feed |

### 3. Utility regulation (IURC) — IC 8-1
| | |
|---|---|
| Commission hearings | Published notice **≥10 days** before the hearing, in **two newspapers of general circulation** in a county where affected patrons reside — **IC 8-1-1-8** ✅; the commission must provide **live transmission** of hearings — **IC 8-1-1-8.1** ✅ |
| Petitions / complaints against a utility | Notice of the filing by publication in a newspaper of general circulation in any county where the utility renders service — **IC 8-1-2-61** ✅ |
| Rate/valuation and related matters | Publication cadences including **once a week for three consecutive weeks** — **IC 8-1-2-84**; related notice sections **IC 8-1-2-89**, **IC 8-1-2.3-6**, **IC 8-1-2.5-6** ✅ (each located in the code text; read the individual section before encoding its cadence) |
| Cross-ref | **IC 5-3-1-8** (IURC hearing notices under the publication chapter) ✅ |
| Feed | `https://www.in.gov/iurc/` — plain HTML, 200 OK from this machine ✅ |

### 4. Environmental rulemaking (and permits) — IC 13-14-9, + IAC/federal
| | |
|---|---|
| Pre-rulemaking comment period | IDEM may open a **pre-proposal** comment period, noticed in the Indiana Register with all alternatives considered and their fiscal impact — **IC 13-14-9-3** ✅ |
| Extra notice content | Notice submitted to the publisher must, **in addition to IC 4-22-2-23 / -24**, summarize the agency's responses to earlier comments and identify every element more stringent or burdensome than federal law (with hazard, examples, fiscal impact, benefits) — **IC 13-14-9-4**; additional comment period **IC 13-14-9-4.5**; amended proposals **IC 13-14-9-11**; rejection + comment **IC 13-14-9-13** ✅ |
| Permits (air, NPDES/water, RCRA) | Notice/comment/hearing duties live mostly in **IAC (40 IAC, 315/326/327 IAC)** and federal procedure, not in the IC sections above — ⚠️ pin the individual cites before encoding them |
| ⚠️ Trap | **IC 5-10.5 is the pension chapter** — it does *not* authorize consolidated state/local permit hearings (my first draft said it did). Consolidated-hearing language appears instead at e.g. **IC 27-1-23-2** (condemnation) and **IC 34-26-5-14** |
| Feed | `idem.in.gov` → 301; **`https://www.in.gov/idem/` → 200** ✅ (~173 KB HTML, scrapable); Register notices via the API ✅ |

---

## Tier 2 — local government (the "your area" core; needs per-agency collection)

### 5. Open Door Law — every governing body of every public agency — **IC 5-14-1.5-1 … 5-14-1.5-8**
⚠️ **Renumbered.** The ODL is now Article 1, **chapter 1.5** of IC 5-14 (it was IC 5-14-1-1 … -10 in every handbook and in this note's first draft). Every old `5-14-1-n` cite is dead.

| | |
|---|---|
| Public notice of meetings, executive sessions, reschedules | **IC 5-14-1.5-5(a)**: date/time/place noticed **at least 48 hours in advance, excluding Saturdays, Sundays, and legal holidays**. No notice needed for a *reconvened* meeting if the reconvening was announced and minuted at the original meeting with no agenda change ✅ |
| How notice is given | **5-14-1.5-5(b)(1)** post a copy at the agency's principal office (or the meeting building); **(b)(2)** deliver notice to any news medium that files an **annual written request by December 31**, by mail, email, or fax as the body chooses ✅ |
| **Subscribe-by-right hook** | **5-14-1.5-5(b)(3)**: a political-subdivision governing body (those described in 5-14-1.5-2(a)(2), (4), (5)) **may adopt a policy** to notify *any person* who files an annual written request — by **email**, or by **publishing the notice on the agency's website ≥48 hours ahead**. A court may not void action for a good-faith failure under this subdivision. → the statutory model for exactly this product ✅ |
| State agency notices | A state agency (IC 4-13-1-1) must give **electronic access to meeting notices through the OTI computer gateway** (IC 4-13.1-2-1) — 5-14-1.5-5(b) ✅ |
| Regular meetings | Notice needed **only once a year** unless the date/time/place changes; executive sessions always need notice — **5-14-1.5-5(c)** ✅ |
| Emergencies | **5-14-1.5-5(d)**: for an emergency meeting (actual/threatened injury to person or property, or disruption of governmental activity) the timing rules are waived, but requesting news media get the same notice members got, and a copy is posted ✅ |
| Preemption | **5-14-1.5-5(e)**: this section does **not** apply where a statute/ordinance/rule requires notice **by publication** — so budget, zoning, annexation, tax-sale notices run on the IC 5-3-1 clock, not the 48-hour clock ✅ |
| Exclusions | DLGF, Board of Tax Review, bodies in continuous session (except statutory meetings); purely "administrative functions" of a county executive or town legislative body; **the general assembly** — 5-14-1.5-5(f)-(g) ✅ |
| Late start | Notice is defective if the body convenes so far from the noticed time that the public is misled or deprived of the chance to attend — 5-14-1.5-5(h) ✅ |
| Agenda & minutes | **IC 5-14-1.5-4** (agenda posting, memoranda, minutes open for public inspection) ✅ |
| Live video | **IC 5-14-1.5-2.9** (live transmission provisions) ✅ |
| Executive sessions | Only the enumerated subjects in **IC 5-14-1.5-6.1** ✅ |
| Oral public comment | **IC 5-14-1.5-3.2**: school boards and charter-school boards **must allow oral public comment** on matters within their authority (P.L.124-2022) ✅ — the only place the code *requires* a comment slot for a local body |
| Practical note for the DB | Postings live on ~1,000+ separate agency websites; there is **no statewide meeting feed** for local bodies (only the state-agency gateway). That gap *is* the product ✅ |

### 6. Budget, max levy, and tax-rate hearings — IC 6-1.1-17 and -18 (all taxing units, including schools)
| | |
|---|---|
| ⚠️ Trap | **IC 6-1.1-3 is assessments/returns**, not budget hearings. Budget machinery is **IC 6-1.1-17** (budgets/levies/tax rates) and **IC 6-1.1-18** ✅ |
| **The gateway rule** | **IC 6-1.1-17-3**: the budget, the maximum levy, the tax rates, the hearing's date/time/place, and the final-adoption date/time/place must be submitted to the **DLGF computer gateway at least 10 days before the hearing**, and DLGF must make that information available to taxpayers **≥10 days before**, **searchable by taxpayer address** (mailed copies on request) ✅ |
| Consequence | This is the **one statutory, statewide, address-keyed feed of local hearings** — build the "your area" product on it first ✅ |
| Taxpayer-forced hearing | **IC 6-1.1-17-16.1**: **25 taxpayers** of the unit may demand a DLGF hearing by filing **before November 3**; DLGF gives **≥5 days** notice, published in **two newspapers** in the county; electronic hearings allowed ✅ |
| Hard ceiling | **IC 6-1.1-18-1**: a unit **cannot adopt** a budget/levy/tax rate exceeding the amounts it published — otherwise void ✅ → any published budget is a trustworthy alert payload |
| Feed idea | The cycle is statutory and predictable (budgets adopted by year-end), so the DB can pre-seed expected hearings and confirm against the gateway ✅ |

### 7. Zoning and subdivision — IC 36-7-4 (and IC 36-7-3 for plats/vacations)
| | |
|---|---|
| Rezoning / text-map amendment hearing | **IC 36-7-4-604**: public hearing before certification; notice by **publication under IC 5-3-1** (→ once, ≥10 days) **plus** "due notice" to interested persons **≥10 days** before the hearing; for parcels across a county line, notice extends to owners of adjoining property within **⅛ mile** (two ownerships deep) ✅ |
| Board of zoning appeals | **IC 36-7-4-920**: notice by publication **under IC 5-3-1-2 and -4** (a version effective 7-1-2027 amends this) **plus due notice ≥10 days** before the hearing; applicant may bear the cost ✅ |
| Plat / subdivision replat hearing | **IC 36-7-4-706**: publication under IC 5-3-1 + due notice **≥10 days** ✅ |
| Combined hearings | **IC 36-7-4-403.5** — procedure for holding required hearings together (one notice, multiple purposes) ✅ |
| Development-plan commitment notice | **IC 36-7-4-1015**: notice to owners within **300 feet** ✅ (this is the real "300 ft" rule; my first draft attached it to rezoning) |
| Challenging a BZA decision | **IC 36-7-4-918.1** (judicial review of BZA orders/decisions) ✅; ⚠️ confirm the filing window in the section text before encoding it |
| Feed idea | Highest-value local category (rezonings). Notices appear on plan-commission/BZA pages **and** in the county paper's legal-notice page as a first publication ✅ |

### 8. Annexation and boundary changes — **IC 36-4-3**
⚠️ **IC 36-4-5 is the mayor-council form of government chapter**, not annexation.

| | |
|---|---|
| Hearing | **IC 36-4-3-2.1**: hearing no earlier than **60 days** after the ordinance's introduction; published notice **≥60 days** before the hearing (shorter where all owners consent) ✅ |
| Mailed notice | **IC 36-4-3-2.2**: certified mail to owners of record in the territory **≥60 days** before the hearing ✅ |
| Effect | **IC 36-4-3-7**: the ordinance is published under IC 5-3-1 and takes effect **no sooner than 90 days** after publication ✅ |
| Remonstrances | **IC 36-4-3-11, -11.1, -11.2, -11.3** (signature thresholds; remonstrances that force a trial-court hearing) ✅ |
| Appeals | **IC 36-4-3-15.5** ✅ |

### 9. Tax sales (delinquent property) — **IC 6-1.1-24**
⚠️ **IC 6-1.1-27 is treasurer settlement**, not tax sales.

| | |
|---|---|
| Notice contents | **IC 6-1.1-24-2** ✅ |
| Posting + publication | **IC 6-1.1-24-3**: list **posted at the county courthouse ≥21 days** before the earliest judgment-application date; **published once a week for three consecutive weeks** before that date; **certified mail ≥21 days** to mortgagees/interest holders who request annually; county-**website listing** options for properties carried over from prior years ✅ (a version effective 7-1-2027 amends this section) |
| Feed idea | A predictable annual pipeline with parcel identifiers → a "properties at risk near you" alert; the parcel list is already tabular ✅ |

### 10. Redevelopment, TIF, remonstrance roads — IC 36-7
| | |
|---|---|
| Redevelopment area plan | Hearing required — **IC 36-7-22** (hearing at **36-7-22-6**) ✅; ⚠️ **IC 36-7-11 is historic preservation districts**, not redevelopment |
| TIF | **IC 36-7-13, 36-7-26, 36-7-32** ✅ |
| Road work remonstrances / appeals | **IC 36-7-30** and **IC 36-7-30.5** (remonstrance appeals heard within 30 days; see 36-7-30-14 and 36-7-30.5-19) ✅ |
| ⚠️ | **IC 36-1-12.5** (cited in the first draft for bonds) is energy-savings performance contracts ✅ |

### 11. Roads, vacations — ⚠️ still unpinned
County road opening/closing petitions and street/alley vacations: candidate sections **IC 36-7-3-12** and **IC 36-7-4-711**, plus IC 36-2-x for county roads — ⚠️ not yet read end-to-end; publication almost certainly runs on IC 5-3-1-2(b) (once, ≥10 days).

### 12. Elections-adjacent notices — IC 3
| | |
|---|---|
| Polling place changes | **IC 3-11-8-3.2**: notice in the prescribed manner; a polling place **may not be changed within 2 days of an election** ✅ |
| Voter notification of boundary/polling-place change | **IC 3-7-38.2-2** ✅ |
| Election notices generally | Publication timing comes from **IC 5-3-1-2(c)** (≥21 days before election day) ✅ |

### 13. School corporations
Budget hearings run through **IC 6-1.1-17 / -18** like every other taxing unit ✅; school boards additionally owe **oral public comment** under **IC 5-14-1.5-3.2** ✅. District reorganization/annexation tracks ⚠️ (IC 20-20-x not yet read).

---

## Deadlines and objection windows worth their own DB fields
- **APRA** — **IC 5-14-3-9** (not -3-3): a "denial" occurs immediately when the responsible person refuses in person/by phone, or **24 hours** after *any employee* refuses; for requests by **mail, fax, or electronic portal, no denial occurs until 7 days** have run from receipt (5-14-3-9(b)-(c)). A written denial must name the specific exemptions and the denying official (d). Remedy: action to compel in circuit/superior court, **de novo review with the burden on the agency** (e)-(f); attorney's fees to a substantially prevailing plaintiff **only if the public access counselor was consulted first**, except law-enforcement recordings (i), (k); hearings are expedited (l) ✅. → Use APRA to *pull* agendas/minutes that agencies don't post.
- **Rulemaking comment windows** — two 30-day periods (IC 4-22-2-23, -24) ✅
- **Annexation remonstrances** — IC 36-4-3-11 series ✅; **appeals** IC 36-4-3-15.5 ✅
- **Road-work remonstrances/appeals** — IC 36-7-30, 36-7-30.5 ✅
- **BZA decisions** — IC 36-7-4-918.1 ✅ (window ⚠️)
- **General "30-day certiorari" for local final orders:** ⚠️ **not found in the 2026 code** — IC 36-12-3 is the libraries chapter and the word "certiorari" appears nowhere in Title 36. Judicial review of quasi-legislative local action runs through the trial rules, and each category above has its own appeal cite. Don't encode a generic 30-day window.

## Cite traps (each of these was wrong in the first draft of this note)
| Commonly-cited | 2026 reality |
|---|---|
| IC 5-14-1-1 … -10 (Open Door Law) | Renumbered to **IC 5-14-1.5-1 … -8** |
| IC 4-22-2-5, -7 | **Repealed**; use **-23, -24, -26** |
| IC 6-1.1-3 (budget hearings) | Assessments/returns; budget = **IC 6-1.1-17, -18** |
| IC 6-1.1-27 (tax sales) | Treasurer settlement; tax sales = **IC 6-1.1-24** |
| IC 36-4-5 (annexation) | Mayor-council government; annexation = **IC 36-4-3** |
| IC 36-7-4-304 / -305 / -503 / -507 | Wrong series; real ones: **-604** (rezoning), **-920** (BZA), **-706** (plats), **-918.1** (review) |
| IC 5-3-1-6 (bond hearing) | It's the **state-notice electronic gateway**; bond *sale* notice is **IC 5-3-1-2(d)** |
| IC 8-1-2-5 (IURC notice) | Joint use; notice = **IC 8-1-1-8, 8-1-2-61, 8-1-2-84** |
| IC 5-10.5 (consolidated permit hearings) | Pensions |
| IC 36-7-11 (redevelopment) | Historic preservation |
| IC 36-1-12.5 (bonding) | Energy savings performance contracts |
| IC 5-14-3-3 (APRA response deadlines) | Deadlines are **IC 5-14-3-9** |
| IC 36-12-3 (appeals from local final orders) | Public libraries |

**Forward-dated changes already in the 2026 text** (the export carries both versions side by side): **IC 5-3-1-2** and **IC 5-3-1-1.5** have versions effective 7-1-2027; **IC 5-3-1-4** (two-newspaper rule) is **repealed 7-1-2027**; **IC 36-7-4-920** and **IC 6-1.1-24-3** have 7-1-2027 versions. Any scraper's notice-validity rules need an effective-date column.

## Data plumbing (verified Dec 19, 2026)
1. **Bulk Indiana Code text, no token** — `curl -A "<browser UA>" -o ... https://iga.in.gov/ic/<year>/<year>-Indiana-Code-html.zip`, extracted under `Civics/code-texts/<year>/`. One HTML file per title (`1.html` … `37.html`; Titles 5, 6, 36 are 9–15 MB each). Sections are `<div class="section" id="…">` with `ic_number` / `shortdescription` spans. Query with `/tmp/probe/icextract.py` (extract a section / `--list` a series) and `/tmp/probe/where.py` (find which sections contain a phrase). See `prompt-library.md`.
   - This is why the iga.in.gov HTML routes looked "blocked": they return a **691-byte SPA shell** to non-browser clients. It was never an IP block, and the static ZIP downloads fine from this machine.
   - Alongside the ZIP: `2026_Additional_Documents_PDF/` (Indiana Constitution, Noncode Statutes, Acts).
2. **IGA Public API** — free token by email to `apitoken.request@iga.in.gov` (name, company, address, phone, email); send it as **both** `x-api-key: <token>` and `User-Agent: iga-api-client-<token>`. Endpoints for current IC, IAC, the Indiana Register (`/iar/registerDocs`), and legislative calendars/committee meetings. Docs at `docs.api.iga.in.gov` render via `r.jina.ai`. The ZIP above makes the token unnecessary *for code text* — it's still needed for Register + calendars.
3. `www.in.gov/iurc/` — 200 OK, plain HTML, scrapable ✅; `www.in.gov/idem/` — 200 OK ✅ (`idem.in.gov` 301s there); `in.gov/inspec` — **404**, the old INSPEC hub is gone.
4. Dead ends, for the record: Justia (Cloudflare), Casetext (shut down), FindLaw (403/404), OneCLE (partial titles, no 5 or 36), archive.iga deep pages removed, Wayback's pre-2013 pages confirm only obsolete subsection numbering. Headless Chromium via Docker also renders the SPA but is slower than the ZIP and was abandoned.

## Suggested schema seeds (for the subscription DB)
- `notice_category` (enum): hearing-budget, hearing-zoning, hearing-bza, hearing-plat, hearing-annexation, notice-bond-sale, notice-bids, hearing-redevelopment, notice-tax-sale, hearing-utility, rulemaking-comment, rulemaking-hearing, meeting-regular, meeting-special, meeting-executive-session, election-notice, permit-notice-environmental
- Per notice store: statute cite, **effective-date version** (the 7-1-2027 problem), jurisdiction tier, first-publication date + required lead days, publication channel(s) — newspaper ×2 / newspaper website (IC 5-3-1-1.5) / 3 prominent places / official website ≥7 days / DLGF gateway / OTI gateway — comment window + method, **appeal window + cite**.
- `agency` registry (the hard 80%): county, city/town, school corporation, township, authority, board — with posting URL, official website, newspaper(s) of record per county, and whether it has adopted an **IC 5-14-1.5-5(b)(3)** notify-any-requester policy.
- Address-keyed join: the **DLGF gateway (IC 6-1.1-17-3)** is already searchable by taxpayer address, so a parcel/address registry is the natural spine.

## Prior compilations worth mining (not written by us)
- IGL / press-association **Open Door Law handbook** — ⚠️ will show the *old* IC 5-14-1-x numbering; re-map to 5-14-1.5-x
- **Indiana Association of REALTORS® / IARS** zoning-handbook materials (notice distances/windows)
- IGL local-government handbooks (budget hearing mechanics — expect the same renumbering traps)

## Still open
1. Environmental **permit** (non-rulemaking) notice cites — 40/315/326/327 IAC, plus federal public-notice duties.
2. Road opening/closing and street/alley vacation notice (IC 36-2-x, 36-7-3-12, 36-7-4-711).
3. School corporation reorganization/annexation notice tracks (IC 20-20-x).
4. Exact appeal windows inside IC 36-7-4-918.1 and IC 36-4-3-15.5 (sections located; day counts not yet read).
5. The 7-1-2027 versions of IC 5-3-1-2 / -1.5 / -4 (repeal) / 36-7-4-920 / 6-1.1-24-3 — diff them when the 2027 export exists.
