# Indiana Public Notices & Meetings — statutory compilation

Goal: a working inventory of what Indiana Code requires be publicly noticed, posted, published, or opened for comment — as the seed for a **subscription database** that pushes notices/meetings to users by area.

Status: compilation drafted Dec 19, 2026 from training knowledge, with every timing/subsection I could not re-verify flagged ⚠️ (the live code text was unreachable today — see "Data plumbing" for the route that fixes this, and "Verification queue" for the short list). Confidence legend: ✅ = structurally confident, safe to build on; ⚠️ = citation likely right, **verify exact deadline/subsection before encoding it as a business rule**.

---

## Tier 1 — Statewide, already centralized (build here first)

These already have a single machine-readable source, so they are the fastest win for a subscription product.

### 1. Legislative committee hearings (public comment on bills)
| | |
|---|---|
| Rule | House/Senate committees must post calendars of hearings; hearings on bills are public and open for oral testimony (chamber rules + ODL applies to committees in practice; ✅ for existence, ⚠️ for statutory cite — General Assembly business is largely governed by chamber rules, and IC 5-14 excludes the General Assembly itself) |
| Trigger | Every session: bill calendars, public hearing lists, "second reading" hearings |
| Feed | IGA Public API: `/{year}/calendars`, `/laws/{year}/committees/{name}/meetings` (see Data plumbing) ✅ |

### 2. Executive-agency rulemaking (APA) — IC 4-22
| | |
|---|---|
| Notice of proposed rule | Published in the **Indiana Administrative Register** + filed with the Division of the Public Commissioner; ⚠️ IC 4-22-2-5 |
| Public comment period | Minimum period after notice — ⚠️ 21 days commonly cited (IC 4-22-2-5); public **hearing required upon request** (by a threshold number of persons/interests — ⚠️ 25 persons, IC 4-22-2-7) |
| Emergency rules | Separate track, notice still required; ⚠️ chapter IC 4-22-3 |
| Fiscal note | Most rules require a fiscal note published with the notice (⚠️ IC 4-22-2-4) |
| Feed | IGA Public API: `/iar/registerDocs` gives the Register ✅ (existence verified in API spec Dec 19, 2026) |

### 3. Utility regulation (IURC) — IC 8-1, IC 8-1.5
| | |
|---|---|
| Rate changes / certificates / rule cases | Notice by publication and (rate cases) mailing to affected customers before rates take effect; ⚠️ IC 8-1-2-5, IC 8-1-3 (publication cadence "once a week for X weeks" — verify) |
| Intervention / comment | Parties + anyone may petition to intervene in contested cases (⚠️ IC 4-21.5-3-4); IURC also runs public-statement sessions on rule cases |
| Feed | `https://www.in.gov/iurc/` — plain HTML, 200 OK from this machine ✅; calendar/orders pages scrapable |

### 4. Environmental permits — IC 13 (+ IC 5-10.5 consolidated hearings)
| | |
|---|---|
| Air/water (NPDES)/RCRA permits | Public notice + comment, sometimes hearing, by IDEQ; ⚠️ IC 13 chapters vary (⚠️ IC 13-13-7 NPDES notices) |
| **Local consolidated hearings** | IC 5-10.5 lets a local unit consolidate state/local permit hearings into one noticed hearing — ⚠️ IC 5-10.5-1/-3 |
| Feed | IDEQ site slug not found on in.gov today (⚠️ `in.gov/ideq` 404s; find current slug via in.gov find-an-agency) |

---

## Tier 2 — Local government (the core of a "your area" product; needs per-agency scraping)

### 5. Open Door Law — every governing body of every public agency (IC 5-14, art. 1, ch. 1) ✅ chapter, ⚠️ subsections
The backbone of the whole product: city/town councils, county councils/commissioners, school boards, township trustees, boards of zoning appeals, plan commissions, library/parks boards, authority boards.
| | |
|---|---|
| Meetings open to public | Every meeting of a governing body (≥2 members taking final action) must be open ✅ |
| Regular-meeting notice | Post dates/times/places at the agency's principal office — ⚠️ commonly 48 hours, cite ~IC 5-14-1-3 |
| Special-meeting notice | Notice to news media "as far in advance as reasonably practicable" — ⚠️ cite ~IC 5-14-1-4 |
| Executive sessions | Only for enumerated subjects; require roll-call vote + posted notice listing subjects (48 hours?) — ⚠️ IC 5-14-1-4 |
| Enforcement | Advisory opinions + court; ODL handbook exists from IGL/press groups (see Prior compilations) |
| Practical note for the DB | Postings live on ~1,000+ separate websites (counties, cities, schools, authorities); many also push to Calendly/GovDelivery/granicus-style calendars. There is **no statewide meeting feed** — this is exactly the gap the subscription product fills. |

### 6. Budget & tax-rate public hearings — IC 6-1.1-3 (all taxing units incl. schools)
| | |
|---|---|
| Budget hearing | Each taxing unit holds a public budget hearing each fall (Oct–Dec) ✅ |
| Notice | Published/posted notice before the hearing — ⚠️ ≥10 days ahead, IC 6-1.1-3-7?; budget & estimated tax rate posted for public inspection |
| Higher-rate hearing | Extra hearing/publication if the proposed rate exceeds the ceiling (the "1%" rule) — ⚠️ IC 6-1.1-3-? |
| Feed idea | Calendar is predictable (statutory windows) → the DB can generate expected-hearing entries and confirm via agency sites |

### 7. Zoning & subdivision — IC 36-7-4 (zoning), IC 36-7-3 (subdivision)
| | |
|---|---|
| Text/map amendments | Public hearing required (⚠️ IC 36-7-4-301 to -304); newspaper notice ≥10 days before hearing (⚠️ IC 36-7-4-304(d)?) + mailed notice to adjoining owners (⚠️ 300 ft? — confirm distance and trigger) |
| Board of zoning appeals | Variance/special-exception hearings; published notice (⚠️ 10 days, IC 36-7-4-503?); appeal of BZA decision to court within ⚠️ 30 days (IC 36-7-4-507) |
| Subdivision plats | Plats of subdivision — mailed notice to owners within ⚠️ 1,000 ft? (IC 36-7-3-10); appeals ⚠️ IC 36-7-3-15 |
| Feed idea | Highest-value local category (homeowners care most about rezonings). Notices live on city plan-commission pages + the county's newspaper of record (paid legal notices — newspapers often have searchable archives). |

### 8. Annexation / boundary changes — IC 36-4-5
| | |
|---|---|
| Annexation by ordinance | Notice by publication + mailing to affected owners; protest petition window (⚠️ 60 days?) that can force an advisory referendum — ⚠️ IC 36-4-5-2/-3 |
| Feed idea | Also relevant: annexation agreements (IC 36-7-13.5?) ⚠️ |

### 9. Public debt / bonding — IC 5-3-1
| | |
|---|---|
| Bond issuance | Public hearing required before most bonded debt; published notice — ⚠️ cadence/days (IC 5-3-1-6?) |

### 10. Redevelopment / TIF — IC 36-7-11 (and related)
| | |
|---|---|
| Redevelopment area plan | Public hearing + plan on file; TIF ordinance/plan hearings — ⚠️ IC 36-7-11-32? |

### 11. Road openings, closings, vacations — IC 36-2 (county), municipal street vacation
| | |
|---|---|
| County road petition | Petition to open/close a road → notice by publication, viewing by commissioners (⚠️ IC 36-2-3/-4?) |
| Alley/street vacation | Municipal vacation ordinances with hearing/notice ⚠️ |

### 12. Tax sales (delinquent property) — IC 6-1.1-27
| | |
|---|---|
| Annual county tax sale | Parcel lists published (⚠️ once a week for three weeks? IC 6-1.1-27-?) and posted online; sale held at county seat — predictable yearly pipeline, great for a "properties at risk in your area" feed |

### 13. Elections-adjacent notices — IC 3
| | |
|---|---|
| Polling-place changes, precinct/redistricting hearings | County election board notices — ⚠️ IC 3-11-4?, IC 3-10-? |

### 14. School corporations — IC 20
| | |
|---|---|
| Budget hearing | Governed by IC 6-1.1-3 (same as other taxing units) ✅ |
| District annexation/transformation | Notice + hearing tracks — ⚠️ IC 20-20-2? |

---

## Comment mechanisms worth a distinct DB field (not meetings)
- Rulemaking comment period (IC 4-22-2) — written comment window ✅ (length ⚠️)
- IURC intervention/petitions (IC 4-21.5-3) ⚠️
- Budget-hearing protests (taxpayer protest to county council / tax board) ⚠️
- Annexation protest petitions (IC 36-4-5) ⚠️
- BZA / plan commission appeal windows (court certiorari ~30 days) ⚠️
- APRA requests (IC 5-14-3) — how the DB can *obtain* agendas/minutes when sites don't post them: agencies must respond within ⚠️ 24 hrs (readily available) / 7 days (search needed), IC 5-14-3-?

## Data plumbing (what I verified today, Dec 19, 2026)
1. **IGA Public API** — the key discovery. `docs.api.iga.in.gov` renders via `r.jina.ai` (the iga.in.gov site itself returns a 691-byte SPA shell to every direct request from this machine, incl. its own sitemap/JS; Jina renders the *docs* site fine).
   - **Free API token by email**: `apitoken.request@iga.in.gov` with name, (company), address, phone, email. Send as `x-api-key: <token>` **and** `User-Agent: iga-api-client-<token>`.
   - Endpoints confirmed present in the published OpenAPI (`/laws/ic/titles/{n}/articles/{n}/chapters/{n}` full **Indiana Code** text; `/laws/iac/...` full **IAC**; `/iar/registerDocs` **Indiana Administrative Register**; `/{year}/calendars` + `/laws/{year}/committees/{name}/meetings` **legislative hearings**; acts, public laws, journals).
   - The sample token in the docs is stale (403) — request a real one; that single step unlocks code text, Register parsing, and hearing calendars.
2. `in.gov/inspec` is **404** — the old INSPEC hub is gone; Register access appears to live behind the API `/iar/registerDocs` path ✅.
3. `www.in.gov/iurc/` — plain HTML, accessible from this machine ✅ (116 KB page, scrapable).
4. Dead ends for code text (all tested today): Justia (Cloudflare), Casetext (shut down), FindLaw (403/404), OneCLE (only partial titles, no 5/36), archive.iga deep pages removed, Wayback hit an Internet Archive outage mid-session (retry — its pre-2013 static IC pages confirm old subsection numbers, not current).

## Suggested schema seeds (for the subscription DB)
- `notice_category` (enum): hearing-budget, hearing-zoning, hearing-bza, hearing-annexation, hearing-bond, hearing-redevelopment, hearing-utility, rulemaking-comment, rulemaking-hearing, meeting-regular, meeting-special, meeting-executive-session, tax-sale-notice, election-notice, permit-notice-environmental
- Per category store: statute cite, jurisdiction tier (state/local/school/utility), advance-notice days, delivery channel (newspaper of record / office posting / mail / website), comment window + method, appeal window
- `agency` registry (the hard 80%): county, city/town, school corp, township, authority + their posting URL + newspaper of record per county — one row per agency feeds the whole product.

## Prior compilations worth mining (not written by us)
- IGL / press-association **Open Door Law handbook** (annual-ish; explains ODL subsections — resolves the ⚠️ on IC 5-14-1-3/-4)
- **Indiana Association of REALTORS® / IARS** zoning-handbook materials (notice distances/windows)
- IGL local-government handbooks (budget hearing mechanics under IC 6-1.1-3)

## Verification queue (once IGA token arrives — each is one API call)
1. IC 5-14-1-3/-4 — exact notice/48-hour subsections for ODL postings
2. IC 6-1.1-3-7 — budget-hearing notice days; IC 6-1.1-3 ceiling-hearing cite
3. IC 36-7-4-304(d)/-305 — zoning notice days + 300-ft mailed list; IC 36-7-4-503/-507 BZA notice/appeal days
4. IC 4-22-2-5/-7 — comment period length, hearing-request threshold
5. IC 5-3-1 bond hearing notice days; IC 36-4-5 annexation protest days; IC 6-1.1-27 publication cadence
6. IDEQ's current in.gov slug; IURC publication cites (IC 8-1-2-5?)
