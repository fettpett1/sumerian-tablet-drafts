# Ten random untranslated Sumerian-catalogued tablets from CDLI — tentative translations

Prepared 2026-12-03 (America/Chicago). Selection method: 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261203); each fetched from the CDLI API (https://cdli.earth/artifacts/<id>.json) and kept only if language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. 29 of 400 qualified; the first 10 in draw order were used. Scripts: sample.py, fetch.py.

**Caveats:** 'No translation' means none on CDLI; some may have translations in print. All translations below are my own tentative work from CDLI's transliterations, not checked by a specialist. Metadata is exactly as returned by CDLI; dimensions are listed only where CDLI gives them.

**Revised 2026-12-03 (America/Chicago)** after a review by Cuneiform Scholar (notes in `/workspace/cuneiform-reference/reviews/batch1.md`). Translations, glosses, year names and confidence ratings below incorporate those corrections. Open problems are still flagged. Where a change could not be verified independently this session, it is marked as a reviewer suggestion. Each tablet has a short 'Revised after review' note.

# Batch 2: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-03 (America/Chicago). Same filters as batch 1: language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. Batch-1 P-numbers excluded (none recurred).

**Selection method:**
- **7 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261204, script sample_random.py = batch-1 sample.py unchanged), each checked against the CDLI API. 38 of 400 qualified (log: random_draw.log); the first 7 in draw order were used: P390138, P390102, P209588, P405826, P212207, P128680, P102992.
- **3 genre-targeted:** The pool was every CDLI artifact returned by the CDLI search API for genre = 'Literary' (6,818 hits, includes sub-genres such as Prayer) or genre = 'Royal Inscription' (49 hits), with language = Sumerian: 6,865 unique IDs (genre_pool.py, genre_pool.json). The pool was shuffled with Python random.sample (seed 20261205), and IDs were checked in that order against the same filters until 3 qualified (genre_sample.py). That took 34 checks; hits: P410979, P279086, P248005. All three are literary. No royal inscription came up in the draw.
- Images and data downloaded with fetch.py (batch-1 fetch.py with the new ID list).

**Sources used:** CDLI artifact data and ATF. ETCSL (etcsl.orinst.ox.ac.uk) composite texts and translations for the two identified literary compositions (2.5.5.2, 2.5.4.11), as parallels. My own knowledge of Ur III / OB formulary and the ePSD2 glossary. Live ePSD2 lookups failed this session (oracc.museum.upenn.edu returned an SSL-certificate error or HTTP 500), so ePSD2 glosses cited here are not re-checked against the live site. /workspace/cuneiform-reference/ did not exist at the time of writing.

**Caveats:** 'No translation' means none on CDLI; some may have translations in print (noted where CDLI lists a publication). All translations below are my own tentative work from CDLI's transliterations, not checked by a specialist. Where an ETCSL parallel was used, that is stated. Metadata is exactly as returned by CDLI; dimensions are listed only where CDLI gives them.

**Revised 2026-12-03 (America/Chicago)** after a review by Cuneiform Scholar (notes in `/workspace/cuneiform-reference/reviews/batch2.md`). Translations, glosses, year names and confidence ratings below incorporate those corrections. Open problems are still flagged. Where a change could not be verified independently this session, it is marked as a reviewer suggestion. Each tablet has a short 'Revised after review' note. ePSD2 checks that failed at drafting (SSL) were done in review and, where noted, re-checked here with `curl -k`.

# Batch 4: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-03 (America/Chicago). This was requested as "batch 3". The folder /workspace/sumerian-tablets/batch3/ already holds a different 10-tablet batch drafted by Cuneiform Scholar (P110158 ... P010263, staged for the site), so this set is written to batch4/ to avoid overwriting it.

Filters as in batch 2: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. All 30 earlier P-numbers (batches 1-2 and the scholar's batch 3; list in excluded_30.txt) were excluded. None recurred.

**Selection method:**
- **7 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261208, sample_random.py = batch-1 sample.py unchanged). 30 of 400 qualified (random_draw.log); the first 7 in draw order were used: P122896, P135159, P292798, P303502, P130844, P342785, P123951. One of these (P342785, a Sîn-kāšid inscription) is a royal inscription by chance.
- **1 letter:** Pool = all CDLI search results for genre = 'Letter', language = Sumerian (1,162 IDs, letter_pool.json, genre_pool.py). Shuffled with seed 20261209 and checked in order until 1 qualified (7 checks; genre_sample4.py, letter_draw.log): P109065.
- **2 literary/royal:** Pool = genre 'Literary' (6,818) + 'Royal Inscription' (49), Sumerian (6,865 IDs, litroy_pool.json). Shuffled with seed 20261210 and checked until 2 qualified (30 checks; litroy_draw.log): P256219, P410608.
- Images and data downloaded with fetch.py (batch-2 fetch.py with the new ID list).

**Lessons applied from the Cuneiform Scholar's library and reviews** (/workspace/cuneiform-reference/): ePSD2 and ORACC lemmatizations checked live with curl -k (cited per tablet); year names checked on the CDLI wiki pages (Amar-Suen, Šu-Suen, Sumu-el); month names given with their calendar and number where a source states it; sexagesimal place values (gesz'u = 600, gesz2 = 60); ETCSL used line by line, with tablet variants listed and nothing imported from ETCSL's English that the Sumerian does not say; arithmetic checked where totals exist; unverified glosses marked as such. ORACC lemmatization is treated as a strong hint, not proof.

**Sources used:** CDLI artifact data, ATF and photos; ORACC ePSD2 glossary and Ur III corpus lemmatizations; CDLI wiki year-name and calendar pages; ETCSL c./t.2.2.4 and 2.5.5.2; and, as cited in the review, ETCSRI Q002241, Attinger 2023, Firth CDLJ 2016:1, Cohen 1993, Ozaki CDLB 2024:5, Charpin RA 111 (2017), and the CDLI Ur III month table. Saved copies of pages fetched at drafting are in refs/.

**Caveats:** 'No translation' means none on CDLI. Some are published (see Publications). All English is my own tentative work from CDLI's transliterations, not checked by a specialist. Where an ETCSL parallel was used, that is stated. Metadata is exactly as returned by CDLI; dimensions are listed only where CDLI gives them.


**Revised 2026-12-03 (America/Chicago)** after a review by Cuneiform Scholar (notes in `/workspace/cuneiform-reference/reviews/batch4.md`). Translations, glosses, year names and confidence ratings below incorporate those corrections. Open problems are still flagged. Where a change could not be verified independently this session, it is marked as a reviewer suggestion. Each tablet has a short 'Revised after review' note. The methodology.md checklist (sections A–H) was re-run on the revised draft. BDTNS records could not be cited (scripted search failed; a browser is needed).

# Batch 6: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-14 (America/Chicago) in the weekly Monday-night run. Batch 5 (/workspace/sumerian-tablets/batch5/) was being written by Cuneiform Scholar at the same time and was not touched; its P-numbers were excluded. Tablets are added one at a time as each is finished.

Filters as in batches 2-5: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. All 52 P-numbers already used or cited (batch 1 at top level, batches 2-5 folders and translations.md files, and the site repo fettpett1/sumerian-tablet-drafts, read-only via the public GitHub API) were excluded before drawing (excluded.txt). The repo held no P-number not already in the local folders.

**Selection method:**
- **10 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261217; sample_random.py = batch-5 script unchanged, with batch-6 excluded.txt). 27 of 400 qualified (random_draw.log); the first 10 in draw order were taken: P105244, P112435, P211784, P290864, P106496, P128499, P120096, P124671, P130654, P417436. No genre-targeted draws this time; the draw gave nine Ur III administrative texts and one Gudea cone (royal inscription) by chance.
- Images and data downloaded with fetch.py (batch-5 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A–H for every tablet: CDLI ATF verbatim; ORACC Ur III / ETCSRI lemmatizations and ePSD2 glosses checked live (curl -k), treated as hints, not proof; place values of every number checked; the tablet's own year name preferred over the CDLI date field (CDLI wiki year-name pages; Middle Chronology dates marked MC); month numbers from the CDLI wiki calendar pages; metrology in native units; totals checked; disagreements flagged; confidence per tablet; unverified points marked [not verified]. BDTNS was not consulted (scripted search does not work; a browser is needed). No ETCSL parallel was needed: there is no literary text in this batch. One category per tablet (site rule for this run).

**Sources used:** CDLI artifact data, ATF, photos and line art; ORACC epsd2/admin/ur3 lemmatizations of each Ur III tablet; ORACC ETCSRI Q000908 (Gudea 37 composite); ePSD2 glossary; CDLI wiki pages year_names_shulgi, amar-suen_year-names, year_names_shu-suen, ur_iii_calendars, lagash_ii_calendar. Saved copies are in refs/.

**Caveats:** 'No translation' means none on CDLI. Most of these are published (see Publications) and the editions were not consulted. All English is my own tentative work from CDLI's transliterations, not checked by a specialist. This is an **unreviewed draft**: it has not been through Cuneiform Scholar's review. Each tablet's 'Revised after review' box records only the self-check.

# Batch 7: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-14 (America/Chicago) in the weekly Monday-night run. Batch 5 (/workspace/sumerian-tablets/batch5/) was being written by Cuneiform Scholar at the same time and was not touched. Batch 6 already existed with content, so this set is batch 7. P-numbers from batches 5 and 6 were excluded. Tablets are added one at a time as each is finished.

Filters as in batches 2-6: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. Before drawing, every P-number already used or cited was excluded (104 P-numbers; excluded.txt). Sources: batch 1 at top level; the batch 2-6 folders, translations.md and excluded.txt files; the site repo fettpett1/sumerian-tablet-drafts, read-only via the public GitHub API (repo_tree.json; 30 P-numbers, none new); and, as a precaution, every qualifying hit in the batch 5 and batch 6 random_draw.log files, since batch 5 was still drawing from its list. Batch 5 was checked again before finalizing (20:21 CST). By then its folder held 33 P-numbers, all from its own random_draw.log list, which had already been excluded, so none overlaps with this batch. The repo was re-checked too, and none of these ten is in it.

**Selection method:**
- **10 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261218; sample_random.py = batch-6 script unchanged, with the batch-7 excluded.txt). 27 of 400 qualified (random_draw.log), and the first 10 in draw order were taken: P292473, P407152, P209799, P145872, P123423, P461504, P117153, P103791, P130519, P113839. There were no genre-targeted draws. By chance the draw gave ten Ur III texts: nine administrative and one that CDLI catalogues as a letter.
- Images and data downloaded with fetch.py (batch-6 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A–H for every tablet:
- CDLI ATF kept verbatim.
- ORACC epsd2/admin/ur3 lemmatizations (oracc.sh) and ePSD2 glossary entries (epsd.sh) checked live with curl -k. They are treated as hints, not proof.
- Place value of every number checked.
- The tablet's own year name preferred over the CDLI date field (CDLI wiki year-name pages). Middle Chronology dates are marked MC (Sallaberger & Schrakamp 2015, via scholarship-review.md §5).
- Month numbers from the CDLI wiki calendar page and the CDLI Ur III month table (refs/ur3months.html).
- Metrology in native units, and totals checked.
- Disagreements flagged, confidence given per tablet, and unverified points marked [not verified].

BDTNS was not consulted (scripted search does not work; a browser is needed). No ETCSL parallel was needed because there is no literary text in this batch. One category per tablet (site rule).

**Sources used:** CDLI artifact data, ATF, photos and line art; ORACC epsd2/admin/ur3 lemmatizations (nine of the ten tablets; HSS 68, 254 is not in ORACC); the ePSD2 glossary; CDLI wiki pages year_names_shulgi, amar-suen_year-names, year_names_shu-suen and ur_iii_calendars (saved copies in ../batch6/refs/, fetched the same evening); and the CDLI Ur III month table. Saved copies are in refs/.

**Caveats:** 'No translation' means none on CDLI. All ten are published (see Publications), and the editions were not consulted. All English is my own tentative work from CDLI's transliterations and has not been checked by a specialist. The photos were not collated sign by sign. This is an **unreviewed draft**: it has not been through Cuneiform Scholar's review. Each tablet's 'Revised after review' box records only the self-check.

# Batch 8: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-14 (America/Chicago) in the weekly Monday-night run. Batch 5 (/workspace/sumerian-tablets/batch5/) was being written by Cuneiform Scholar at the same time and was not touched. Batches 6 and 7 already existed with content; batch 8 did not exist, so this set is batch 8. Tablets are added one at a time as each is finished.

Filters as in batches 2-7: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. Before drawing, every P-number already used or cited was excluded (132 P-numbers; excluded.txt). Sources: batch 1 at top level; the batch 2-7 folders, translations.md and excluded.txt files; the site repo fettpett1/sumerian-tablet-drafts, read-only via the public GitHub API (repo_tree.json; 30 P-numbers, none new); and, as a precaution, every qualifying hit in the batch 5, 6 and 7 random_draw.log files, since batch 5 was still being written. The batch 5 P-numbers named in the task (P123380, P210007, P130388, P289918, P268882, P128559, P227474, P356703) are all in excluded.txt. Batch 5 was checked again before finalizing (20:30 CST). By then its folder held 42 P-numbers; none of them is among these ten, and none of these ten appears anywhere in batches 1-7. The repo was re-checked too (30 P-numbers), and none of these ten is in it.

**Selection method:**
- **10 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261219; sample_random.py = batch-7 script unchanged, with the batch-8 excluded.txt). 28 of 400 qualified (random_draw.log), and the first 10 in draw order were taken: P479369, P124214, P234939, P112796, P145240, P142006, P469736, P391756, P210130, P120003. There were no genre-targeted draws. By chance the draw gave nine Ur III administrative texts and one Early Old Babylonian royal inscription (a clay cone of Sîn-kāšid of Uruk).
- Images and data downloaded with fetch.py (batch-7 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A–H for every tablet:
- CDLI ATF kept verbatim.
- ORACC epsd2/admin/ur3 lemmatizations (oracc.sh) and ePSD2 glossary entries (epsd.sh) checked live with curl -k. They are treated as hints, not proof. The royal inscription was checked against its ETCSRI composite.
- Place value of every number checked.
- The tablet's own year name preferred over the CDLI date field (CDLI wiki year-name pages, saved copies in ../batch6/refs/). Middle Chronology dates are marked MC (Sallaberger & Schrakamp 2015, via scholarship-review.md §5).
- Month numbers from the CDLI Ur III month table (../batch7/refs/ur3months.html) and the CDLI wiki calendar page.
- Metrology in native units, and totals checked where there are any.
- Disagreements flagged, confidence given per tablet, and unverified points marked [not verified].

BDTNS was not consulted (scripted search does not work; a browser is needed). No ETCSL parallel was needed because there is no literary text in this batch; the one royal inscription was checked against ETCSRI instead. One category per tablet (site rule).

**Sources used:** CDLI artifact data, ATF, photos and line art; ORACC epsd2/admin/ur3 lemmatizations (eight of the nine Ur III tablets; Nisaba 34, 0571 is not lemmatized in ORACC); ETCSRI Q002240 (Sin-kašid 03); the ePSD2 glossary (bizaza, amarkud, malah, eme, kila); CDLI wiki pages year_names_shulgi, amar-suen_year-names, year_names_shu-suen and ur_iii_calendars; and the CDLI Ur III month table. Saved copies are in refs/.

**Caveats:** 'No translation' means none on CDLI. Eight of the ten are published (see Publications; CDLI lists no publication for KM 89154 and the Sîn-kāšid cone), and the editions were not consulted. All English is my own tentative work from CDLI's transliterations and has not been checked by a specialist. The photos were not collated sign by sign. This is an **unreviewed draft**: it has not been through Cuneiform Scholar's review. Each tablet's 'Revised after review' box records only the self-check.

# Batch 9: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-14 (America/Chicago) in the weekly Monday-night run. Batch 5 (/workspace/sumerian-tablets/batch5/) was being written by Cuneiform Scholar at the same time and was not touched. Batches 6-8 already existed with content; batch 9 did not exist, so this set is batch 9. Tablets are added one at a time as each is finished.

Filters as in batches 2-8: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. Before drawing, every P-number already used or cited was excluded (247 P-numbers; excluded.txt). Sources: batch 1 at top level; the batch 2-8 folders and all their .md/.txt/.log/.json/.py files; every qualifying hit in all earlier random_draw logs (a precaution, since batch 5 was still being written); and the site repo fettpett1/sumerian-tablet-drafts, read-only via the public GitHub API (repo_tree.json; 30 P-numbers). The batch 5 P-numbers named in the task (P123380, P210007, P130388, P289918, P268882, P128559, P227474, P356703) are all in excluded.txt. Batch 5 was checked again before finalizing (20:37 CST). By then its folder held 59 P-numbers; none of them is among these ten, and none of these ten appears anywhere in batches 1-8 (folders or files). The repo was re-checked too (30 P-numbers), and none of these ten is in it.

**Selection method:**
- **10 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261220; sample_random.py = batch-8 script unchanged, with the batch-9 excluded.txt). 30 of 400 qualified (random_draw.log), and the first 10 in draw order were taken: P304084, P370890, P142149, P211858, P250692, P101015, P115799, P210587, P117136, P100487. There were no genre-targeted draws. By chance the draw gave nine Ur III administrative texts (five from Umma, two from Puzriš-Dagan/Drehem, one each from Girsu and Ur) and one Old Akkadian legal(?) note from Umma.
- Images and data downloaded with fetch.py (batch-8 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A–H for every tablet:
- CDLI ATF kept verbatim.
- ORACC epsd2/admin/ur3 lemmatizations (all nine Ur III tablets) and epsd2/admin/oakk (the Old Akkadian tablet) fetched live with curl -k (oracc.sh), and ePSD2 glossary entries (epsd.sh). They are treated as hints, not proof.
- Place value of every number checked; all totals and labour-rate products recomputed in native units.
- The tablet's own year name preferred over the CDLI date field (CDLI wiki year-name pages; saved copies in ../batch6/refs/). Middle Chronology dates are marked MC (Sallaberger & Schrakamp 2015, via scholarship-review.md §5).
- Month numbers from the CDLI Ur III month table (../batch7/refs/ur3months.html).
- Disagreements flagged, confidence given per tablet, and unverified points marked [not verified].

BDTNS was not consulted (scripted search does not work; a browser is needed). No ETCSL parallel was needed or used: there is no literary text in this batch. One category per tablet (site rule).

**Sources used:** CDLI artifact data, ATF, photos and line art; ORACC epsd2/admin/ur3 and epsd2/admin/oakk lemmatizations of all ten tablets; the ePSD2 glossary (dusu/dupsik, guzala, kišig, ellaŋ, dumugir, dih, naŋa); CDLI wiki pages year_names_shulgi and year_names_shu-suen; the CDLI Ur III month table; formulae.md, metrology.md and year-names.md in /workspace/cuneiform-reference/. Saved copies are in refs/ (and ../batch6/refs, ../batch7/refs).

**Caveats:** 'No translation' means none on CDLI. Nine of the ten are published (see Publications; CDLI lists no publication for U 15028), and the editions were not consulted. All English is my own tentative work from CDLI's transliterations and has not been checked by a specialist. The photos were not collated sign by sign. This is an **unreviewed draft**: it has not been through Cuneiform Scholar's review. Each tablet's 'Revised after review' box records only the self-check.

# Batch 10: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-14 (America/Chicago) in the weekly Monday-night run. Batch 5 (/workspace/sumerian-tablets/batch5/) was being written by Cuneiform Scholar at the same time and was not touched. Batches 6-9 already existed with content; batch 10 did not exist, so this set is batch 10. Tablets are added one at a time as each is finished.

Filters as in batches 2-9: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. Before drawing, every P-number already used or cited was excluded (257 P-numbers; excluded.txt). Sources: batch 1 at top level; the batch 2-9 folders and all their .md/.txt/.log/.json/.py files (including every qualifying hit in earlier random_draw logs, as a precaution); and the site repo fettpett1/sumerian-tablet-drafts, read-only via the public GitHub API (repo_tree.json, repo_p.txt; 30 P-numbers). The batch 5 P-numbers named in the task (P123380, P210007, P130388, P289918, P268882, P128559, P227474, P356703) are all in excluded.txt. Batch 5 was checked again before finalizing (20:44 CST): by then its folder held 71 P-numbers; none of these ten appears there or anywhere else in batches 1-9 (folders or files), and none is in the repo.

**Selection method:**
- **10 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261221; sample_random.py = batch-9 script unchanged, with the batch-10 excluded.txt). 27 of 400 qualified (random_draw.log), and the first 10 in draw order were taken: P247727, P112432, P107613, P144651, P200036, P102925, P290823, P134217, P209694, P104436. There were no genre-targeted draws. By chance the draw gave nine Ur III administrative texts (four from Puzriš-Dagan/Drehem, four from Umma, one from Girsu) and one Early Dynastic IIIb royal votive inscription (Lugal-kisalsi, Nippur).
- Images and data downloaded with fetch.py (batch-9 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A–H for every tablet:
- CDLI ATF kept verbatim.
- ORACC epsd2/admin/ur3 lemmatizations (all nine Ur III tablets) fetched live with curl -k (oracc.sh), the ETCSRI composite Q001374 for the royal inscription, and ePSD2 glossary entries (epsd.sh). They are treated as hints, not proof.
- Place value of every number checked; totals and labour-rate products recomputed in native units.
- The tablet's own year name preferred over the CDLI date field (year-names.md; CDLI wiki year-name pages saved in ../batch6/refs/). Middle Chronology dates are marked MC (Sallaberger & Schrakamp 2015, via scholarship-review.md §5).
- Month numbers from the CDLI Ur III month table (../batch7/refs/ur3months.html).
- Disagreements flagged, confidence given per tablet, and unverified points marked [not verified].

BDTNS was not consulted (scripted search does not work; a browser is needed). No ETCSL parallel was used: there is no literary text in this batch. The one royal inscription was read against its ETCSRI composite (an ETCSRI, not ETCSL, parallel; stated in its entry). One category per tablet (site rule).

**Sources used:** CDLI artifact data, ATF, photos and line art; ORACC epsd2/admin/ur3 lemmatizations of the nine Ur III tablets; ETCSRI Q001374 (Lugal-kisalsi 1, RIME 1.14.15.01 composite); the ePSD2 glossary (dida, dabin); the CDLI Ur III month table; formulae.md, lexicon.md, metrology.md and year-names.md in /workspace/cuneiform-reference/. Saved copies are in refs/ (and ../batch6/refs, ../batch7/refs).

**Caveats:** 'No translation' means none on CDLI. All ten are published (see Publications), and the editions were not consulted. All English is my own tentative work from CDLI's transliterations and has not been checked by a specialist. The photos were not collated sign by sign. This is an **unreviewed draft**: it has not been through Cuneiform Scholar's review. Each tablet's 'Revised after review' box records only the self-check.

# Batch 12: untranslated Sumerian tablets from CDLI — tentative translations (Wave 1: setup + first 15)

Prepared 2026-12-21 (America/Chicago) in the weekly Monday-night run. Tablets are added one at a time as each is finished.

Filters as in batches 2-11: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. Added for this batch: the ATF must contain linguistic content (tablets whose ATF is only seal impressions or '$ (no linguistic content)' are skipped; this check is built into sample_random.py). Before drawing, every P-number that appears in any existing translations.md or batch folder under /workspace/sumerian-tablets/ (batch 1 at top level, batches 2-11) was excluded (435 P-numbers; excluded.txt). Note: a separate folder batch13/ was being created by another run during this session; batch12 does not touch it. None of the 15 tablets below appears in batch13/ or in the site repo list batch13/repo_p.txt (checked 2026-12-21).

**Selection method:**
- **3 royal/votive inscriptions:** pool = batch5/royal_pool2.json (9,067 CDLI IDs with genre 'Official or display', language Sumerian), shuffled with seed 20261221 and checked in order until 3 qualified (15 checks; genre_sample5.py; royal_draw.log): P222958, P461015, P232240.
- **3 literary texts:** pool = batch5/lit_pool.json (6,817 IDs), shuffled with seed 20261222 and checked until 3 qualified (41 checks; lit_draw.log): P329366, P247867, P278576.
- **9 random tablets:** 600 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261221; 590 remained after the exclusion filter; sample_random.py = batch5 script with 600 IDs and the linguistic-content check). 32 qualified (random_draw.log). The first 9 in draw order were taken: P113415, P110388, P292088, P137631, P132030, P144025, P211751, P124765, P125102. By chance these are all Ur III: three Girsu (one of them an administrative record from Ga'eš), four Umma (one catalogued as a letter), one Ur, two Puzriš-Dagan. The other 23 hits are kept for later waves.
- Images and data downloaded with fetch.py (batch5 fetch.py with the new ID lists; fetch_genre.log, fetch_random.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A–H for every tablet:
- CDLI ATF kept verbatim.
- ORACC lemmatizations fetched live with curl -k (oracc.sh): epsd2/admin/ur3 for the Ur III tablets, epsd2/literary for the literary excerpt P329366 (the other two literary tablets are not in that project). For the royal inscriptions, ETCSRI was consulted through the ORACC JSON export (oracc.museum.upenn.edu/json/etcsri.zip, saved in refs/etcsri_json/; composites extracted with refs/etcsri_dump.py to refs/etcsri_txt/). ePSD2 glossary entries checked with epsd.sh. ORACC lemmas are hints, not proof.
- Literary parallels: ETCSL composite texts and translations. The ETCSL site did not respond from this box on 2026-12-21, so Lipit-Eštar B was read from the copy saved in ../batch4/refs/, and Dumuzid's Dream and Inana and Šukaletuda from Wayback Machine copies of the ETCSL pages (refs/etcsl_*).
- Place value of every number checked; totals recomputed in native units (Ur III: 1 gur = 300 sila, 1 barig = 60 sila, 1 ban2 = 10 sila; 1 talent = 60 minas, 1 mina = 60 shekels, 1 shekel = 180 še; metrology.md). Modern values are given with ≈ as a reader's aid.
- The tablet's own year name preferred over the CDLI date field (year-names.md; CDLI wiki year-name pages in ../batch5/refs/ and ../batch6/refs/). Middle Chronology dates are marked MC (Sallaberger & Schrakamp 2015: Šulgi 2092-2045, Amar-Suen 2044-2036, Šu-Suen 2035-2027, Ibbi-Suen 2026-2003 MC, via scholarship-review.md §5).
- Month numbers from year-names.md, the CDLI wiki Ur III calendars page (../batch6/refs/) and the CDLI Ur III month table (../batch7/refs/ur3months.html).
- Disagreements flagged, confidence given per tablet and per uncertain line, and unverified points marked [not verified].

## Wave 2 (2026-12-21, same Monday-night run): 25 more tablets, bringing batch 12 to 40

- **Royal/votive:** 2 more from batch5/royal_pool2.json, seed 20261223 (genre_sample_wave2.py = genre_sample5.py with excluded_wave2.txt; royal_draw2.log; 31 checks): P431247, P226845.
- **Literary:** 2 more from batch5/lit_pool.json, seed 20261224 (lit_draw2.log; 25 checks): P278421, P265622.
- **Random:** the next 21 hits in batch12/random_draw.log (seed 20261221), hits 10-30: P341929, P104507, P211500, P106055, P221173, P101577, P143541, P135085, P123895, P020283, P211795, P128031, P134590, P100081, P221140, P105208, P101338, P103194, P109389, P221404, P228533. The last 2 hits, P211559 and P124495, are left for Wave 3. No second random draw was needed, so no random_draw2.log was created.
- **Exclusion check (used_check.py):** before fetching, and again before appending, each P-number was checked against all P-number folders and '# P' headings under /workspace/sumerian-tablets/ (including batch13/) and the site source folders, and against the hits queued in batch13/random_draw.log. None of the 25 overlaps. batch13/excluded.txt lists batch12's queued hits only because batch13 excludes them to avoid collisions; it does not claim them. excluded_wave2.txt (553 P-numbers) also excluded every hit in all draw logs and batch13/repo_p.txt.
- Downloads with fetch.py (ID list changed; fetch_wave2.log). All 25 have linguistic content in the ATF.

BDTNS was not consulted (a browser is needed). RIME and the published editions (FAOS, CUSAS 42, BPOA, UET 3, etc.) were not consulted directly. One category per tablet (site rule).

**Caveats:** 'No translation' means none on CDLI. Most of these tablets are published or cited (see Publications), and the editions were not consulted. All English is my own tentative work from CDLI's transliterations and has not been checked by a specialist. Photos were looked at only for a few tablets, not collated sign by sign. This is an **unreviewed draft**: it has not been through Cuneiform Scholar's review. Each tablet's 'Revised after review' box records only the self-check.

# Batch 13: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-21 (America/Chicago). Batch 12 (/workspace/sumerian-tablets/batch12/) was being worked on by another agent at the same time and was only read, never modified. This set is written to batch13/, which had already been created empty.

Filters as in batches 2-11: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. As in batch 12, tablets whose ATF has no linguistic content (seal-only, '$ (no linguistic content)') were also skipped. Before drawing, every P-number already used or cited was excluded (excluded.txt; 520 P-numbers). Sources: batch 1 at top level (P-folders and translations.md); the batch 2-12 folders and every P-number in their files, including batch 12's excluded.txt, excluded_wave2.txt and draw logs; and the site repo fettpett1/sumerian-tablet-drafts, read-only via the public GitHub API (default branch main, repo_tree.json, repo_p.txt; 100 P-numbers, including P-numbers mentioned in the repo's text files). Two precautions: (1) draw logs list bare CDLI ids ('HIT 113415'), so those were converted to P-numbers and excluded as well; (2) batch 12 downloaded the ETCSRI corpus dump (batch12/refs/etcsri_json/), whose catalogue files list thousands of CDLI ids that nobody selected, so files with more than 1,000 distinct P-numbers were not counted as exclusions. Batch 12's excluded_wave2.txt was written after this batch had drawn and downloaded its tablets and copied batch 13's own draw hits; those circular entries (listed in excluded_circular_note.txt) are not counted. build_excluded.py rebuilds the list.

**Selection method:**
- **10 plain random:** 500 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 2026122113; sample_random.py = batch-12 script, which adds the linguistic-content check to the batch-11 script, with the batch-13 excluded.txt). 38 of 499 non-excluded IDs qualified (random_draw.log). The first 10 hits in draw order were used: P141975, P106367, P230166, P010991, P131787, P291913, P229025, P107904, P229026, P232761. None of them is in excluded.txt (rechecked after batch 12 added more tablets). There were no genre-targeted draws. By chance the draw gave five Ur III administrative tablets (three Umma, two Puzriš-Dagan/Drehem), one ED IIIa Šuruppak (Fara) field-purchase document, three Old Babylonian Nippur lexical tablets (school exercises) and one Gudea brick inscription from Girsu.
- Images and data downloaded with fetch.py (batch-11 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A-H for every tablet:
- CDLI ATF kept verbatim (including lexical '>>' / '||' link lines).
- ORACC lemmatizations fetched live with curl -k (oracc.sh): epsd2/admin/ur3 for the five Ur III tablets, epsd2/admin/ed3a for the Fara document, DCCLT for the three lexical tablets; ETCSRI composite Q000908 for the Gudea brick. ePSD2 glossary entries checked with epsd.sh. They are treated as hints, not proof (two automatic lemmas were rejected: 'du11-ga' as the verb dug4 in P106367, and 'sar' as 'garden' in P291913).
- Place value of every number checked (šar2 = 3,600, geš'u = 600, geš2 = 60); totals recomputed in native units where the tablet gives them (P010991 has no totals; the packing rates in P131787 are checked for divisibility).
- The tablet's own year name preferred over the CDLI date field (year-names.md; CDLI wiki year-name pages for Šulgi, Amar-Suen and Šu-Suen saved in refs/). Middle Chronology dates are marked MC (Sallaberger & Schrakamp 2015, via scholarship-review.md §5).
- Month numbers from year-names.md (Umma and Drehem calendars).
- Disagreements flagged, confidence given per tablet, and unverified points marked [not verified].

BDTNS was not consulted (scripted search does not work; a browser is needed). **No ETCSL parallel** applies: none of the ten is an ETCSL literary composition. The Gudea brick was checked line by line against ETCSRI Q000908 (stated in its entry). The three lexical tablets were checked line by line against the DCCLT OB Nippur Ura composites.

**Sources used:** CDLI artifact data, ATF, photos and line art; ORACC epsd2/admin/ur3, epsd2/admin/ed3a and DCCLT (tablet pages and composites Q000039, Q000040); ETCSRI Q000908; the ePSD2 glossary (kid, šerrum, guniŋin, gilim, manu, gun, edakua, tu, kur [UNIT], meŋal, niŋdirig, niŋba, lukiʾinimak, sa, dab, sila); the CDLI wiki year-name pages; formulae.md, lexicon.md, metrology.md, sign-readings.md and year-names.md in /workspace/cuneiform-reference/; reviews/batch4.md. Saved copies are in refs/.

**Caveats:** 'No translation' means none on CDLI. All ten are published or cited in the literature (see Publications), and the editions (including RIME 3/1, SRU, WF and Veldhuis EEN) were not consulted. All English is my own tentative work from CDLI's transliterations and has not been checked by a specialist. The photos were looked at but not collated sign by sign. This is an **unreviewed draft** for Cuneiform Scholar's review; it has no 'Revised after review' sections yet.

# Batch 14: ten untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-21 (America/Chicago). Batch 12 (/workspace/sumerian-tablets/batch12/) was being worked on by another agent at the same time and was only read, never modified. This set is written to batch14/, which had already been created empty.

Filters as in batches 2-13: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. As in batches 12-13, tablets whose ATF has no linguistic content (seal-only, '$ (no linguistic content)') were also skipped. Before drawing, every P-number already used or cited was excluded (excluded.txt; 1,249 P-numbers at the final check). Sources: batch 1 at top level (P-folders and translations.md); the batch 2-13 folders and every P-number in their files, including earlier excluded*.txt files and draw logs; and the site repo fettpett1/sumerian-tablet-drafts, read-only via the public GitHub API (default branch main, repo_tree.json) plus a read-only snapshot of its text files (repo_snapshot/, repo_p.txt; 103 P-numbers, including P-numbers mentioned in the repo's text). Precautions: (1) draw logs list bare CDLI ids ('HIT 113415'), so those were converted to P-numbers and excluded as well; (2) batch 12 downloaded the ETCSRI corpus dump (batch12/refs/etcsri_json/), whose catalogue files list thousands of CDLI ids that nobody selected, so files with more than 1,000 distinct P-numbers were not counted as exclusions; smaller reference pages (DCCLT composites, ORACC search results) were counted, which is conservative. (3) After this batch had drawn and downloaded its tablets, the batch 12 agent regenerated batch12/excluded.txt and wrote batch12/excluded_wave3.txt from all P-number folders under batch*/, which by then included batch14's own ten P-folders. Those circular entries (listed in excluded_circular_note.txt) are not counted; none of the ten occurs anywhere else outside batch14/. build_excluded.py rebuilds the list.

**Selection method:**
- **10 plain random:** 500 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 2026122114; sample_random.py = batch-13 script with the batch-14 excluded.txt). 34 of 499 non-excluded IDs qualified (random_draw.log). The first 10 hits in draw order were used: P253959, P118415, P113443, P290860, P109317, P212060, P415779, P128987, P292548, P124172. There were no genre-targeted draws. By chance the draw gave one ED IIIa livestock account from the Umma region, eight Ur III administrative tablets (three Puzriš-Dagan/Drehem, three Umma, one Girsu, one Kisurra) and one clay cone with the palace inscription of Sîn-kāšid of Uruk.
- Images and data downloaded with fetch.py (batch-13 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A-H for every tablet:
- CDLI ATF kept verbatim.
- ORACC lemmatizations fetched live with curl -k (oracc.sh): epsd2/admin/ur3 for the eight Ur III tablets, epsd2/admin/ed3a for the ED IIIa account; ETCSRI composite Q002240 (Sîn-kāšid 03) for the cone. ePSD2 glossary entries checked with epsd.sh, and ORACC Ur III corpus searches used for parallels. ORACC lemmas are treated as hints, not proof (rejected automatic lemmas: 'us2-sa-a' as a personal name in P290860; 'ezem' for kiszib3 in P113443).
- Place value of every number checked (geš'u = 600, geš2 = 60); totals and subtotals recomputed in native units (P118415 subtotal checks out; P212060 left-edge total 5 = 1 + 4).
- The tablet's own year name preferred over the CDLI date field (year-names.md; CDLI wiki year-name pages for Šulgi, Amar-Suen and Ibbi-Suen saved in refs/). Middle Chronology dates are marked MC (Sallaberger & Schrakamp 2015, via scholarship-review.md §5).
- Month numbers from year-names.md (Umma and Drehem calendars).
- Disagreements flagged, confidence given per tablet, and unverified points marked [not verified].

BDTNS was not consulted (scripted search does not work; a browser is needed). **No ETCSL parallel** applies: none of the ten is an ETCSL literary composition. The Sîn-kāšid cone was checked line by line against ETCSRI Q002240 (stated in its entry).

**Sources used:** CDLI artifact data, ATF, photos and line art; ORACC epsd2/admin/ur3 and epsd2/admin/ed3a; ETCSRI Q002240; the ePSD2 glossary (šugid, mašda, zar, zar tab, dubla, gurumak, niga, kir, šabra, maš-e pad, gin, Amnanum); the CDLI wiki year-name and calendar pages; formulae.md, lexicon.md, metrology.md, sign-readings.md and year-names.md in /workspace/cuneiform-reference/; reviews/batch4.md. Saved copies are in refs/.

**Caveats:** 'No translation' means none on CDLI. Nine of the ten are published (see Publications; the cone has no publication listed by CDLI, but is an exemplar of RIME 4.04.01.03), and the editions (CUSAS 35, MVN 15, MVN 2, BPOA 6-7, FAOS 2, Hermitage 3, SACT 2, OIP 121, RIME 4) were not consulted. All English is my own tentative work from CDLI's transliterations and has not been checked by a specialist. The photos were looked at but not collated sign by sign. This is an **unreviewed draft** for Cuneiform Scholar's review; it has no 'Revised after review' sections yet.

# Batch 3: ten untranslated tablets from CDLI — tentative translations

Prepared 2026-12-03 (America/Chicago) by Cuneiform Scholar. Filters as in batches 1-2: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, a photo exists at /dl/photo/, and the ATF is 80-1,800 characters long (so each text can be checked in full). Batch-1 and batch-2 P-numbers and every tablet already on the site were excluded.

**Selection method (aimed at variety):**
- **Genre draws:** CDLI search API (genre = Letter, Legal, Royal Inscription, Literary; language = Sumerian), first 100-300 results per genre (genre_pool3.py, genre_pool3.json), shuffled with Python random.sample (seed 20261206) and checked in order (genre_sample3.py, genre_sample3.log). Kept: 2 legal (P121569, P142070), 2 letters (P134762, P100405), 1 royal inscription (P519407; the only qualifying one among 48 checked), 1 literary (P010263).
- **Ur III administrative:** 400 random IDs from P100000-P149999 (seed 20261207, admin_sample3.py), keeping Ur III administrative texts and one per provenience: P110158 (Girsu), P106691 (Umma), P142365 (Drehem), P121545 (Nippur).
- Data and images downloaded with fetch3.py (batch-2 fetch.py with the new ID list).

**Sources used:** CDLI artifact data, ATF and photos; ePSD2 glossary and the ORACC lemmatized Ur III corpus (oracc.museum.upenn.edu, via curl -k); CDLI wiki year-name, calendar and metrology pages; for the two non-administrative texts, the published abstracts and summaries named on each tablet (the full articles were not consulted). The reference library is in /workspace/cuneiform-reference/.

**Caveats:** 'No translation' means none on CDLI. Several of these are published (see Publications), and two (P519407, P010263) have modern editions with translations that I have not seen. All English below is my own tentative work from CDLI's transliterations, not checked by a specialist. Uncertain readings are marked '(?)' and discussed in the notes. Metadata is as returned by CDLI; dimensions are listed only where CDLI gives them.

# Batch 5: untranslated Sumerian tablets from CDLI — tentative translations

Prepared 2026-12-14/15 (America/Chicago) by Cuneiform Scholar in the weekly Monday-night run. Tablets are added one at a time as each is finished, so the batch may be shorter than the 8 drawn if the weekly usage limit was reached.

Filters as in batches 2-4: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. All 44 earlier P-numbers (batches 1-4; list in excluded.txt, re-grepped from all translations.md files) were excluded before drawing.

**Selection method:**
- **6 plain random:** 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261214; sample_random.py = batch-4 script plus an exclusion filter). 31 of 400 qualified (random_draw.log); the first 6 in draw order were taken: P123380, P210007, P130388, P289918, P268882, P128559. One of these (P268882, an Edubba A witness) is a literary text by chance.
- **1 royal inscription:** CDLI's genre label 'Royal Inscription' gives only 48 Sumerian IDs (royal_pool.json) and none of them qualified (royal_draw.log, first attempt, seed 20261215, 48 tried). CDLI files royal/votive texts under genre 'Official or display' (description "Royal/Monumental; Votive"), so the pool was rebuilt from that label (9,067 IDs, royal_pool2.json, genre_pool.py), shuffled with seed 20261215 and checked until 1 qualified (2 checks; genre_sample5.py): P227474.
- **1 literary:** Pool = batch-4 litroy_pool.json minus the royal IDs (6,817 IDs, lit_pool.json), shuffled with seed 20261216 and checked until 1 qualified (35 checks; lit_draw.log): P356703.
- **Extension (same night):** after the 8 above were finished, weekly usage was still well below the stop threshold, so further tablets were taken from the same seed-20261214 random list in draw order (P264962, P120545, P250847, P290246, P136015, P109346, P130644, P105191, …), one at a time until the stop rule applied. P264962 (a Lugal-zage-si vase inscription) is a second royal inscription by chance.
- **Second random draw (same night):** when the seed-20261214 list (31 hits) was used up, a new draw of 400 IDs with seed 20261217 (same script; random_draw2.log; 27 hits, none overlapping batches 1-5) was taken in draw order (P105244, P112435, P211784, P290864, P106496, P128499, …) until the stop rule applied.
- Images and data downloaded with fetch.py (batch-4 fetch.py with the new ID list; fetch.log).

**Method:** /workspace/cuneiform-reference/methodology.md checklist A–H for every tablet: CDLI ATF verbatim; ePSD2/ORACC lemmas checked live (curl -k); place values of every number checked; the tablet's own year name preferred over the CDLI date field (CDLI wiki year-name pages; Middle Chronology dates marked MC); metrology in native units with modern approximations (metrology.md); totals checked; disagreements flagged; confidence per tablet and per uncertain line; unverified points marked [not verified]. No external review yet: each tablet has a 'Revised after review' box recording the self-review.

**Scholarship check:** see /workspace/cuneiform-reference/updates-log.md (2026-12-14). No finding affects these drafts.

**Caveats:** 'No translation' means none on CDLI; some are published (see Publications). All English is my own tentative work from CDLI's transliterations, not checked by a specialist.

- Third draw (2026-12-14, after the second draw's 27 hits were used up): `python3 sample_random.py 20261218` → random_draw3.log (27 hits), same filters and exclusions; processed in draw order. Note: second-draw hit P011000 (5-digit id) was first overlooked and translated last.

## P131649 — TCL 02, 5560
- CDLI: https://cdli.earth/artifacts/131649 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/131649)
- One-line description: Ur III silver receipt from Puzriš-Dagan (Drehem): repaid arrears delivered by a priestess's household, received at Tummal.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: AO 05560 (Louvre Museum, Paris, France)
- Dimensions: not listed
- Date (CDLI): Šulgi.45.06.00 (us2-us2 year)
- Publications: TCL 2 5560 (primary)
- Images: /workspace/sumerian-tablets/P131649/P131649.jpg, /workspace/sumerian-tablets/P131649/P131649_l.jpg  (_l = lineart, _d = detail photo)
- **Confidence: High**
- Categories: Receipts & Transactions

### Plain English
```
Fourteen shekels of silver were delivered as repaid arrears of the overseer of the millers of the ereš-diŋir priestess of Lugal-Marda, by way of Lu-kalla the cupbearer. Puzur-Erra received the silver in Tummal. The month is Akiti, the sixth month of the Drehem calendar. The year is the year after the year Simurrum and Lullubum were destroyed for the ninth time, the 45th year of King Šulgi. The left edge records the weight as 14 shekels of silver.
```

### Transliteration (CDLI ATF)
```
&P131649 = TCL 02, 5560 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) 4(disz) gin2 ku3-babbar 
2. la2-ia3 su-ga ugula kikken2# 
3. nin-dingir {d}lugal-mar2-da{ki} 
4. mu-kux(DU) 
5. giri3 lu2-kal-la sagi 
@reverse 
1. puzur4-er3-ra 
2. szu ba-ti 
3. sza3 tum-ma-al{ki} 
4. iti a2-ki-ti 
5. mu si-mu-ru-um{ki} lu-lu-bu{ki} a-ra2 1(u) la2 1(disz)-kam-[asz] ba-hul mu us2-sa-bi 
@left 
1. 1(u) 4(disz) gin2 nig2 ki-la2
```

### Tentative translation
```
Obv. 1. 14 shekels of silver,
2. repaid arrears (la2-ia3 su-ga) of the overseer of the millers (ugula kikken2)
3. of the ereš-diŋir priestess of Lugal-Marda (cult place/town),
4. delivered (mu-kux);
5. via Lu-kalla, the cupbearer.
Rev. 1-2. Puzur-Erra received it
3. in Tummal.
4. Month: Akiti (month 6 of the Drehem calendar).
5. Year after the year: "Simurrum and Lullubum were destroyed for the 9th time" (= Šulgi 45).
Left edge: 14 shekels of silver, the weight (nig2 ki-la2).
```

### Notes / uncertain words
Formula 'la2-ia3 su-ga' = arrears that have been made good/replaced (ePSD2 su.g 'to replace, repay'; ORACC laʾu 'arrears' + sug 'to replace'). Ambiguous whether the 'overseer of millers' belongs to the ereš-diŋir (i.e. 'the overseer of the millers of the ereš-diŋir') or the two are separate parties; I take it as one phrase. 'nig2 ki-la2' on the edge = 'weight' (ePSD2 kila [WEIGHT], verified 2026-12-03). ORACC reads nin-dingir as ereš-diŋir 'a priestess', and tags {d}lugal-mar2-da{ki} as a geographical name because of the {ki}; the rendering 'ereš-diŋir priestess of Lugal-Marda (cult place/town)' follows that lemmatization (reviewer, medium). The year formula is Šulgi 45a (CDLI wiki); the tablet's word order '... ba-hul mu us2-sa-bi' is a variant. Puzur-Erra is a well-known Drehem receiving official.

### Revised after review (2026-12-03)
Confidence raised from Medium-high to High. Left-edge nig2 ki-la2 now 'weight' (tentative tag removed; ePSD2 kila confirmed). Priestess rendered ereš-diŋir of Lugal-Marda (cult place/town), following ORACC (reviewer suggestion, medium). Month Akiti identified as Drehem month 6.


## P325361 — CUSAS 01, 036
- CDLI: https://cdli.earth/artifacts/325361 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/325361)
- One-line description: Proto-cuneiform (Uruk III) donkey account (KIŠ); numbers + ideographic signs, not a sentence text.
- Period: Uruk III (ca. 3200-3000 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Administrative — animals, including equids
- Museum no.: CUNES 51-01-114 (Department of Near Eastern Studies, Cornell University, Ithaca, New York, USA)
- Dimensions: 75.0 x 47.0 x 17.0 mm (H x W x T)
- Publications: CUSAS 1 36 (primary)
- Images: /workspace/sumerian-tablets/P325361/P325361.jpg, /workspace/sumerian-tablets/P325361/P325361_d.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Low-medium**
- Categories: Accounts & Inventories

### Plain English
```
This is not written in sentences. It counts animals. On the front there are 2 of one unidentified kind, 1 of another, and a broken entry, then 5 female donkeys, 1 of an unidentified kind, perhaps 2 three-year-olds, 2 two-year-olds, and 5 young animals of one year, a subtotal of 15. The back sums the same animals as 18 donkeys in three different ways: 18 donkeys under an office or person whose title is not translated; 2 plus 16 of two unidentified categories; and 2 of the first of those categories, 15 female donkeys, and 1 male donkey. A separate line of 10 sheep does not fit this pattern and is left unexplained.
```

### Transliteration (CDLI ATF)
```
&P325361 = CUSAS 01, 036
#atf: lang qpc 
@tablet 
@obverse 
@column 1 
1. 2(N01) , BAR 
2. 1(N01) , DUB~b 
3. [...] , [...] 
@column 2 
1. 5(N01) , SAL 
2. 1(N01) , SZA3~a2 
3. [2(N01)] , |U4x3(N57)| 
4. 2(N01) , |U4x2(N57)| 
5. 5(N01) , AMAR |U4x1(N57)| 
@reverse 
@column 1 
1. 1(N14) 8(N01) , KISZ NAM2 ERIN 
@column 2 
1. 2(N01) , MUN~a1 
2. 1(N14) 6(N01) , |DU8~cxAMAR| U2~a 
@column 3 
1. 2(N01) , MUN~a1 
2. 1(N14) 5(N01) , SAL 
3. 1(N01) , KUR~a 
@column 4 
1. 1(N14) , UDU~a
```

### Tentative translation
```
Not translatable as connected language. Proto-cuneiform (ATF 'lang qpc', even though the CDLI catalogue tags it 'Sumerian'); entries are a count + sign(s) in the sexagesimal counting system (N01 = 1, N14 = 10).
Obv. col. i: 2 BAR; 1 DUB; [...].
Obv. col. ii: 5 SAL (jennies / female donkeys); 1 SZA3; [2] U4x3 (3-year-olds); 2 U4x2 (2-year-olds); 5 AMAR U4x1 (young, 1-year-old).  -> subtotal 15
Rev. col. i: 18 donkeys (KIŠ), NAM2 ERIN (responsible office/person? — untranslated).
Rev. col. ii: 2 MUN; 16 |DU8xAMAR| U2.  (2 + 16 = 18)
Rev. col. iii: 2 MUN; 15 SAL (jennies); 1 KUR (jack / male donkey).  (2 + 15 + 1 = 18)
Rev. col. iv: 10 UDU (sheep) — outside the donkey pattern; unexplained.
The reverse offers three cross-checked summaries of 18 donkeys: 15 jennies + 1 jack + 2 MUN-category (plus the 18 KIŠ heading).
```

### Notes / uncertain words
The equid sign is KIŠ (rev. i 1). Englund, 'The Smell of the Cage', CDLJ 2009:4, n. 29, lists 68 administrative attestations of KIŠ and cites 'the numerous donkey texts edited by Monaco 2007 (CUSAS 1): nos. 31-40'; this tablet is CUSAS 1 36. SAL and KUR~a in these Schøyen texts are jennies and jacks (Englund, same article). U4×N57 age classes: Englund calls 1N57×U4 'one year'; in CUSAS 1 40 the one-year-olds may be further qualified as AMAR, 'a general designation of young animals'.
Arithmetic: the obverse totals 18 (2 BAR + 1 DUB + 5 SAL + 1 ŠA3 + [2] U4×3 + 2 U4×2 + 5 AMAR U4×1). The reverse breaks the same 18 down three ways (18 KIŠ; 2 MUN + 16 |DU8~c×AMAR| U2; 2 MUN + 15 SAL + 1 KUR). The arithmetic is certain, but obv. ii 3 '[2]' is an editor's restoration, possibly made from these totals, so the check is partly circular (reviewer, medium). Rev. col. iv '10 UDU' stays outside this pattern and is unexplained.
BAR, DUB, ŠA3 and |DU8~c×AMAR| U2 remain unidentified and are left untranslated. For MUN~a1, Englund suggests in slave accounts that it 'is likely to represent some sort of accounting (rationing?) period'; whether it means the same here is a reviewer guess (low) and is not used as a translation. NAM2 ERIN is untranslated (low). The ATF header says '#atf: lang qpc', while the CDLI catalogue says Sumerian.

### Revised after review (2026-12-03)
Confidence raised from Low to Low-medium. KIŠ identified as the donkey sign (Englund 2009, high). SAL/KUR rendered jenny/jack; age classes confirmed. Reverse now presented as three cross-checked totals of 18 donkeys. 10 sheep still unexplained. BAR, DUB, ŠA3, |DU8~c×AMAR| U2 left untranslated; MUN period-sense kept only as a flagged reviewer guess.


## P324355 — CUSAS 03, 0782
- CDLI: https://cdli.earth/artifacts/324355 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/324355)
- One-line description: Ur III Garšana leather/textile receipt: boots, sandals and sashes received by a barber, Šu-Ninisina, from Adad-illat.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Garšana (mod. uncertain)
- Genre: Administrative — Shu-Ninisina received a variety of waterproofed leather goods from Adad-illat.
- Museum no.: CUNES 49-15-349 (Department of Near Eastern Studies, Cornell University, Ithaca, New York, USA)
- Dimensions: 67.0 x 54.0 x 25.0 mm (H x W x T)
- Date (CDLI): Ibbi-Suen.02.04.00
- Publications: CUSAS 3 782 (primary); CUSAS 6, p.405-454 p. 432 (history)
- Images: /workspace/sumerian-tablets/P324355/P324355.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Medium**
- Categories: Receipts & Transactions

### Plain English
```
Šu-Ninisina the barber received, from Adad-illat, two fine garments of an uncertain black-head type, two pairs of multicoloured felt boots for Šu-Kabta, one pair of sandals in dyed leather that may be turquoise-green, a pair of perhaps reddish felt for Šu-Kabta, one pair of cloth sandals for Šu-Kabta with the rest of that line broken, one further pair of sandals with the description broken, and two sashes set with the same dyed material, perhaps associated with a person named Duba. The tablet carries a seal impression. The month is Ubi-gu, the fourth month. The year is the one in which the priest of Inanna of Uruk was chosen by omen, the 2nd year of King Ibbi-Suen. The seal names Šu-Ninisina, son of Ibšu, the rest of the father’s name uncertain, servant of Šu-Kabta.
```

### Transliteration (CDLI ATF)
```
&P324355 = CUSAS 03, 0782 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) tug2 sag-ge6 saga# 
2. 2(disz) {kusz}suhub2 tug2 du8-a gun3-a szu-kab-ta2 e2-ba-an 
3. 1(disz) {kusz}e-sir2 du8-szi-[a] 
4. tug2 du8-a-su4-a szu-kab-[ta e2]-ba-an 
5. 1(disz) {kusz}e-sir2 tug2 [...] szu-kab-ta2 e2-[ba-an] 
@reverse 
1. 1(disz) {kusz}e-sir2# [...] e2-ba-an 
2. 2(disz) tug2 ib2-la2 aktum2 du5?-ba du8-szi-a gar-ra 
$ blank space 
# seal impression 
3. ki {d}iszkur-illat-ta 
4. szu-{d}nin-isin2 szu-i 
5. szu ba-ti 
6. iti u5-bi2-gu7 
7. mu [en {d}]inanna# unu{ki}-ga masz2#-e# i3-[pa3] 
@seal 1 
1. szu-{d}nin-isin2{si} 
2. dumu ib-szu-x 
3. ARAD2 szu-kab-ta2
```

### Tentative translation
```
Obv. 1. 2 'black-head'(?) garments (tug2 sag-ge6), fine quality;
2. 2 (pairs of) suhub-boots, (with) felt (tug2 du8-a), multicoloured, (for) Šu-Kabta, pair(s);
3. 1 (pair of) dušia-coloured (dyed, turquoise-green?) leather sandals,
4. (with) reddish(?) felt, (for) Šu-Kabta, pair;
5. 1 (pair of) sandals, cloth [...], (for) Šu-Kabta, pair.
Rev. 1. 1 (pair of) sandals [...], pair;
2. 2 aktum-sashes (tug2 ib2-la2 aktum2), ... (du5?-ba; reviewer suggestion, low: possibly the personal name Duba), set with dušia.
(seal impression)
3. From Adad-illat
4. Šu-Ninisina, the barber,
5. received.
6. Month: Ubi-gu (month iv).
7. Year: "the en-priest(ess) of Inanna of Uruk was chosen by omen" (= Ibbi-Suen 2).
Seal: Šu-Ninisina, son of Ibšu-x(?), servant of Šu-Kabta.
```

### Notes / uncertain words
e2-ba-an = 'a pair' (ePSD2 eban). tug2 du8-a = 'felt' (ePSD2 tugdua [FELT], verified 2026-12-03); a fuller is a different word (azlag). {kuš}e-sir2 du8-ši-a rendered 'dušia-coloured (dyed, turquoise-green?) leather sandals' from ePSD2 dušia, 'a stone, turquoise?, quartz?, chlorite; turquoise green; dyed leather' (reviewer, medium). 'tug2 sag-ge6' stays unexplained (ORACC leaves it unlemmatized); keep the '(?)'. 'du5?-ba': ORACC lemmatizes it as a personal name, Du5-ba; 'for/of Duba' is a reviewer suggestion (low). 'su4-a' = red/brown (ORACC su). Šu-Kabta is the head of the Garšana estate; whether items are 'for' him or 'of the Šu-Kabta type' is my interpretation. The year matches Ibbi-Suen 2b (CDLI wiki). Gist agrees with CDLI's own genre note ('Shu-Ninisina received a variety of waterproofed leather goods from Adad-illat').

### Revised after review (2026-12-03)
tug2 du8-a changed from 'fulled cloth' to 'felt' (ePSD2 tugdua, high). du8-ši-a sandals now 'dušia-coloured (dyed, turquoise-green?) leather'. du5?-ba noted as a possible personal name Duba (reviewer suggestion, low). Confidence stays Medium.


## P144033 — SAT 2, 0833
- CDLI: https://cdli.earth/artifacts/144033 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/144033)
- One-line description: Ur III Umma barley account: 32 gur 2 barig of barley from the 'new mill house', itemised by sealed receipts.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 00367 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.04.03.00 (us2 year)
- Publications: SAT 2 833 (primary)
- Images: /workspace/sumerian-tablets/P144033/P144033.jpg  (_l = lineart, _d = detail photo)
- **Confidence: High**
- Categories: Accounts & Inventories

### Plain English
```
There are three sealed lots of 10 gur of barley, under Šara-zame, Lu-balasaga, and Lugal-emahe, the first of them in the royal gur. Muša is named, and Šara-zame has a further 2 gur 2 barig. The total is 32 gur 2 barig of barley from the new mill house. The month is Šekaragala. The year is the year after the throne of Enlil was fashioned, the 4th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P144033 = SAT 2, 0833 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) sze gur lugal 
2. kiszib3 {d}szara2-za-me 
3. 1(u) sze gur 
4. kiszib3 lu2-bala-saga 
5. 1(u) sze gur 
6. kiszib3 lugal-e2-mah-e 
@reverse 
1. mu-sza 
2. 2(asz) 2(barig) gur {d}szara2-za-me 
3. szunigin 3(u) 2(asz) 2(barig) sze gur 
4. e2-kikken gibil-ta 
5. iti sze-kar-ra-gal2-la 
6. mu us2-sa gu-za {d}en-lil2-la2 ba-dim2
```

### Tentative translation
```
Obv. 1. 10 gur of barley (royal gur),
2. sealed document of Šara-zame;
3. 10 gur of barley,
4. sealed document of Lu-balasaga;
5. 10 gur of barley,
6. sealed document of Lugal-emahe;
Rev. 1. Muša (personal name);
2. 2 gur 2 barig: Šara-zame.
3. Total: 32 gur 2 barig of barley,
4. from the new mill house (e2-kikken gibil).
5. Month: Še-kar-ra-gal2-la.
6. Year after: "the throne of Enlil was fashioned" (= Amar-Suen 4).
```

### Notes / uncertain words
Arithmetic checks: 10+10+10+2;2 = 32 gur 2 barig. Rev. 1 'mu-sza' is read as the personal name Mu-ša (ORACC lemmatization Mu.ša; reviewer, medium); it may belong with the previous kišib entry or stand alone. 1 gur (royal) = 300 sila (~300 litres); 1 barig = 60 sila (CDLI wiki). e2-kikken = mill (ePSD2 ekinkin). The month še-kar-ra-gal2-la is Umma month 3; the year is Amar-Suen 4a (CDLI wiki).

### Revised after review (2026-12-03)
Confidence raised from 'High (except one word)' to High. Previously untranslated 'mu-sza' now treated as the personal name Muša (ORACC; reviewer, medium). Arithmetic and metrology confirmed.


## P136173 — UDT 042
- CDLI: https://cdli.earth/artifacts/136173 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/136173)
- One-line description: Ur III Girsu wool balance account (Amar-Suen 1): wool weighed with the 'great stone' and converted, plus deficits, for Girsu, Kinunir/Nigin and Guabba.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: NBC 00042 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.01.00.00
- Publications: Fs Hirsch = WZKM 86, p.143-150 p. 148 (citation); UDT 042 (primary); CBCY 3 p. 007, NBC 00042 (citation)
- Images: /workspace/sumerian-tablets/P136173/P136173.jpg, /workspace/sumerian-tablets/P136173/P136173_l.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Medium**
- Categories: Accounts & Inventories

### Plain English
```
This is a wool account for three districts. Each district lists wool weighed by the great stone, a surcharge at a fixed rate per talent, the amount added, the total weighed out, and what was still owed. The deficits include wool owed by shepherds, sheep that may be from the stockyard, lambs not plucked last year, wool of fat-tailed sheep still on hand, and sheep of the chief herdsmen.

At Girsu, for the shepherds and Lu-Ningirsu, 280 talents 35 minas were weighed. Adding 27 talents 57 minas, at a stated rate of 5 and 5/6 minas and 2½ shekels per talent, gives 308 talents 32 minas weighed out. The deficit is 12 talents 50 and 1/3 minas.

At Kinunir and Nigin, 30 talents 8 minas plus 3 talents 3 minas, at 6 minas 4 shekels per talent, gives 33 talents 11 minas. The wool still owed is 7 talents 56 and 1/3 minas.

At Guabba, 304 talents 37 minas plus 27 talents 2 minas, at 5 minas 19½ shekels per talent, gives 331 talents 39 minas. The deficit is 6 talents 48 minas, and unplucked lambs account for 21 talents 32 and 2/3 minas.

The grand totals are perhaps 673 talents 22 minas weighed out, 29 talents 52 and 2/3 minas of wool still owed, 36 talents 3 and 1/3 minas of lamb wool, 1 talent 58 minas still owed for the stockyard sheep, and 741 talents 15 minas overall. The year is the year Amar-Suen became king, his first year.
```

### Transliteration (CDLI ATF)
```
&P136173 = UDT 042
#atf: lang sux
@tablet
@obverse
@column 1
1. 4(gesz2) 1(u) 7(asz) gu2 2(u) 5(disz) ma-na siki
2. sipa-me
3. 2(u) 3(asz) gu2 1(u) ma-na
4. udu na-gab2-tum
$ blank space
5. [4(gesz2) 4(u)] gu2 3(u) 5(disz) [ma-na] siki-gi
6. [na4]-mah-ta
7. [gu2-na] 5(disz) 5/6(disz) ma-na [...] 2(disz) 1/2(disz) gin2-ta
8. sag-bi 2(u) 7(asz) gu2 5(u) 7(disz) ma-na siki
9. 5(gesz2) 8(asz) gu2 3(u) 2(disz)
10. ba-la2
11. 1(u) 2(asz) gu2 5(u) 1/3(disz) ma-na siki la2-ia3
@column 2
1. 1(u) 1(asz) gu2 7(disz) 1/3(disz)? [ma-na] sila4 nu-ur4 im-[ma]
2. sipa-me
3. 1(u) 8(disz) ma-na siki la2-ia3 udu u2-du-lu
4. 1(gesz2) la2 1(disz) udu la2-ia3
5. siki-bi 2(asz) gu2 la2 2(u) ma-na
6. lu2-{d}nin-gir2-su
$ blank space
7. la2-ia3-am3
8. sza3 gir2-su{ki}
9. 3(u) gu2 8(disz) ma-na siki
10. na4-mah-ta
11. gu2-na 6(disz) ma-na 4(disz) gin2-ta
12. sag-bi 3(asz) gu2 3(disz) ma-na
13. 3(u) 3(asz) gu2 1(u) 1(disz)
14. ba-la2
15. 7(asz) gu2 5(u) 6(disz) 1/3(disz) ma-na siki-bi
@reverse
@column 1
1. 2(asz) gu2 siki udu gukkal gub-ba
2. 3(asz) gu2 2(u) 3(disz) 1/3(disz) ma-na sila4 nu-ur4 im-ma
$ blank space
3. la2-ia3-am3
4. sza3 ki-nu-nir{ki} nigin6{ki}
5. 5(gesz2) 4(asz) gu2 3(u) 7(disz) ma-na siki
6. na4-mah-ta
7. gu2-na 5(disz) ma-na 1(u) 9(disz) 1/2(disz) gin2-ta
8. sag-bi 2(u) 7(asz) gu2 2(disz) ma-na
9. 5(gesz2) 3(u) 1(asz) gu2 4(u) la2 1(disz)
10. ba-la2
11. 6(asz) gu2 4(u) 8(disz) ma-na siki la2-ia3
@column 2
1. 2(u) 1(asz) gu2 3(u) 2(disz) 2/3(disz) ma-na sila4 nu-ur4 im-ma
$ blank space
2. la2-ia3-am3
3. sza3 gu2-ab-ba{ki}
$ blank space
4. szunigin 2(gesz'u) 3(asz) gu2 2(u) 2(disz) ma-na siki
5. ba-la2
6. szunigin 2(u) 9(asz) gu2 5(u) 2(disz) 2/3(disz) ma-na siki la2-ia3
7. szunigin 3(u) 6(asz) gu2 3(disz) 1/3(disz) ma-na siki sila4
8. szunigin 2(asz) gu2 la2 2(disz) ma-na siki udu la2-ia3 na-gab2-tum
9. la2-ia3-am3
10. 1(gesz'u) 2(gesz2) 2(u) 1(asz) gu2 1(u) 5(disz)
11. mu {d}amar-{d}suen lugal
```

### Tentative translation
```
Summary of structure (full line-by-line rendering is in the notes):
For each of three districts the tablet lists (a) wool weighed 'by the great stone' (na4-mah-ta), (b) a surcharge at a fixed rate per talent (gu2-na ... -ta), (c) 'its capital/addition' (sag-bi) and (d) the converted total 'weighed out' (ba-la2), then (e) deficits (la2-ia3): wool still owed by shepherds, by nagabtum (stockyard?) sheep, 'lambs not plucked last year' (sila4 nu-ur4 im-ma), 'wool of standing fat-tailed sheep', sheep of the chief herdsman(s) (udu u2-du-lu), etc. Each block ends with its own label 'la2-ia3-am3 / sza3 X':
- Girsu (shepherds + Lu-Ningirsu): 280 talents 35 minas weighed -> +27 talents 57 minas (stated rate 5 5/6 minas 2½ shekels per talent; see notes) -> 308 talents 32 minas weighed out; deficit 12 talents 50 1/3 minas.
- Kinunir and Nigin: 30 talents 8 minas -> +3 talents 3 minas (rate 6 minas 4 shekels) -> 33 talents 11 minas; deficit wool 7 talents 56 1/3 minas.
- Guabba: 304 talents 37 minas -> +27 talents 2 minas (rate 5 minas 19½ shekels) -> 331 talents 39 minas; deficit 6 talents 48 minas; unplucked lambs 21 talents 32 2/3 minas.
Grand totals: weighed out (673?) talents 22 minas; deficit wool 29 talents 52 2/3 minas; lamb wool 36 talents 3 1/3 minas; nagabtum-sheep deficit 1 talent 58 minas; overall 741 talents 15 minas. Year: Amar-Suen (became) king (= AS 1).
```

### Notes / uncertain words
District labels: each block ends with 'la2-ia3-am3 / sza3 X'. The previous draft assigned the labels one block too late (leaving Guabba empty). Following the ATF line order, block 1 (280;35 to 308;32, deficits incl. Lu-Ningirsu) is Girsu; block 2 (30;08 to 33;11) is Kinunir and Nigin; block 3 (304;37 to 331;39) is Guabba, whose label follows it directly (reviewer, medium-high). The block-1 restoration [4(gesz2) 4(u)] gu2 35 ma-na = 280;35 is confirmed by 257;25 (shepherds) + 23;10 (nagabtum sheep) (arithmetic, high).
Surcharge rates: 30;08 × 6;04 ≈ 3;03 and 304;37 × 5;19.5 ≈ 27;02 both check (high). The earlier note that 280.6 × 5.83 ≈ 27 talents was wrong: 280;35 × 5;52.5 minas/talent (= 5 5/6 minas 2½ shekels) = 27;28, not the written 27;57. The written surcharge implies about 5 minas 58½ shekels per talent. Obv. i 7 has a gap ('5 5/6 ma-na [...] 2 1/2 gin2'); a reviewer suggestion (low / guess) is that an 8-shekel figure in that gap would fit. Open problem.
Deficit-wool total (rev. ii 6, 29;52⅔) is now explained: 12;50⅓ + 7;56⅓ + 6;48 = 27;34⅔; adding the 2 talents of gukkal wool (rev. i 1) and the 18 minas for the udu u2-du-lu (obv. ii 3) gives exactly 29;52⅔ (arithmetic, high).
Nagabtum-sheep deficit: the total (rev. ii 8) '2 gu2 la2 2(disz) ma-na' = 1;58 equals 59 sheep (obv. ii 4) × 2 minas. But the ATF at obv. ii 5 reads '2(asz) gu2 la2 2(u) ma-na' = 1;40. Either the ATF misreads 2(disz) as 2(u), or the scribe made an error. Collate. Open problem (discrepancy: medium; cause: low).
Grand total of 'ba-la2' (rev. ii 4): the ATF '2(gesz'u) 3(asz)' = 1203 talents. The three blocks sum to 673;22 = 1(gesz'u) 1(gesz2) 1(u) 3(asz). The minas (22) match. The UDT copy marks several erasures, including one line labelled 'written upon an erasure'; the reviewer could not map that line number to the ATF with certainty. Keep flagged (discrepancy: medium; cause: low).
Final line 741;15: 673;22 + 29;52⅔ + 36;03⅓ + 1;58 = 741;16, one mina more than written. It would match exactly if the ba-la2 total were 673;21. Unresolved (medium).
Terms: 'na-gab2-tum' — ePSD2 nagabtum 'stockyard?, a place for fattening livestock?' (reviewer, medium; earlier Akk. nakkamtum / storehouse withdrawn). 'udu u2-du-lu': ORACC reads udul 'chief herdsman', so 'sheep of the chief herdsman(s)' (reviewer, medium). 'siki-gi' left as 'siki-gi wool' (ORACC sikigi, a wool category; low). 'na4-mah-ta' = 'by the great (stone) weight' (ORACC). 'sila4 nu-ur4 im-ma': ur4 'to pluck' + imma 'last year'. 1 talent = 60 minas ~ 30 kg, so ~741 talents is ~22 tonnes of wool.

### Revised after review (2026-12-03)
Confidence lowered from Medium-high to Medium because of remaining grand-total problems and a rate that does not check. District labels shifted by one block (Girsu / Kinunir-Nigin / Guabba). Wrong surcharge approximation corrected; deficit-wool total now explained. Nagabtum-sheep 1;58 vs 1;40 and the ba-la2 1203 vs 673;22 figures, and the 1-mina grand-total offset, stay flagged. Terms updated (nagabtum; udu u2-du-lu). The '8 shekels in the gap' idea is a reviewer suggestion (low).


## P108881 — DAS 114
- CDLI: https://cdli.earth/artifacts/108881 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/108881)
- One-line description: Ur III Girsu ration list: beer, bread and oil for three armed men (lu2 gištukul).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: AO 27351 (Louvre Museum, Paris, France)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.09.09.00
- Publications: DAS 114 (primary)
- Images: /workspace/sumerian-tablets/P108881/P108881.jpg, /workspace/sumerian-tablets/P108881/P108881_l.jpg  (_l = lineart, _d = detail photo)
- **Confidence: High**
- Categories: Accounts & Inventories

### Plain English
```
Three armed men each received 2 sila of beer, 2 sila of bread, and 2 shekels of oil. A shekel here is a small capacity measure, one sixtieth of a sila, about a thirtieth of a litre. The men are Kalkala, perhaps En-ugin-e, and Ursasa. The month is Mušudu, the ninth month at Girsu. The year is the one in which the priestess of Nanna at Gaeš was installed, the 9th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P108881 = DAS 114 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) sila3 kasz 
2. 2(disz) sila3 ninda 
3. 2(disz) gin2 i3 
4. kal-kal-a lu2 {gesz}tukul# 
5. 2(disz) sila3 kasz 
6. 2(disz) sila3 ninda 
7. 2(disz) gin2 i3 
@reverse 
1. en-u4-gin7-e3 lu2 {gesz}tukul 
2. 2(disz) sila3 kasz 
3. 2(disz) sila3 ninda 
4. 2(disz) gin2 i3 
5. ur5-sa6-sa6 lu2 {gesz}tukul 
6. iti mu-szu-du7 
7. mu en ga-esz ba-hun
```

### Tentative translation
```
Obv. 1. 2 sila of beer,
2. 2 sila of bread,
3. 2 shekels of oil (capacity shekels: 1 gin2 = 1/60 sila, about 1/30 litre):
4. Kalkala, armed man (lit. 'man of the weapon');
5-7. 2 sila beer, 2 sila bread, 2 shekels oil:
Rev. 1. En-u-gin-e(?), armed man;
2-4. 2 sila beer, 2 sila bread, 2 shekels oil:
5. Ursasa, armed man.
6. Month: Mu-šu-du7 (Girsu month 9).
7. Year: "the en-priestess (of Nanna) of Gaeš was installed" (= Amar-Suen 9).
```

### Notes / uncertain words
Standard Girsu 'messenger text' type. The oil measure is a capacity shekel (CDLI wiki ur_iii_metrological_systems: gin2 under units of capacity, × 60 = sila3), so about 0.0166 litre, not a weight shekel. (The wiki prints '0,166 l', which is a misprint for about 0.0166 l.) The year is the short form of Amar-Suen 9c, 'en-{d}nanna-… en {d}nanna ga-eš{ki}/kar-zi-da{ki}-ka … ba-hun' (CDLI wiki), hence 'en-priestess (of Nanna) of Gaeš' (reviewer, medium-high; confirmed against the wiki 2026-12-03). Month mu-šu-du7 = Girsu month 9 (CDLI wiki lagash_ii_calendar). 'lu2 {geš}tukul' = soldier (ePSD2 lutukul). The middle personal name 'en-u4-gin7-e3' ('the lord came out like the day/sun') is read as a name; its normalisation is uncertain. 1 sila ~ 1 litre.

### Revised after review (2026-12-03)
Confidence stays High. Oil shekels identified as capacity units (~1/30 litre). Year wording changed from 'en-priest of Gaeš' to 'en-priestess (of Nanna) of Gaeš' (Amar-Suen 9c). Month identified as Girsu month 9.


## P227866 — CBS 02137
- CDLI: https://cdli.earth/artifacts/227866 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/227866)
- One-line description: Old Babylonian Nippur school tablet: excerpts of the lexical list 'OB Lu' (Sumerian titles and professions).
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Lexical — Obv: OB Lú; Rev: OB Lú Exercise tablet (Sum. ideogram).  Rev. OB Proto lu. Obv. Forer. Hh I-II/ana itti#u? Jon Taylor: this is P-Lu2: sagi (written without SILA//3). 1   #u-du//8-a 2   #u-du//8-a-gal 3   #u-du//8-a-tur 4   #u-du//8-a-lugal 5   #u-du//8-a-na-TUR?-na 6   #u-du//8
- Museum no.: CBS 02137 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Images: /workspace/sumerian-tablets/P227866/P227866.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Medium-high**
- Categories: School Work; Scholarly/Lexical Texts

### Plain English
```
This is a list of job titles, one name to a line, not a continuous text. It includes a cupbearer, a chief cupbearer, a junior cupbearer, a royal cupbearer, the cupbearer of the crown prince, the cupbearer of the en-priest, the cupbearer of the ereš priestess, and the cupbearer of the army, then a watchman in two spellings, a doorkeeper, a chief doorkeeper, and a house doorkeeper.

It goes on to secretaries or ministers of the doorkeeper, perhaps, of the couriers, of the courier, of the Amorites, of the governor, and of the temple administrator, then an official called the bronze-holder, a chief of the assembly and a counsellor whose usual translations are not secure, an expert of the assembly, a chair-bearer, a commissioner named twice, again with an insecure translation, and an obscure title, reed of the right side.

Next come the governor of Nippur, if that reading is right, the governor, the temple administrator, the master craftsman, a broken title, and government auditors of the king, the palace, the palace gate, perhaps the great gate, the larder, the weaving house, and the fattening house, the last named twice.

Then six broken scribe titles, one obscure scribe title, a scribe of votive offerings, perhaps a scribe of the inspection, a scribe of craft or knowledge, a field scribe, a cadastral official whose translation is conventional, and perhaps a trusted official.

It ends with an official who may be the chief barber, named twice, a broken title, a courtier, a palace servant, a bodyguard, an official whose title is only conventional, another profession, a barber, and the royal barber.
```

### Transliteration (CDLI ATF)
```
&P227866 = CBS 02137
#atf: use lexical
#link: def A = Q000047 = OB Nippur Lu
@obverse
@column 1
1. sagiax(|SILA3.SZU.GABA.A|)#
>>A 118
2. sagiax(|SILA3.SZU.GABA.A|)#-gal
>>A 119
3. sagiax(|SILA3.SZUDU8.A|)#-tur
>>A 120
4. sagiax(|SILA3.SZUDU8.A|)#-lugal
>>A 121
5. sagiax(|SILA3.SZU.GABA.A|)#-nam-dumu-na
>>A 123
6. sagiax(|SILA3.SZU.GABA.A|)#-nam-en-na
>>A 123a
7. sagiax(|SILA3.SZU.GABA.A|)#-nam-eresz-a
>>A 124
8. sagiax(|SILA3.SZU.GABA.A|)#-ugnim#
>>A 127
9. en#-nu#-ug3#-ga#-nu-um
>>A 128
10. en#-nu#-ug3#-a
>>A 129
11. [i3]-du8
>>A 130
12. [i3-du8]-gal#
>>A 131
13. [i3-du8]-e2
>>A 133
$ broken
@reverse
@column 1
$ broken
1'. sukkal#-i3#-du8#
>>A 7
2'. sukkal#-[kasz4]
>>A 8 ?
3'. sukkal#-lu2#-[kasz4]
>>A 9
4'. sukkal#-mar#-[tu]
>>A 10
5'. sukkal#-ensi2(|PA.TE.SI|)#
>>A 11
6'. sukkal#-[sanga]
>>A 12 ?
7'. zabar(|UD.KA.BAR#|)#-dab5#
>>A 13
8'. GAL#-unken#-na#
>>A 14
9'. gal#-zu#-unken#-[na]
>>A 15
10'. ki#-ad-gi4#-[gi4]
>>A 16
11'. gu2-za-la2#
>>A 17
12'. ra#-bi#-si2#-[ka3-tum]
>>A 18
13'. ra#-bi#-si2#-ka3#-[tum]
>>A 19
14'. qa2#-nu-um a2-zi#-da
>>A 20
@column 2
$ broken
1'. [gu2-en]-na#
>>A 27
2'. ensi2(|PA.TE.SI|)#
>>A 28
3'. sanga#
>>A 29
4'. um#-mi#-a#
>>A 30
5'. x-[...]
6'. sza3#-tam#
7'. sza3#-tam-lugal#
>>A 32
8'. sza3#-tam#-e2#-gal#
>>A 33
9'. sza3#-tam#-ka2#-e2#-gal#
>>A 34
10'. sza3#-tam#-ka2?#-gal#
>>A 35
11'. sza3#-tam#-e2#-uzu#
>>A 36
12'. sza3-tam#-e2#-usz#-bar#
>>A 37
13'. sza3-tam-e2#-kuruszda#
>>A 38
14'. sza3-tam-e2#-kuruszda#
>>A 39
15'. sza3#-tam# x
>>A ?
@column 3
$ n lines traces
1'. [dub]-sar#-[...]
>>A ?
2'. dub#-sar#-[...]
>>A ?
3'. dub#-sar#-[...]
>>A ?
4'. dub#-[sar-x]
>>A ?
5'. dub#-[sar-x]
>>A ?
6'. dub#-sar#-[...]
>>A ?
7'. dub#-sar#-gal2?#-tak4#-a#
>>A 56
8'. dub#-sar#-a#-ru#-a#
>>A 57
9'. dub#-sar#-kuru7#-ak#
>>A 58
10'. dub#-sar#-umun2#-ak#
>>A 59
11'. dub#-sar#-a#-sza3#-ga#
>>A 61
12'. sa12#-du5#
>>A 62
13'. nir#-gal2?#
>>A 63
@column 4
$ broken
1'. kindagal(|GAL.(GAD&GAD.GAR&GAR)|)#
>>A 73
2'. kindagal(|GAL.(GAD&GAD.GAR&GAR)|)#
>>A 74
3'. [GAL]-KAK#
>>A 75
4'. tiru(|GAL.TE|)#
>>A 76
5'. x-x
>>A ?
6'. [dumu]-e2#-gal#-la#
>>A 79
7'. lugal#-a#-ra#-us2#-sa#
>>A 80
8'. szar2#-a-ab-du7#
>>A 81
9'. esz3-a-ab-du7
>>A 82
10'. szu#-i
>>A 83
11'. szu#-i-lugal
>>A 84
```

### Tentative translation
```
A list of Sumerian professional titles (one per line, no sentences). Obverse col. i: cupbearer; chief cupbearer; junior cupbearer; royal cupbearer; cupbearer of the crown prince(ship) (nam-dumu); cupbearer of the en-ship; cupbearer of the ereš-(priestess)ship; cupbearer of the army; watchman (ennuganum, Akkadianised form); watchman (ennuga); doorkeeper; chief doorkeeper; house doorkeeper.
Rev. col. i: sukkal (secretary / minister)-doorkeeper(?); sukkal of the courier(s); sukkal of the courier-man; sukkal of the Amorites; sukkal of the governor; sukkal of the temple administrator; bronze-holder (zabar-dab, a court/temple office; ePSD2 'an official'); chief of the assembly (gu2-en-na) (conventional; unverified); expert of the assembly; counsellor (ki-adgigi) (conventional; unverified); chair-bearer (guzala); commissioner (rabisum, an Akkadian loanword, twice) (conventional; unverified); 'reed of the right side' (qanûm a2-zi-da, obscure).
Rev. col. ii: governor of Nippur (guenna) (conventional; unverified as a title in ePSD2 this session); governor (ensi); temple administrator (sanga); master craftsman/teacher (ummia); [...]; šatam (government auditor, an administrative official); šatam of the king; of the palace; of the palace gate; of the great gate(?); of the meat house (e2-uzu, larder); of the weaving house; of the fattening house (twice).
Rev. col. iii: scribe [...] (x6); scribe 'gal2?-tak4-a' (obscure); scribe of votive offerings (a-ru-a); scribe of the inspection(?) (kuru7-ak); scribe of 'umun2' (craft/knowledge?); field scribe / surveyor (dub-sar a-sza3-ga); cadastral official (sa12-du5) (conventional; unverified); trusted official (nir-gal2?).
Rev. col. iv: kindagal official (chief barber?) (twice); [GAL]-KAK; courtier (tiru); palace servant (dumu e2-gal); bodyguard (lugal-a-ra-us2-sa); šarabdu official (conventional; unverified); ešabdu official (ePSD2 'a profession'); barber (šu-i); royal barber.
```

### Notes / uncertain words
ATF links each line to the composite OB Nippur Lu (Q000047), which made identification easier. lugal-a-ra-us2-sa = 'bodyguard' (ePSD2 lugalaʾusa, reviewer medium-high; not re-checked under that spelling this session). sukkal is better 'secretary / minister' than 'vizier' (ORACC gloss). kindagal: ePSD2 'leader, expert; an official, inspector of slaves; barber', hence 'kindagal official (chief barber?)'. šatam: ePSD2 'government auditor, an administrative official'. nam-dumu: ePSD2 'status as crown prince', which supports 'cupbearer of the crown prince(ship)'. e2-uzu = 'meat house, larder'; ummia = 'expert; master craftsman'; tiru = courtier; zabar-dab5 = 'an official'; ešabdu = 'a profession' (all ePSD2, per the review).
The following renderings were not verified in ePSD2 in the review session and are kept as '(conventional; unverified)': sa12-du5 (cadastral official), gu2-en-na / guenna as a title (ePSD2 search returned only guʾena 'assembly'), ki-ad-gi4-gi4 'counsellor', šarabdu, rabisum. Several damaged lines are unread. This is an exercise tablet, so scribal repetitions (e.g. 'rabisum' twice) are expected.

### Revised after review (2026-12-03)
Confidence now Medium-high overall (rare titles still flagged). 'Follower of the king' changed to 'bodyguard'. sukkal, kindagal, šatam and nam-dumu glosses refined. Unverified conventional titles (sa12-du5, gu2-en-na, ki-adgigi, šarabdu, rabisum) marked as such.


## P100517 — Aleppo 185
- CDLI: https://cdli.earth/artifacts/100517 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/100517)
- One-line description: Ur III Umma labour record: seven hired men cutting reeds, inspected on day 11, sealed by the scribe Lugal-kuzu.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NMSA 4197 (National Museum of Syria, Aleppo, Syria)
- Dimensions: not listed
- Date (CDLI): Šulgi.46.09.11
- Publications: Aleppo 185 (primary)
- Images: /workspace/sumerian-tablets/P100517/P100517.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Medium-high**
- Categories: Labor Records

### Plain English
```
Seven hired workers cut reeds, 20 sar each, and were paid 5 sila of barley each. The area belonged to Ur-Enlila, and the foreman was Ur-nigar. Inspected on the 11th day at the E-mah field. Sealed by Lugal-kuzu. Month: Lisi. Year: Kimaš, Hurti and their land were destroyed in one day (the 46th year of King Šulgi).
```

### Transliteration (CDLI ATF)
```
&P100517 = Aleppo 185 
#atf: lang sux 
@tablet 
@obverse 
1. 7(disz) gurusz hun-ga2 gi ku5-ra2-a 2(u) sar-ta 
2. a2 5(disz) sila3-ta 
3. GAN2 ur-{d}en-lil2-la2 
4. ugula ur-nigar{gar} 
5. gurum2 u4 1(u) 1(disz)-kam 
6. a-sza3 e2-mah 
@reverse 
1. kiszib3 lugal-ku3-zu 
$ blank space 
# seal impression 
2. iti {d}li9-si4 
3. mu ki-masz{ki} hu-ur5-ti u3 ma-da-bi u4 1(disz)-a ba-hul 
@seal 1 
1. lugal-ku3-zu 
2. dub-sar
```

### Tentative translation
```
Obv. 1. 7 hired workers, cutting reeds, 20 sar each,
2. wages 5 sila (of barley) each;
3. area (GAN2) of Ur-Enlila;
4. foreman: Ur-nigar.
5. Inspection (of/on) the 11th day (gurum2 u4 1(u) 1(disz)-kam),
6. field E-mah.
Rev. 1. Sealed document of Lugal-kuzu.
(seal impression)
2. Month: Lisi (Umma month 9).
3. Year: "Kimaš, Hurti and their land were destroyed in one day" (= Šulgi 46).
Seal: Lugal-kuzu, scribe.
```

### Notes / uncertain words
'a2 5 sila3-ta' = hire of 5 sila each (per day), standard for hired men (hun-ga2; ePSD2 huŋ). '20 sar-ta' is read as the reed area each man cut (1 sar ~ 36 m², CDLI wiki); could alternatively be a work quota. 'GAN2 ur-{d}en-lil2-la2' is kept as 'field/plot of Ur-Enlila'. ORACC's (automatic) lemmatization reads GAN2 as iku, a unit of area, but no number precedes it, so the field/plot reading remains more natural (reviewer, low / guess; flagged).
'gurum2 u4 1(u) 1(disz)-kam' is kept as 'inspection (of/on) the 11th day'. gurum2 is ePSD2 gurum [INSPECTION]; -kam marks ordinals; CDLI's date field (Šulgi.46.09.11) reads it as day 11; the parallel P128680 ('gurum2 ak u4 1(disz)-kam', CDLI date day 01) reads the same way (reviewer, medium-high). The alternative '11 days of work' is not supported by the -kam ordinal and is dropped. Month {d}li9-si4 = Umma month 9; year = Šulgi 46 short form (CDLI wiki).

### Revised after review (2026-12-03)
Confidence stays Medium-high. 'Day 11' reading upheld; the '11 days' alternative is dropped. GAN2 kept as 'field/plot of Ur-Enlila' and flagged. Month identified as Umma month 9.


## P113242 — MVN 01, 209
- CDLI: https://cdli.earth/artifacts/113242 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/113242)
- One-line description: Ur III Umma receipt: fish oil and big cheese(s) received by Nur-ili.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: MW 090 (Museum Forum der Völker (Völkerkundemuseum der Franziskaner), Werl, Germany)
- Dimensions: not listed
- Date (CDLI): Ibbi-Suen.03.12.00
- Publications: MVN 1 209 (primary)
- Images: /workspace/sumerian-tablets/P113242/P113242.jpg, /workspace/sumerian-tablets/P113242/P113242_l.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Medium-high**
- Categories: Receipts & Transactions

### Plain English
```
Nur-ili received 1 and 2/3 sila of fish oil and 2 sila of big cheese. The month is Dumuzi, the twelfth month at Umma. The year is the one in which Simurrum was destroyed. That short year name could be the 3rd year of King Ibbi-Suen or the 25th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P113242 = MVN 01, 209 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) 2/3(disz) sila3 i3-ku6 
2. 2(disz) sila3 ga gal-gal 
3. nu-ur2-i3-li2 
4. szu ba-ti 
@reverse 
$ 1 line blank 
1. iti {d}dumu-zi 
2. mu si-mu-ru-um ba-hul 
$ 1 line blank
```

### Tentative translation
```
Obv. 1. 1 2/3 sila of fish oil,
2. 2 sila of 'big cheese(s)' (ga gal-gal),
3. Nur-ili
4. received.
Rev. 1. Month: Dumuzi (Umma month 12).
2. Year: "Simurrum was destroyed" (= Ibbi-Suen 3, or Šulgi 25; the short form is ambiguous).
```

### Notes / uncertain words
'ga gal-gal' is rendered 'big cheese(s)'. Sallaberger, CDOG 11 (2024), table 1 (on BPOA 7 2267), gives 'große Käse'; it appears as a dairy product next to ga-gazi and is counted separately from the fats (i3). ORACC's Ur III corpus has about 15 Umma attestations; SANTAG 6 202 counts '35 ga gal-gal' with no unit, which fits a countable solid product. ORACC itself lemmatizes it literally as ga 'milk' + gal 'big' (reviewer, medium-high). i3-ku6 = fish oil (ePSD2 iku). The month Dumuzi is Umma month 12 (CDLI wiki). The year short form 'mu si-mu-ru-um{ki} ba-hul' is also Šulgi 25b; Ibbi-Suen 3b's full form includes the king's name. CDLI dates the tablet IS 3; that is kept, with the ambiguity flagged (reviewer, medium; confirmed against the CDLI wiki 2026-12-03).

### Revised after review (2026-12-03)
Confidence stays Medium-high. 'Big milk' changed to 'big cheese(s)' (Sallaberger 2024). Year kept as Ibbi-Suen 3 but flagged as also matching Šulgi 25. Month identified as Umma month 12.


## P221384 — TSA 23
- CDLI: https://cdli.earth/artifacts/221384 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/221384)
- One-line description: Pre-Sargonic (ED IIIb) Girsu labour account, Urukagina year 1: canal-digging assignments measured in lengths, by team and by occupation.
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: MRAH O.0001 (Musées royaux d’Art et d’Histoire, Brussels, Belgium)
- Dimensions: not listed
- Date (CDLI): Urukagina_l.01.00.00
- Publications: TSA no. 23 (primary); ASJ 6, p.33-53 p. 33-53 (citation); RIAA (1925) 016 (history)
- Images: /workspace/sumerian-tablets/P221384/P221384.jpg, /workspace/sumerian-tablets/P221384/P221384_l.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Medium**
- Categories: Labor Records; History & Royal Inscriptions
### Plain English
```
Teams of men were set to dig a canal. In the first round the crews number 13, 13, 10, 13, 8, 9, and 10, each man responsible for 4 cubits, two smaller lengths, and 4 fingers. Each crew’s total length is recorded with its leader: Ur-Šerda, Inimdu, U-u, Dam-dingirmu, Šeš-ludu, Emelamsu, and Inimmanizi. Together that is 76 men and 30 ninda, 4 cubits, and one smaller length of canal work, described as the brothers who were standing, though that last phrase is uncertain.

A second round uses the same leaders for 72 and a half men, at 3 cubits each. The draft reckons their work as 217 and a half cubits, while the total written on the tablet is one reed short of that, and treats the difference as a scribal or reading problem. These are described, uncertainly, as the brothers who were seated.

Further short lengths are assigned one by one to plough leaders, perhaps a bird-catcher, Di-Utu, the farmer of the stationed field, a gardener, workshop men, a boatman, a potter, the swineherd Lugal-pa’e, Zamu in an uncertain post, a forester, Lu-šinig, perhaps a shepherd of the breeding females, a shepherd of wool sheep, the cowherds Dingir-šešmu and Lu-kurebigi, the oxherd Ur-Dumuzi, fishermen of sweet water, men of Amargiri, brewers, storekeepers, scribes, overseers of the textile workers, Malga, Šeštur in a low-confidence social status, the fuller Ur-šul, a cleaner, En-ku the animal fattener, the doorkeeper Ur-du, Kinum the chief oil-maker, Urni the man of hot water, En-ušure the man of the treasury, a cook, a cupbearer, a secretary, and Lugal-dalla the temple administrator of Pasira.

Those individual allotments total 40 ninda, 3 reeds, and 1 cubit. The grand total is 90 ninda, two smaller lengths, and 5 fingers. The canal called Ningirsu is trusted from Nippur was dug. Urukagina, king of Lagaš, at the tail end of the Ubur field, had it built for him by En-iggal the official. It is year 1.
```

### Transliteration (CDLI ATF)
```
&P221384 = TSA 23 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 1(u@c) 3(asz@c) lu2 
2. lu2 1(asz@c)-sze3 
3. kin kusz3 4(disz@t) szu-du3-a 2(disz@t) szu-si 4(disz@t)-ta 
4. i3-szi-ti 
5. kin-bi [1/2(asz@c)] esz2# kusz3 2(disz@t) szu-du3-a 1(disz@t) 
6. ur-{d}{sze3}szer7-da 
7. [1(u@c)] 3(asz@c)# lu2 
8. kin#-bi 1/2(asz@c) esz2 kusz3 2(disz@t) szu-du3-a 1(disz@t) inim-du11 
9. 1(u@c)# lu2 
10. [kin]-bi [8(disz@t)] gi 
@column 2 
1. U2-U2 
2. 1(u@c) 3(asz@c) lu2 
3. kin-bi 1/2(asz@c) esz2 kusz3 2(disz@t) szu-du3-a 1(disz@t) szesz-lu2-du10 
4. 8(asz@c) lu2 
5. kin-bi 6(disz@t) gi kusz3 2(disz@t) szu-du3-a 1(disz@t) e2-me-lam2-su3 
6. 1(u@c) la2 1(asz@c) lu2 
7. kin-bi 7(disz@t) gi kusz3 1(disz@t) inim-ma-ni-zi 
8. 1(u@c) lu2 
9. kin-bi 8(disz@t) gi 
@column 3 
1. dam-dingir-mu 
2. szu-nigin2 1(gesz2@c) 1(u@c) 6(asz@c) lu2 
3. kin-bi 3(u@c) {ninda}nindax(DU) kusz3 4(disz@t) szu-du3-a 1(disz@t) kin du3-a i7 al du3 
4. szesz gub-ba-kam 
5. 1(u@c) 2(asz@c) 1/2(asz@c) lu2 
6. lu2 1(asz@c)-sze3 
7. kin kusz3 3(disz@t)-ta 
8. i3-szi-ti 
9. kin-bi 6(disz@t) gi kusz3 1(disz@t) szu-bad 1(disz@t) ur-{d}{sze3}szer7-da 
10. 1(u@c) 3(asz@c) lu2 
@column 4 
1. kin-bi 6(disz@t) gi kusz3 3(disz@t) inim-du11 
2. 1(u@c) la2 1(asz@c) lu2 
3. kin-bi 4(disz@t) gi kusz3 3(disz@t) U2-U2 
4. 1(u@c) 2(asz@c) lu2 
5. kin-bi 6(disz@t) gi szesz-lu2-du10 
6. 7(asz@c) lu2 
7. kin-bi 3(disz@t) gi kusz3 3(disz@t) e2-me-lam2-su3 
8. 1(u@c) la2 1(asz@c) lu2 
9. kin-bi 4(disz@t) gi kusz3 3(disz@t) inim-ma-ni-zi 
10. 1(u@c) lu2 
11. kin-bi 5(disz@t) gi 
@column 5 
1. dam-dingir-mu 
2. szu-nigin2 1(gesz2@c) 1(u@c) 2(asz@c) 1/2(asz@c) lu2 
3. kin-bi 1(asz@c) 1/2(asz@c) <esz2> 5(disz@t) gi kusz3 1(disz@t) szu-bad 1(disz@t) kin du3-a 
4. szesz tusz-sza4-kam 
5. 1(disz@t) gi ur-{d}en-ki 
6. 1(disz@t) gi sag-ga2-tuku-a 
7. sag-apin-me 
8. 3(disz@t) gi dal-muszen 
9. kusz3 2(disz@t) di!-utu 
10. 8(asz@c) gi engar ki-gub 
11. 6(disz@t) gi kusz3 4(disz@t) nu-kiri6 
@column 6 
1. 6(disz@t) gi kusz3 2(disz@t) gesz-kin-ti 
2. 3(disz@t) gi ma2-lah5 
3. 2(disz@t) gi bahar2 
4. 1(disz@t) gi kusz3 2(disz@t) lugal-pa-e3 
5. sipa szah2 
6. kusz3 4(disz@t) za3-mu 
7. szagan-kesz2 
8. 2(disz@t) gi lu2 tir 
9. kusz3 4(disz@t) lu2-{gesz}szinig 
10. 3(disz@t) gi sipa szaganx(AMA){sza:gan} 
@reverse 
@column 1 
1. 2(disz@t) gi kusz3 3(disz@t) sipa udu siki-ka 
2. 1(disz@t) gi kusz3 2(disz@t) dingir-szesz-mu 
3. 1(disz@t) gi kusz3 2(disz@t) lu2-kur-re2-bi2-gi4 
4. unu3-me 
5. kusz3 4(disz@t) ur-{d}dumu-zi 
6. sipa gu4 
7. 2(disz@t) gi u2-du 
8. 2(asz@c) gi e2-i3-gara2-su3 
9. szu-ku6 a du10-ga-me 
10. 2(disz@t) gi kusz3 4(disz@t) 
@column 2 
1. amar-giri16{ki} 
2. 1(disz@t) gi kusz3 2(disz@t) i3-li2-be6-li2 
3. lu2 lungax(|BIxNIG2|)-me 
4. 1(disz@t) gi kusz3 2(disz@t) masz-da3 
5. 1(disz@t) gi kusz3 2(disz@t) ur-tul2!-sag 
6. agrig-me 
7. 1(disz@t) gi kusz3 2(disz@t) a-ba-sa2 
8. 1(disz@t) gi U2-U2 
9. dub-sar-me 
10. 1(disz@t) gi kusz3 2(disz@t) {d}nansze-da-nu-me-a 
11. 1(disz@t) gi geszgal-si 
12. ugula ki siki-ka-me 
13. 1(disz@t) gi kusz3 2(disz@t) en-na-u4-mu 
14. 1(disz@t) gi kusz3 2(disz@t) 
@column 3 
1. ma-al-ga 
2. 1(disz@t) gi kusz3 2(disz@t) szesz-tur 
3. lu2 igi-nigin2-me 
4. 2(disz@t) gi kusz3 4(disz@t) ur-szul 
5. azlag3 
6. 1(disz@t) gi kusz3 3(disz@t) gab2-dan6 
7. kusz3 4(disz@t) en-ku3 
8. kuruszda 
9. kusz3 4(disz@t) ur-du6 
10. i3-du8 
11. kusz3 2(disz@t) ki2-num 
12. ka-szagan 
13. kusz3 1(disz@t) ur2-ni 
14. lu2 a kum2 
15. kusz3 2(disz@t) en-uszur3-re2 
16. lu2 e2-nig2-ka 
@column 4 
1. 1(disz@t) gi kusz3 3(disz@t) muhaldim 
2. kusz3 5(disz@t) sagi 
3. kusz3 2(disz@t) sukkal 
4. 1/2(asz@c) esz2 lugal-dalla 
5. sanga pa5-sir2-ra{ki} 
6. szu-nigin2 4(u@c) {ninda}nindax(DU) 3(disz@t) gi kusz3 1(disz@t) kin du3-a 
7. {gesz}har-kam 
@column 5 
1. [gu2-an]-sze3 [1(gesz2@c) 3(u@c)] {ninda}nindax(DU) [szu-du3]-a 2(disz@t) szu-si 5(disz@t) kin# du3-a 
2. i7# al du3 [{d}]nin-gir2-su-nibru{ki}-[ta-nir]-gal2 
3. [URU]-KA-gi-na 
4. lugal 
5. lagasz{ki}-ke4 
6. kun GAN2 ubur2-ra-ka 
7. en-ig-gal 
8. nu-banda3 
@column 6 
1. mu-na-du3 1(|ASZxDISZ@t|)
```

### Tentative translation
```
Summary (the tablet is long and highly technical):
Obv. col. i-iii: Teams of men (13, 13, 10, 13, 8, 9, 10...) are each assigned a length of canal work at a rate 'per man' (lu2 1-še3 ... -ta) of 4 cubits, 2 šu-du3-a, 4 fingers each (= 4.8 cubits), with the team total ('its work', kin-bi, given in eš2 / ninda / gi / cubits / šu-du3-a) and the team leader's name (Ur-Šerda, Inimdu, U2-U2, Dam-dingirmu, Šeš-ludu, Emelamsu, Inimmanizi). Subtotal: 76 men, work 30 ninda 4 cubits 1 šu-du3-a (= 364⅓ kuš3, the sum of the seven teams), 'canal work hoed' — '(of the) brothers standing(?)' (šeš gub-ba-kam).
Col. iii-v: a second round: 72 1/2 men, rate 3 cubits each, same leaders. The seven teams at 3 kuš3 sum to 217½ kuš3 (= 18 ninda 1½ kuš3). The written subtotal, '1 1/2 eš2 5 gi 1 cubit 1 šu-bad' (šu-bad = half-cubit), equals 211½ kuš3, exactly 1 gi short; CDLI also inserted '<esz2>' editorially. Flagged as a scribal or reading problem. '(of the) brothers seated(?)' (šeš tuš-ša4-kam).
Col. v-rev. col. iv: individual allotments by person and occupation: plough-leaders (sag-apin), a bird-catcher (dal-mušen; reviewer suggestion, medium-low), Di-Utu, farmer of the ki-gub field, gardener, (men of) the workshop (gesz-kin-ti), boatman, potter, swineherd (Lugal-pa'e), Zamu the szagan-kesz2(?), forester (lu2 tir), Lu-šinig, perhaps shepherd of the breeding females (sipa szaganx(AMA){sza:gan}; reviewer suggestion, low; formerly 'herder of the šagan-asses(?)'), shepherd of wool sheep, Dingir-šešmu & Lu-kurebigi (cowherds, unu3), oxherd Ur-Dumuzi, fishermen of sweet water, (men of) Amargiri, brewers (lu2 lunga), storekeepers (agrig), scribes, overseers of the textile workers (ugula ki siki-ka-me), Malga, Šeštur (lu2 igi-nigin2, ePSD2/ORACC 'a social status'; low), fuller Ur-šul, the cleaner (gab2-dan6; reviewer suggestion, medium; formerly treated as the name Gabdan), En-ku the (animal) fattener (kuruszda; not a leather-worker), doorkeeper Ur-du, Kinum the chief oil-maker (ka-szagan; reviewer, medium-high), Urni 'man of hot water', En-ušure 'man of the treasury', cook, cupbearer, sukkal, Lugal-dalla the sanga of Pasira.
Rev. col. iv: Total: 40 ninda 3 gi 1 cubit of work done (= 499 kuš3, matching the individual allotments), (as) the {geš}har.
Rev. col. v-vi: Grand total (gu2-an-še3): 90 ninda, 2 šu-du3-a, 5 fingers of work done. (The restoration [1(gesz2) 3(u)] = 90 is confirmed: 364⅓ + 217½ + 499 = 1080⅚ kuš3 = 90 ninda 2 šu-du3-a 5 šu-si; this only works with round 2 at the computed 217½, which supports flagging the written 211½.) The canal "Ningirsu is trusted from Nippur" was dug (hoed); Urukagina, king of Lagaš, at the tail-end (kun) of the Ubur field — En-iggal, the nu-banda (official) — built it for him (mu-na-du3). Year 1.
```

### Notes / uncertain words
Units (ED Lagaš length system): eš2 'rope' = 10 ninda; 1 ninda = 2 gi = 12 cubits (kuš3); šu-du3-a ~ 1/3 cubit; šu-bad = half-cubit (ORACC zipah); šu-si = finger. 'gu2-an-še3' = 'grand total' (ePSD2/ORACC guʾanše [TOTAL], verified 2026-12-03), not 'up to the bank'. 'i3-szi-ti' is a verbal form (ORACC teŋ4 'to approach' with the -ši- prefix), not a noun 'team/group'; it is left untranslated (reviewer, low). 'szesz gub-ba' vs 'szesz tusz-sza4' (two shifts? first/second?) and '{gesz}har' remain uncertain, as does szagan-kesz2. Occupation corrections from ORACC/ePSD2 are noted in the translation; lower-confidence ones are marked as reviewer suggestions. The canal name i7 {d}nin-gir2-su-nibru{ki}-ta-nir-gal2 is attested in Urukagina inscriptions. The tablet is cited in ASJ 6 (pp. 33-53), so a scholarly discussion exists, though CDLI shows no English translation. Open problem: the round-2 written subtotal is 1 gi short of the team sum, and CDLI's '<esz2>' is editorial.

### Revised after review (2026-12-03)
Confidence raised from Low-medium to Medium. Rate per man corrected to 4 cubits, 2 šu-du3-a, 4 fingers. gu2-an-še3 now 'grand total'; the 90 ninda figure restored as 90 ninda, 2 šu-du3-a, 5 fingers and arithmetically confirmed. Round-2 subtotal flagged (1 gi short). Occupations corrected: En-ku is an animal fattener, not a leather-worker; Kinum a chief oil-maker; gab2-dan6 'the cleaner' and dal-mušen 'bird-catcher' are reviewer suggestions; gesz-kin-ti = workshop; ugula ki siki-ka-me = overseers of the textile workers; sipa szaganx perhaps 'shepherd of the breeding females' (reviewer suggestion, low).

## P390138 — LB 3072
- CDLI: https://cdli.earth/artifacts/390138 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/390138)
- One-line description: Ur III Drehem disbursement: 47 cattle and 120 sheep/goats for the eššeš festival of the new moon, the bala-obligation of Šarakam, governor of Girsu.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: LB 3072 (de Liagre Böhl Collection, Netherlands Institute for the Near East, Leiden, The Netherlands)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.05.01.30
- Publications: Kultische Kalender Table 06 (history)
- Images: /workspace/sumerian-tablets/batch2/P390138/P390138.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw
- **Category: Accounts & Inventories; Receipts & Transactions**
- **Confidence: Medium-high**

### Plain English
```
The tablet disburses 3 grain-fed oxen that may be first quality, 28 more grain-fed oxen, 1 grain-fed cow, 11 oxen, 4 cows, then three broken sheep or goat entries of 44, 10, and 10, and 56 nanny goats. The edge totals are 47 cattle and 120 sheep, so the broken lines have to be sheep or goats. They were issued for the eššeš festival of the new moon, when 30 days of the month had passed, from Šulgi-ayamu, as the rotating provincial obligation of Šarakam, governor of Girsu. Lu-Baba took charge of them. The month is Maš-da-gu, the first month. The year is the one in which the high priest of Inana of Uruk was installed, the 5th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P390138 = LB 3072 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) gu4 niga sag gu4 
2. 2(u) 8(disz) gu4 niga 
3. 1(disz) ab2 niga 
4. 1(u) 1(disz) [gu4] 
5. 4(disz) [ab2] 
6. 4(u) 4(disz) [x x] 
7. 1(u) [x x] 
8. 1(u) [x x] x 
9. 5(u) 6(disz) ud5 
@reverse 
2. [esz3]-esz3 u4-sakar iti u4 3(u) ba-zal 
3. ki {d}szul-gi-a-a-mu-ta 
4. bala {d}szara2-kam ensi2 gir2-su{ki}-ka 
5. ba-zi 
6. lu2-{d}ba-ba6 i3-dab5 
7. iti masz-da3-gu7 
8. mu en-unu6-gal {d}inanna unu{ki} ba-hun 
@left 
1. 4(u) 7(disz) gu4 2(gesz2) udu
```

### Tentative translation
```
Obv. 1. 3 grain-fed oxen, first-quality oxen(?) (sag gu4),
2. 28 grain-fed oxen,
3. 1 grain-fed cow,
4. 11 [oxen],
5. 4 [cows],
6. 44 [... (sheep, kind broken)],
7. 10 [...],
8. 10 [...] ...,
9. 56 nanny-goats (ud5).
Rev. (line 1 not given in CDLI's ATF)
2. (For) the eššeš festival of the new crescent (u4-sakar), when 30 days of the month had passed,
3. from Šulgi-ayamu
4. — the bala (rotating provincial obligation) of Šarakam, governor (ensi2) of Girsu —
5. were disbursed (ba-zi);
6. Lu-Baba took charge of them (i3-dab5).
7. Month: Maš-da-gu (month 1).
8. Year: the high-priest(ess) (en) of Inana of Uruk was installed (= Amar-Suen 5).
Left edge: 47 cattle, 120 sheep.
```

### Notes / uncertain words
The edge totals check against the body: 3+28+1+11+4 = 47 cattle, and 44+10+10+56 = 120 small cattle, so the broken lines 6-8 must be sheep/goat categories. 'esz3-esz3 u4-sakar' = the eššeš festival on the day of the crescent moon (ORACC ešeš 'festival', ud-sakar 'crescent moon'). ud5 = uzud '(female) goat'; ba-zi = zig3 'rise' (disbursement); i3-dab5 'took charge' (ORACC). 'sag gu4' as 'first-quality oxen' is an interpretation — ORACC just lemmatizes saŋ 'head' — and is marked '(?)' (reviewer, low). The year is Amar-Suen 5b, 'en-unu6-gal-an-na en {d}inanna unu{ki}-ga ba-hun' (CDLI wiki); the wiki renders en here as 'en-priest'. Whether the bala phrase qualifies the disbursement (as I take it) or the source official is a standard ambiguity in Drehem texts. Published only as a table entry in 'Kultische Kalender' (history), per CDLI.

### Revised after review (2026-12-03)
Confidence stays Medium-high. Formulary, totals and year confirmed. 'sag gu4' quality sense marked '(?)'.

## P390102 — LB 3034
- CDLI: https://cdli.earth/artifacts/390102 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/390102)
- One-line description: Ur III Drehem expenditure note: two dead sheep brought into the palace, from Kalam-henagi.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: LB 3034 (de Liagre Böhl Collection, Netherlands Institute for the Near East, Leiden, The Netherlands)
- Dimensions: not listed
- Date (CDLI): Šulgi.47.02.06 (us2 year)
- Publications: none listed
- Images: /workspace/sumerian-tablets/batch2/P390102/P390102.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw
- **Category: Accounts & Inventories**
- **Confidence: High**

### Plain English
```
One sheep of the lowest grain-fed grade and one grass-fed sheep, both read here as dead, were brought into the palace. The expenditure is from Kalam-henagi, on the 6th day of the month Šešda-gu, the second month. The year is the second year after Kimaš was destroyed, the 48th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P390102 = LB 3034 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu gu4-e us2-sa 
2. 1(disz) udu u2 ba-usz2 
3. e2-gal-la ba-an-kux(KWU147) 
4. zi-ga 
@reverse 
1. ki kalam-he2-na-gi-ta 
2. iti-ta u4 6(disz) ba-ra-zal 
3. iti szesz-da-gu7 
4. mu us2-sa ki-masz{ki#} ba-hul mu us2-sa-a-[bi]
```

### Tentative translation
```
Obv. 1. 1 sheep 'following the oxen' (gu4-e us2-sa, a feed grade),
2. 1 grass-fed sheep — dead (ba-usz2),
3. were brought into the palace (e2-gal-la ba-an-kux);
4. expenditure (zi-ga)
Rev. 1. from Kalam-henagi.
2. 6 days of the month having passed,
3. month: Šešda-gu (month 2),
4. second year after "Kimaš was destroyed" (= Šulgi 48).
```

### Notes / uncertain words
Standard Drehem formulary. The year is Šulgi 48, not 47. CDLI wiki 48a: 'mu us2-sa ki-maš{ki} ba-hul mu us2-sa-a-bi: Second year after the year: Kimaš was destroyed'. 47a is the plain 'mu us2-sa ki-maš ba-hul' (confirmed against the wiki 2026-12-03). The draft English already said 'year after the year after'; the assigned year number was wrong. CDLI's catalogue date field (Šulgi.47.02.06, kept in the metadata line above) appears to be wrong on this point.
'gu4-e us2-sa': ePSD2/ORACC gudeʾusa, 'a qualification of sheep, lowest quality of grain-fed sheep'. ba-us2 'died' (ORACC uš); the palace delivery ba-an-kux = kur9 'to be brought in'. The month šeš-da-gu7 is ORACC Zahdagu. I read 'ba-usz2' as applying to both animals (a dead-animal account), but it could apply only to line 2. Kalam-henagi is the personal name of the issuing official. No publication listed on CDLI.

### Revised after review (2026-12-03)
Confidence stays High after the year-name fix. Year corrected from Šulgi 47 to Šulgi 48 (CDLI wiki 48a); CDLI's catalogue date field appears to be wrong. gudeʾusa gloss added.

## P209588 — Ontario 2, 287
- CDLI: https://cdli.earth/artifacts/209588 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/209588)
- One-line description: Ur III Umma receipt: 10 litres of barley rations from old palace barley, under the seal of Lugal-ukkene.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: ROM 925.062.285 (Royal Ontario Museum of Archaeology, Toronto, Ontario, Canada)
- Dimensions: not listed
- Date (CDLI): Šulgi.45.05.00 (us2 year)
- Publications: Ontario 2 287 (primary)
- Images: /workspace/sumerian-tablets/batch2/P209588/P209588.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
One ban, about 10 litres, of barley rations by the royal measure went to Ur-Šara and Aba-sa, under the seal of Lugal-ukkene, from old barley of the palace at the King’s Canal. Aba-sa could instead be read as a phrase rather than a name. The month is Dal, the fifth month at Umma. The year is the year after Simurrum and Lullubum were destroyed for the ninth time, the 45th year of King Šulgi. The seal names an ox-overseer, son of Lugal-nig, the rest of both names broken, and it is not certain that the seal owner is Lugal-ukkene.
```

### Transliteration (CDLI ATF)
```
&P209588 = Ontario 2, 287 
#atf: lang sux 
@tablet 
@obverse 
1. 1(ban2) sze-ba lugal 
2. ur-{d}szara2 
3. a-ba-sa6 
4. kiszib3 lugal-ukken-ne2 
5. sze sumun e2-gal i7 lugal-ta 
@reverse 
1. iti dal 
# some text moved to next line 
2. mu us2-sa si-mu-ru-um{ki} lu-lu-bu-um a-ra2 1(u) la2 1(disz)-kam ba-hul 
@seal 1 
1. [...] 
2. nu-banda3-gu4 
3. dumu lugal-nig2? 
4. [...]
```

### Tentative translation
```
Obv. 1. 1 ban2 (≈10 litres) of barley rations (sze-ba), royal (measure) (lugal),
2. Ur-Šara,
3. Aba-sa (or: 'a-ba-sa6'),
4. sealed document of Lugal-ukkene,
5. old barley of the palace, from the King's Canal (i7 lugal).
Rev. 1. Month: Dal.
2. Year after "Simurrum and Lullubum were destroyed for the 9th time" (= Šulgi 45).
Seal 1: [...], ox-overseer (nu-banda3 gu4), son of Lugal-nig2(?) [...].
```

### Notes / uncertain words
'sze-ba lugal' could be 'royal barley ration' or 'barley ration (by the) royal (measure)'. sze-ba = ORACC šeba 'grain-ration'; sze sumun = sumun '(to be) old'. Lines 2-3 are probably two recipients' names, but 'a-ba-sa6' could also be a phrase. The seal title nu-banda3-gu4 is simplified to 'ox-overseer (nu-banda3 gu4)' (ORACC nubanda 'overseer, captain' + gud 'ox'; reviewer, medium); the earlier 'overseer of the oxen-drivers' is withdrawn. The seal owner's name is broken; it is not certain that it is Lugal-ukkene. The year is Šulgi 45a short form; the month dal is Umma month 5 (CDLI wiki).

### Revised after review (2026-12-03)
Confidence stays Medium. Seal title changed from 'overseer of the oxen-drivers' to 'ox-overseer'. Month identified as Umma month 5.

## P405826 — WO 08, 160-161
- CDLI: https://cdli.earth/artifacts/405826 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/405826)
- One-line description: Old Babylonian Nippur lawsuit (Enlil-bani year): a partnership silver claim decided by the assembly of Nippur; the defendant declined the oath at Ninurta’s gate and paid.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: not listed
- Genre: Legal (SM catalogue: Edzard: lawsuit; mentions puhrum of Nippur)
- Museum no.: SM 1899.02.006 (Harvard Museum of the Ancient Near East, Harvard University, Cambridge, Massachusetts, USA)
- Dimensions: 116.0 x 50.0 x 30.0 mm (H x W x T)
- Date (CDLI): not listed
- Publications: WdO 8, p.159-177 p. 160-161 (primary)
- Images: /workspace/sumerian-tablets/batch2/P405826/P405826.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw
- **Category: Legal Texts**
- **Confidence: Medium**

### Plain English
```
Uṣi-pušqam son of Kakum and Enlil-sipa son of Lu-ursaggal claimed that they had given Ilšu-muballiṭ son of Hili-abzu two thirds of a mina of silver for a partnership, perhaps 15 shekels each. Ilšu-muballiṭ answered that they had not given him the partnership silver. The assembly of Nippur told the claimants to prove it. They could not, so the assembly assigned Ilšu-muballiṭ an oath at the gate of Ninurta. He did not swear. Because he did not swear, he paid the claimants a broken number of shekels, described uncertainly as released at the gate of the god. They then swore by the king that they would not claim against each other over the partnership in future. The witnesses are the judge Ahuni son of Lugal-banda, Bur-Adad son of Lu-Iškur, Puzur-Damu son of Ur-Enlila, Nanna-manšum son of Udumu, Iddin-Išum son of perhaps Warad-Enlil, and the scribe Dingir-danumea. The month is broken. The year is the one in which King Enlil-bani made a golden sceptre for Enlil. Two seals name Uṣi-pušqam son of Kakum, the father’s name partly broken, and Enlil-sipa son of Lu-ursaggal.
```

### Transliteration (CDLI ATF)
```
&P405826 = SM 1899.02.006 
#atf: lang sux 
@tablet 
@obverse 
1. {disz}u2-s,i2-pu-usz-qam2# dumu ka-ku-um 
2. u3 {d}en-lil2-sipa dumu lu2-ur-sag-gal#-[ke4] 
3. igi-ne-ne in-gar-re-esz 
4. 2/3(disz) ma-na ku3-babbar nam-tab-ba-sze3 
5. {disz}dingir-szu-mu-ba-li2-it, dumu hi-li-abzu-ka 
6. mu-da 1(u) 5(disz)-ta 
7. i3-szum2-mu-un-de3-en 
8. bi2-in-esz 
9. {disz}dingir-szu-mu-ba-li2-it,-e 
10. igi-ni in-gar 
11. ku3 nam-<tab>-ba-sze3 nu-mu-e#-szum2#-mu#-un-ze2-en 
12. bi2-in-du11 
13. pu-uh2-ru-um nibru{ki}-ka 
14. {disz}u2-s,i2-pu-usz-qam2 dumu# ka#-ku-um 
15. u3 {d}en-lil2-sipa-ra 
16. ku3 nam-tab-ba gi-na-ab-ze2-en 
17. in-na-an-ne-esz 
@reverse 
1. ku3 nam-tab-ba nu-un-gi-ne-esz-a 
2. pu-uh2-ru-um nibru{ki}-ka 
3. {disz}dingir-szu-mu-ba-li2-it,-e 
4. ka2 {d}nin-urta-ka 
5. nam#-erim2 ku5-ru-de3 ba-an-szum2-mu-usz 
6. {disz#}dingir-szu-mu-ba-li2-it,-e 
7. nam-erim2-bi nu-un-ku5 
8. mu nam-erim2# nu-un-ku5#-da 
9. [n] gin2 ku3-babbar du8-a ka2 dingir-ra-ka 
10. {disz#}dingir-szu-mu-ba-li2-it,-e 
11. {disz#}u2-s,i2-pu-usz-qam2 dumu ka-ku-um 
12. u3# {d}en-lil2-sipa-ra in-ne-en-szum2 
13. u4 kur2-sze3 nam-tab-ba-sze3 inim nu-um-ga2-ga2-ne-a 
14. mu lugal-bi in-pa3-de3-esz 
15. igi a-hu-ni di-ku5 dumu lugal-ban3-da 
16. igi# bur-{d}iszkur dumu lu2-{d}iszkur-sze3 
17. igi# puzur4-{d}da-mu dumu ur-{d}en-lil2-la2 
18. igi {d}nanna-ma-an-szum2 dumu u4-du10-mu 
19. igi i-din-{d}i-szum dumu ARAD2-{d}en-lil2#? 
20. igi# dingir#-da-nu-me-a dub-sar# 
21. [iti x]-x mu# {d}en-lil2-ba#-[ni lugal {gesz}szu]-lu2# ku3-sig17 [(...)] {d}en-lil2-ra mu-na-an#-[dim2] 
@seal 1 
1. u2-s,i2#-pu-usz-qam2 
2. [dumu ka-ku]-um# 
@seal 2 
1. {d}en-lil2-sipa# 
2. dumu lu2-ur-sag-gal
```

### Tentative translation
```
Obv. 1-3. Uṣi-pušqam son of Kakum and Enlil-sipa son of Lu-ursaggal made a claim (lit. 'set their faces'):
4-8. "2/3 mina of silver for the partnership, we gave to Ilšu-muballiṭ son of Hili-abzu, … 15 (shekels) each(?)," they declared.
9-12. Ilšu-muballiṭ replied (set his face): "You did not give me the silver for the partnership," he said.
13-17. The assembly of Nippur said to Uṣi-pušqam son of Kakum and Enlil-sipa: "Prove (gi-na) the partnership silver!"
Rev. 1. Because they did not prove the partnership silver,
2-5. the assembly of Nippur assigned Ilšu-muballiṭ to swear an oath at the gate of Ninurta.
6-7. Ilšu-muballiṭ did not swear that oath.
8. Because he did not swear the oath,
9-12. Ilšu-muballiṭ gave [n] shekels of silver, 'released at the gate of the god' (du8-a ka2 dingir-ra) (?), to Uṣi-pušqam son of Kakum and Enlil-sipa.
13-14. That in future they will not raise claims against one another over the partnership, they swore by the name of the king.
15. Before Ahuni the judge, son of Lugal-banda;
16. before Bur-Adad son of Lu-Iškur;
17. before Puzur-Damu son of Ur-Enlila;
18. before Nanna-manšum son of Udumu;
19. before Iddin-Išum son of Warad-Enlil(?);
20. before Dingir-danumea, the scribe.
21. Month [...], year: Enlil-bani, the king, made a golden sceptre ({geš}šu-lu2) for Enlil.
Seal 1: Uṣi-pušqam, [son of Kak]um. Seal 2: Enlil-sipa, son of Lu-ursaggal.
```

### Notes / uncertain words
The overall course of the case (claim, denial, assembly demands proof, plaintiffs cannot prove it, defendant is assigned the oath, refuses it, and pays) is clear from the formulary (ePSD2 namtaba 'partnership', puhrum 'assembly', nam-erim2 kud 'to swear', dikud 'judge').
Obv. 4-8: the difficulty is interpretive, not damage (the upper obverse is unbroken on the photo). 'i3-szum2-mu-un-de3-en' carries the 1st person plural ending -enden, so 'we gave' (a past claim, not 'we shall give'); the defendant's 'nu-mu-e-szum2-mu-un-ze2-en' has the 2nd person plural -enzen, 'you did not give me'. The two lines are a matched pair (reviewer, medium; person endings: Jagersma 2010; Edzard 2003). 'mu-da 1(u) 5(disz)-ta' remains low-confidence; 2 × 15 shekels ≠ 40 (2/3 mina), so the arithmetic is not forced. The WdO 8 edition should be consulted. Open problem.
'du8-a ka2 dingir-ra' (rev. 9) is still unexplained. It is kept literal and marked '(?)'. Do not read KA2.DINGIR.RA here as Babylon, since there is no {ki} (reviewer, low). 'gi-na-ab-ze2-en' is a 2nd person plural imperative ending in -enzen ('prove it!').
The year is Enlil-bani year e: 'mu {d}en-lil2-ba-ni lugal-e {geš}šu-lu2 ku3-sig17 {d}en-lil2-ra mu-na-dim2: Year: Enlil-bâni, the king, made a golden sceptre for Enlil' (CDLI wiki, confirmed 2026-12-03). The tablet's surviving '[{gesz}szu]-lu2# ku3-sig17 … {d}en-lil2-ra mu-na-an#-[dim2]' matches. Enlil-bani was king of Isin (19th century BC, middle chronology). Published with a study in WdO 8 (pp. 159-177), so a printed (probably German) treatment exists. CDLI shows no provenience; the content (assembly of Nippur, Ninurta's gate) points to Nippur.

### Revised after review (2026-12-03)
Confidence stays Medium. Year name corrected from a golden 'throne?/statue?' to a golden sceptre. Obv. 4-8 now 'we gave' (past, 1pl), with '15 each' still low and the 15+15≠40 problem flagged. du8-a ka2 dingir-ra kept literal and marked '(?)'.

## P212207 — SANTAG 6, 139
- CDLI: https://cdli.earth/artifacts/212207 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/212207)
- One-line description: Ur III Umma ration list: allotments of 20, 15 or 10 litres of (barley) rations to 66 boys (dumu-nita2), partly from the house of the musicians, from the governor of Umma.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: Erm 14935 (State Hermitage Museum, St. Petersburg, Russian Federation)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.05.06.00 (Reichskalender)
- Publications: SANTAG 6 139 (primary)
- Images: /workspace/sumerian-tablets/batch2/P212207/P212207.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw
- **Category: Accounts & Inventories; Labor Records**
- **Confidence: Medium-high**

### Plain English
```
Sixty-six boys received graded amounts, understood as barley rations though the tablet never names the commodity. Thirty-two got 2 ban each, about 20 litres, thirty-one got 1 ban 5 sila, about 15 litres, and three got 1 ban, about 10 litres. The names are listed in groups. Part of the list is from the house of the musicians, and one group heading is broken. The issue is from the governor of Umma, by way of Inim-Nanna. The month is Akiti in the Umma calendar. The year is the one in which the high priest of Inana was installed, the 5th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P212207 = SANTAG 6, 139 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 2(ban2) lu2-{d}nin-ur4-ra 
2. 2(ban2) ur-{gesz}gigir 
3. 2(ban2) lugal-he2-gal2 
4. 2(ban2) lugal-eb2-gu-ul 
5. 2(ban2) giri3-{d}szara2-i3-dab5 
6. 2(ban2) lugal-nig2-lagar-e 
7. 2(ban2) ur-e2-diri 
8. 2(ban2) ARAD2-{d}szara2 
9. 2(ban2) giri3-ni-i3-sa6 
10. 2(ban2) lugal-ibila 
11. 2(ban2) lugal-{gesz}gigir-re 
12. 2(ban2) ma-an-tak4 
13. 2(ban2) ur-sukkal 
14. 2(ban2) nig2-gur11-{d}szara2 
15. 2(ban2) lu2-{d}nin-ur4-ra 
16. 2(ban2) lugal-he2-gal2 
17. 2(ban2) giri3-ni-i3-sa6 min3 
18. 2(ban2) lugal-nesag-e 
19. 2(ban2) ur-{d}sza-u18-sza 
20. 2(ban2) lugal-sza3-la2 
@column 2 
1. 1(ban2) 5(disz) sila3 {d}szara2-ur#-sag 
2. 1(ban2) 5(disz) sila3 lu2-{d}nin-ur4-ra 
3. 1(ban2) 5(disz) sila3 szesz-a-ni 
4. 1(ban2) 5(disz) sila3 ur-{gesz}gigir 
5. 1(ban2) 5(disz) sila3 lugal-ezem 
6. 1(ban2) 5(disz) sila3 lu2-ur4-sza3-ga 
7. 1(ban2) 5(disz) sila3 ur-zabala3{ki} 
8. 1(ban2) 5(disz) sila3 nig2-u2-rum 
9. 1(ban2) 5(disz) sila3 lu2-ur4-sza3-ga min3 
10. 1(ban2) 5(disz) sila3 lugal-uszum-gal 
11. 1(ban2) 5(disz) sila3 lugal-si-sa2 
12. 1(ban2) 5(disz) sila3 lu2-dingir-ra 
13. 1(ban2) 5(disz) sila3 lu2-gi-na 
14. 1(ban2) 5(disz) sila3 lugal-nir-gal2 
15. 1(ban2) 5(disz) sila3 lugal-inim-gi-na 
16. 1(ban2) lu2-ur4-sza3-ga 
$ blank space 
# damaged 
@reverse 
@column 1 
1. [...] 
2. 2(ban2) lugal-[...] 
3. 2(ban2) lugal-ma2-gur8#-[re] 
4. 2(ban2)# ARAD2-{d}[...] 
5. 2(ban2) du-du-ha-ma-ti 
6. 1(ban2) 5(disz) sila3 ur-{d}szara2 
7. 1(ban2) 5(disz) sila3 lugal-ma2-gur8-re <ri> 
8. 1(ban2) 5(disz) sila3 {d}szara2-mu-tum2 
9. 1(ban2) 5(disz) sila3 ur-zigum-ma 
10. 1(ban2) 5(disz) sila3 {d}nin-sun2-an-dul3 
11. 1(ban2) 5(disz) sila3 lu2-bala-sa6-ga 
12. 1(ban2) 5(disz) sila3 lu2-{d}szul-gi-ra 
13. 1(ban2) 5(disz) sila3 {d}szul-gi-da-nu-me-a 
14. 1(ban2) 5(disz) sila3 nig2-u2-rum# 
15. 1(ban2) 5(disz) sila3 szesz-kal-la 
16. 1(ban2) 5(disz) sila3 ur-{d}szul-pa-e3 
$ blank space 
17. e2#-[...]-na-ta 
@column 2 
1. 2(ban2) lugal-inim-gi-[na] 
2. 2(ban2) ur-{gesz}gigir 
3. 2(ban2) {d}en-ki-ur 
4. 2(ban2) ur-{d}asznan 
5. 2(ban2) lu2-{d}nin-szubur 
# 2(ban2) erasure lu2-{d}nin-szubur 
6. 2(ban2) nimgir-an-ne2 
7. 2(ban2) lugal-{gesz}gigir-re 
8. 2(ban2) ur-{d}gesztin-an-ka 
9. 1(ban2) 5(disz) sila3 ur-{gesz}gigir 
10. 1(ban2) 5(disz) sila3 lu2-{d}nanna 
11. 1(ban2) 5(disz) sila3 szesz-a-ni 
12. 1(ban2) 5(disz) sila3 masz-gu-la 
13. 1(ban2) 5(disz) sila3 masz-banda3 
14. 1(ban2) lu2-{d}szul-gi-ra 
15. 1(ban2) ur-lugal 
$ blank space 
16. e2-nar-ta 
$ blank space 
17. szunigin 3(u) 2(disz) dumu-nita2 2(ban2)-ta 
18. szunigin 3(u) 1(disz) dumu#-nita2 1(ban2) 5(disz) sila3-ta 
19. szunigin 3(disz) dumu-nita2 1(ban2)-ta 
$ blank space 
20. szunigin2 1(gesz2) [...] 6(disz) dumu-nita2 hi-a 
21. ki ensi2 umma{ki}-ta 
22. giri3 inim-{d}nanna 
23. iti a2-ki-ti 
24. mu en-unu6-gal {d}inanna en {d}inanna ba#-hun
```

### Tentative translation
```
Obv. col. i: 20 entries of 2 ban2 (≈20 litres) each, to Lu-Ninura, Ur-gigir, Lugal-hegal, Lugal-ebgul, Giri-Šara-idab, Lugal-niglagare, Ur-Ediri, Warad-Šara, Girini-isa, Lugal-ibila, Lugal-gigire, Mantak, Ur-sukkal, Nig-gur-Šara, Lu-Ninura, Lugal-hegal, Girini-isa (the second), Lugal-nesage, Ur-Šauša, Lugal-šala.
Obv. col. ii: 15 entries of 1 ban2 5 sila (≈15 litres) each (Šara-ursag, Lu-Ninura, Šešani, Ur-gigir, Lugal-ezem, Lu-urša(g)a, Ur-Zabala, Nig-urum, Lu-urša(g)a the second, Lugal-ušumgal, Lugal-sisa, Lu-dingira, Lu-gina, Lugal-nirgal, Lugal-inim-gina); 10 litres to Lu-urša(g)a.
Rev. col. i: [...]; 2 ban2 each to Lugal-[...], Lugal-magure, Warad-[...], Duduhamati; 15 litres each to 11 men (Ur-Šara, Lugal-magure, Šara-mutum, Ur-zigumma, Ninsun-andul, Lu-balasaga, Lu-Šulgira, Šulgi-danumea, Nig-urum, Šeškalla, Ur-Šulpa'e). — from the house of [...].
Rev. col. ii: 2 ban2 each to 8 men (Lugal-inim-gina, Ur-gigir, Enki-ur, Ur-Ašnan, Lu-Ninšubur, Nimgir-ane, Lugal-gigire, Ur-Geštinanka); 15 litres each to Ur-gigir, Lu-Nanna, Šešani, Maš-gula, Maš-banda; 10 litres each to Lu-Šulgira, Ur-lugal. — from the house of the musicians (e2-nar).
Total: 32 boys at 2 ban2 each;
total: 31 boys at 1 ban2 5 sila each;
total: 3 boys at 1 ban2 each;
grand total: 66 (1 gesz2 [...] 6) various boys (dumu-nita2 hi-a),
from the governor of Umma;
via Inim-Nanna.
Month: Akiti (Umma, Reichskalender).
Year: the high-priest(ess) of Inana was installed (= Amar-Suen 5).
```

### Notes / uncertain words
Counts verified: 20+4+8 = 32 at 2 ban2 (so rev. i 1 is a heading or name without amount), 15+11+5 = 31 at 1 ban2 5 sila, 1+2 = 3 at 1 ban2; 32+31+3 = 66, which fits the damaged grand total 1 gesz2 [...] 6. The commodity is never named. The quantities are in capacity units (ban2/sila3), so it is a dry or liquid measure, not wool or silver. The three grades of 20/15/10 sila per dumu-nita2 (ORACC dumunita 'son') match the graded monthly grain rations for children in Ur III ration lists (I. J. Gelb, 'The Ancient Mesopotamian Ration System', JNES 24, 1965, 230-243). Inferred as '(barley) rations' (reviewer, medium); flour or another grain cannot be excluded. The implied total volume is 1,135 sila; it is not written on the tablet and is not added as a reading. 'e2-nar' = 'house of the musicians' (ORACC nar 'musician'). Personal-name divisions are my own and some are uncertain. Whether the dumu-nita2 are apprentices or young workers is not stated. The heading of the first section 'e2-[...]-na-ta' is broken. The month a2-ki-ti at Umma is the Reichskalender, as CDLI's date field says; the year is Amar-Suen 5b.

### Revised after review (2026-12-03)
Confidence stays Medium-high. Commodity inferred as '(barley) rations' (medium; an inference). e2-nar refined to 'house of the musicians'. Counts confirmed. Implied 1,135 sila total noted in the discussion only, not as a reading.

## P128680 — SA 066
- CDLI: https://cdli.earth/artifacts/128680 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/128680)
- One-line description: Ur III Umma labor inspection: 20 workers under 10 foremen counted on day 1 in the granary.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: ICP — (Institut Catholique, Paris, France)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.08.11.01
- Publications: Jean, SA 66 (primary)
- Images: /workspace/sumerian-tablets/batch2/P128680/P128680.jpg, /workspace/sumerian-tablets/batch2/P128680/P128680_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw
- **Category: Labor Records**
- **Confidence: High**

### Plain English
```
Twenty workmen were inspected on the first day, in the granary. Their foremen were Ipa’e with 2, Ur-gigir the temple administrator with 3, Šeškalla with 3, Abbagina with 1, Lugal-kuzu with 1, Da’agi with 1, Ur-Enlila with 1, Ur-mes with 4, Lugal-ukkene with 1, and A’abba with 3. The month is Pa’u’e, the eleventh month at Umma. The year is the one in which the high priest of Eridu was installed, the 8th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P128680 = SA 066 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) gurusz# ugula i7-pa-e3# 
2. 3(disz) ugula ur-{gesz}gigir szabra# 
3. 3(disz) ugula szesz-kal-la# 
4. 1(disz) ugula ab-ba-gi-na 
5. 1(disz) ugula lugal-ku3-zu 
6. 1(disz) ugula da-a-gi4 
7. 1(disz) ugula ur-{d}en-lil2-la2 
@reverse 
1. 4(disz) ugula ur-mes# 
2. 1(disz) ugula lugal-ukken-ne2 
3. 3(disz) ugula a-ab-ba 
4. gurum2 ak 
5. u4 1(disz)-kam 
# erasure? 
6. sza3 guru7 
# erasure? 
7. iti# pa4-u2-e# 
8. mu en eridu{ki#} ba#-hun#
```

### Tentative translation
```
Obv. 1. 2 workmen (gurusz), foreman Ipa'e;
2. 3, foreman Ur-gigir the šabra (temple administrator);
3. 3, foreman Šeškalla;
4. 1, foreman Abbagina;
5. 1, foreman Lugal-kuzu;
6. 1, foreman Da'agi;
7. 1, foreman Ur-Enlila;
Rev. 1. 4, foreman Ur-mes;
2. 1, foreman Lugal-ukkene;
3. 3, foreman A'abba;
4. inspection carried out (gurum2 ak),
5. day 1,
6. in the granary (sza3 guru7).
7. Month: Pa'u'e (Umma month 11).
8. Year: the high-priest(ess) of Eridu was installed (= Amar-Suen 8).
```

### Notes / uncertain words
Total is 20 men, though the tablet gives no total. 'gurum2 ak' is a standard Ur III formula for a muster/inspection (ePSD2 gurumak [INSPECTION] 'inspection, check', verified 2026-12-03); the alternative 'heaping up (grain)' is withdrawn. guru7 = 'grain store'. šabra = 'chief administrator of a temple or other household' (ORACC); as Ur-gigir's title it could alternatively be a separate qualifier. Pa'u'e is Umma month 11 (CDLI wiki); the year is Amar-Suen 8b 'en eridu ba-hun'.

### Revised after review (2026-12-03)
Confidence raised from Medium to High. The 'heaping up (grain)' alternative is dropped (ePSD2 gurumak = inspection). Month identified as Umma month 11.

## P102992 — AUCT 1, 146
- CDLI: https://cdli.earth/artifacts/102992 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/102992)
- One-line description: Ur III Umma receipt: 72 copper pegs/nails weighing 1 mina 3 shekels (plus 11 shekels of silver) delivered by Iddin-Adad and received by Lugal-šala.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: AUAM 73.0794 (Siegfried H. Horn Museum, Institute of Archaeology, Andrews University, Berrien Springs, Michigan, USA)
- Dimensions: not listed
- Date (CDLI): Šū-Suen.07.05.00
- Publications: AUCT 1 146 (primary)
- Images: /workspace/sumerian-tablets/batch2/P102992/P102992.jpg, /workspace/sumerian-tablets/batch2/P102992/P102992_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Iddin-Adad delivered 11 shekels of silver and 72 copper pegs or nails, their exact name uncertain, weighing 1 mina 3 shekels. Out of that, Lugal-šala received the 72 copper pieces at the same weight. The month is Dal. The year is the one in which King Šu-Suen dealt with the land of Zabšali, his 7th year.
```

### Transliteration (CDLI ATF)
```
&P102992 = AUCT 1, 146 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) 1(disz) gin2 ku3-babbar 
2. 1(gesz2) 1(u) 2(disz) {uruda}gag-gesz-DU 
3. ki-la2-bi 1(disz) ma-na 3(disz) gin2 
4. mu-kux(DU) 
5. i-din-{d}iszkur 
6. sza3-bi-ta 
@reverse 
1. 1(gesz2) 1(u) 2(disz) {uruda}gag-gesz-DU 
2. ki-la2-bi 1(disz) ma-na 3(disz) gin2 
3. lugal-sza3-la2 szu ba-ti 
$ 1 line blank 
4. iti dal 
5. mu {d}szu-{d}suen lugal-e ma-da za-ab-sza-li{ki} mu-kux(DU)
```

### Tentative translation
```
Obv. 1. 11 shekels of silver,
2. 72 copper pegs (or nails) ({uruda}gag-gesz-DU) (unverified),
3. their weight 1 mina 3 shekels,
4. delivered (mu-kux)
5. (by) Iddin-Adad.
6. From this (sza3-bi-ta, 'therefrom'):
Rev. 1. 72 copper pegs,
2. their weight 1 mina 3 shekels,
3. Lugal-šala received.
4. Month: Dal.
5. Year: Šu-Suen the king ... the land of Zabšali (= Šu-Suen 7).
```

### Notes / uncertain words
'{uruda}gag-gesz-DU' (written GAG.GIŠ.DU with copper determinative) is treated as a type of copper peg or nail, but no ePSD2 entry under that spelling was found in the review (searches 'gag-gesz-DU' and 'gag-geš-du'). ePSD2 does list gag 'peg' compounds (e.g. 'peg for hanging fish'). 'Copper peg/nail' remains plausible but is marked '(unverified)' (reviewer, low). The average weight is 63/72 shekel ≈ 0.875 shekel ≈ 7.3 g (shekel ≈ 8.33 g, CDLI wiki). sza3-bi-ta = 'therefrom' (ORACC šag + bi + ta). The tablet does not say what happened to the 11 shekels of silver; only the copper is received.
The year formula uses mu-kux(DU) where the usual Šu-Suen 7b name has 'destroyed' (mu-hul): '… ma-da za-ab-ša-li{ki} mu-hul' (CDLI wiki, confirmed 2026-12-03). Only what is written is translated. This is either a scribal variant or a misreading; collate against the AUCT 1 copy (P102992_l.jpg was too small to check in the review). Open problem (low).

### Revised after review (2026-12-03)
Confidence stays Medium. gag-gesz-DU marked '(unverified)' (no ePSD2 entry found). Year verb still translated as written, with a note to collate mu-kux vs the expected mu-hul. Weight figure refined to ≈ 0.875 shekel ≈ 7.3 g.

## P410979 — CDLI Literary 000482, ex. 065
- CDLI: https://cdli.earth/artifacts/410979 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/410979)
- One-line description: Old Babylonian school tablet (round "lentil"): line 2 of the praise poem Lipit-Eštar B, written once on each face (a typical school exercise; perhaps a model and a copy, which CDLI does not say).
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Literary (CUSAS 42: Lipit-Eštar B l. 2 | ETCSL 2.05.05.02 Lipit-Ishtar B ('Tetrad no. 1') (witness))
- Museum no.: CUNES 50-04-180 (Department of Near Eastern Studies, Cornell University, Ithaca, New York, USA)
- Dimensions: 91.0 x 86.0 x 27.0 mm (H x W x T)
- Date (CDLI): not listed
- Publications: CUSAS 42 618 (primary); Gadotti, Alhena, & Kleinerman, Alexandra, forthcoming (history)
- Images: /workspace/sumerian-tablets/batch2/P410979/P410979.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre-targeted draw
- **Category: School Work; History & Royal Inscriptions**
- **Confidence: High (identification and text via CDLI composite Q000482 and ETCSL 2.5.5.2)**
- Parallel source: ETCSL composition 2.5.5.2, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.2.5.5.2

### Plain English
```
Both faces carry the same school line: the most seemly offshoot of kingship. On one face the first word is broken. In the longer poem these words belong to a praise of Lipit-Eštar, proud king and enthroned prince.
```

### Transliteration (CDLI ATF)
```
&P410979 = CDLI Literary 000482, ex. 65 
#atf: lang sux 
@tablet 
@obverse 
1-2. [he2]-du7# {gesz}isimu2{sar} [nam]-luga#l-la 
>>Q000482 002 
@reverse 
1-2. he2-du7 {gesz}isimu2{sar} nam-lugal#-la 
>>Q000482 002
```

### Tentative translation
```
Obverse (lines 1-2, = composite line 2): [Most] seemly offshoot of kingship (he2-du7 {gesz}isimu2 nam-lugal-la),
Reverse (lines 1-2, = composite line 2): Most seemly offshoot of kingship.
(These words are an excerpt from ETCSL's translation of composite lines 1-14 as one sentence. Context, composite line 1: "Lipit-Eštar, proud king, enthroned prince ...")
```

### Notes / uncertain words
The phrase is an epithet of Lipit-Eštar, king of Isin (ca. 1934-1924 BC, middle chronology). CDLI links both faces to line 2 of composite Q000482. ETCSL c.2.5.5.2 line 2 is 'he2-du7 {geš}isimu2{sar} nam-lugal-la' (he2-du7 '(fitting) ornament', isimu2 '(off)shoot'); both faces of the tablet match it exactly (no drift). ETCSL translates lines 1-14 as one block, so 'most seemly offshoot of kingship' is an excerpt from that sentence, not a standalone ETCSL line translation. The photo shows a round tablet of the type used for one- to three-line school exercises. Categorized under History & Royal Inscriptions because it is royal praise poetry for a named king. It is not a royal inscription in the strict sense. Published in CUSAS 42, 618 (Gadotti & Kleinerman).

### Revised after review (2026-12-03)
Confidence stays High. Line-by-line check against ETCSL c.2.5.5.2 confirmed no drift. Note added that the English is an excerpt from ETCSL's lines 1-14 sentence.

## P279086 — N 4224
- CDLI: https://cdli.earth/artifacts/279086 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/279086)
- One-line description: Old Babylonian literary fragment from Nippur (unidentified composition): broken lines mentioning the fifty divine powers, the holy uzga (cultic term), an en-priest(ess), holy purification rites and the gipar.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Literary (Literary)
- Museum no.: N 4224 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Date (CDLI): not listed
- Publications: none listed
- Images: /workspace/sumerian-tablets/batch2/P279086/P279086.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre-targeted draw
- **Category: Religion & Mythology**
- **Confidence: Low**

### Plain English
```
Almost everything on this tablet is broken. A few line-ends survive, then phrases about daylight put in order, the fifty divine powers, joy, the holy uzga shrine, an en priest who approaches a perhaps bright heaven, the holy purification rites, and the gipar, the home of the en priestess. The back begins broken, has a blank space, and the rest is broken.
```

### Transliteration (CDLI ATF)
```
&P279086 = N 4224 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
$ beginning broken 
1'. [...] x 
2'. [...] x 
3'. [...]-za 
4'. [...]-x-LU 
$ rest broken 
@column 2 
$ beginning broken 
1'. PA DUR? AN x [...] 
2'. u4 KA IL2? si sa2-a [...] 
3'. me ninnu-a PAD x [...] 
4'. asila-la2 di uz-ga ku3 [...] 
5'. en an sig7-ga te-a [...] 
6'. szu-luh ku3-ge [...] 
7'. [x] ge6-par4-ra za-x [...] 
$ rest broken 
@reverse 
$ beginning broken 
$ blank space 
$ rest broken
```

### Tentative translation
```
Obv. col. i: only line-ends survive ([...] x / [...] x / [...]-za / [...]-x-LU).
Obv. col. ii:
1'. ... (signs PA DUR? AN x) [...]
2'. day/light (u4) ... put in order (si sa2-a) [...]
3'. the fifty divine powers (me ninnu-a) ... [...]
4'. joy (asila-la2) ... holy uzga (uz-ga ku3; cultic term; ePSD2 'a priest; goods, treasure') [...]
5'. the en (priest/ess) ... who approaches the bright/beautiful (sig7-ga) heaven(?) [...]
6'. the holy purification rites (szu-luh ku3-ge) [...]
7'. [...] the gipar (residence of the en-priestess) ... [...]
Reverse: beginning broken, blank space, rest broken.
```

### Notes / uncertain words
Too broken for a running translation; I give only word-level glosses. The composition is not identified. A search of the ETCSL corpus (review, 2026-12-03) found no 7-line window containing three or more of: si sa2, me 50/ninnu, asil(-la2), uz-ga, an sig7, šu-luḫ, gi6/ji6-par4, u4 KA. Closest thematic parallel: 'A balbale to Nanna (Nanna C)', ETCSL c.4.13.03, which has 'asil3-la2 di-dam' (Seg. B 11; cf. fragment 4' 'asila-la2 di'), 'ki šu-luḫ kug-ga si sa2-e-dam' (B 13), 'šu-luḫ ji6-par4-ra' (A 16) and 'šu-luḫ nam-en-na-ke4 si bi2-sa2-a' (A 11) — the en-priestess / gipar / purification themes of fragment lines 2'-7'. Present only as cf. Nanna C (tentative thematic parallel, not an identification) (reviewer, low). Another weak parallel: Nuska A Seg. A 12, 'uz-ga kug šu-luḫ sikil dadag-ga'.
'uz-ga ku3' is not translated 'shrine'. ePSD2 uzga (o0042195) is glossed 'a priest; goods, treasure' (verified 2026-12-03). The transliteration is kept, with that gloss. ePSD2 also confirms asilala 'joy', šuluh 'ritual cleansing', ninnu 'fifty'. 'gi6-par4' is the gipar, the residence of the en-priest(ess). Together the terms still suggest a temple hymn or a hymn involving an en-priest(ess). CDLI gives no identification or publication. 'en an sig7-ga te-a' could also be parsed differently.

### Revised after review (2026-12-03)
Confidence stays Low. Composition still unidentified; a tentative thematic parallel to Nanna C (and a weaker one to Nuska A) is noted, not as an identification. 'Holy uzga shrine' withdrawn; ePSD2 uzga is 'a priest; goods, treasure'.

## P248005 — CDLI Literary 000461, ex. 001
- CDLI: https://cdli.earth/artifacts/248005 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/248005)
- One-line description: Old Babylonian hymn tablet: opening (lines 1-15) of "Inana and Išme-Dagan" (Išme-Dagan K), praising Inana’s powers granted by Enlil and Ninlil.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: not listed
- Genre: Literary (ETCSL 2.05.04.11 Ishme-Dagan K (witness))
- Museum no.: HMA 9-01914 (Hearst Museum of Anthropology, University of California at Berkeley, Berkeley, California, USA)
- Dimensions: 59.0 x 55.0 x 20.0 mm (H x W x T)
- Date (CDLI): not listed
- Publications: JCS 28 (pp. 101-106) 105 (history); Romer, SKIZ p. 2 15 (history)
- Images: /workspace/sumerian-tablets/batch2/P248005/P248005.jpg, /workspace/sumerian-tablets/batch2/P248005/P248005_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre-targeted draw
- **Category: Religion & Mythology**
- **Confidence: Medium (restorations and sense guided by the ETCSL composite; several lines drift from ETCSL or show tablet variants)**
- Parallel source: ETCSL composition 2.5.4.11, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.2.5.4.11

### Plain English
```
Where the clay is broken, the missing openings are marked as broken. The poem says: broken, young woman Inana, daughter of Suen, who makes the divine powers of the land surpass all and achieves everything; who seizes the divine powers in heaven and gathers the divine powers on earth; who proceeds proudly, her head reaching the sky; whose radiance, like a fire lit far off, perhaps makes the night secure. No god can stand as her rival. For Inana: to make heaven shake and the earth tremble, perhaps to hold the four corners in her hand, and to act as their great lady. In battle and combat, to shout and perhaps to wreak carnage. Her heroism is to butt all at once like a wild bull, to make the earth drink the blood of enemies like water and pile up their corpses, to give their overwhelmed troops into captivity and make them serve, to make the people go up from below and the numerous people change their place, and to turn light into darkness and darkness into light. Enlil and Ninlil gave these powers to holy Inana. The rest of the front and the whole back are lost.
```

### Transliteration (CDLI ATF)
```
&P248005 = JCS 28, 105
#version: 0.1
#atf: lang sux
#Ishme-Dagan Hymn K (ETCSL 2.5.4.10) lines 1-15
@tablet
@obverse
1. [ki-sikil {d}inana] dumu {[d]}suen#-[na]
2. [me kalam-ma] diri# nig2-nam-e [sa2 di]
3. [an-na me dab5-dab5]-be2 ki-a me ur4#-[ur4-e]
4. [...] sag# an-ne2 us2-[e]
5. [...] izi# su3-e il2-la-gin7 gi6-u3-na bi2#?-[gi]
7. [... gaba-ri]-ni-sze3 nu-gub-bu e-ne-ra im-zal
8. [...] tuk4#-tuk4-e ki sig3-sig3-ge
9. [...] gal2-le nam-nim gal-be2 ak#
10. [...] ka du8-u3 gisz gisz-e la2-e
11. [...] am sun2-gin7 tesz2-bi-ta du7-[du7]
12. [... a]-gin7 ki-a na8-na8 adx(|LU2xGAM|)-bi gar-gar-[e] 
13. [...] nam#-ra-asz szum2-mu igi-a su8-ga-[bi]
14. [...] e11-de3 ug3 szar2 ki szu# [bal-e]
15. [...] kukku2 zalag-[sze3 dib-be2]
16. [...] {[d]}inanna-ra mu-na-an-[szum2-mu-usz]
$ rest of obverse missing
@reverse
$ reverse missing
```

### Tentative translation
```
1. [Young woman Inana], daughter of Suen,
2. [who makes the divine powers of the Land] surpass all, who [achieves] everything,
3. [who seizes the divine powers in heaven], who gathers up the divine powers on earth,
4. [who proceeds proudly], whose head reaches the sky,
5. [whose radiance], like a fire lit far off, makes the night [secure(?)]
7. — [no god can stand] as her [rival]; ... to her (im-zal; tablet variant of ETCSL im-ma-zal).
8. [For Inana: to make heaven] shake, to make the earth tremble,
9. [to hold the four corners] in her hand(?), to act as their great lady (ATF nam-nim, sic or a misreading of NIN; composite nam-nin 'ladyship'),
10. [in battle and combat] to open the mouth (i.e. shout), to wreak carnage (?) (gisz gisz-e la2-e; ETCSL's rendering, with its '(?)'),
11. [her heroism:] to butt all at once like a wild bull/cow,
12. [to make the earth drink the blood of enemies] like water, to pile up their corpses,
13. [their overwhelmed(?) troops] to give into captivity, to make them serve (igi-a su8-ga-bi),
14. [to make the people] go up [from below to above], to make the numerous people change their place (ug3 šar2 ki szu bal-e),
15. [to turn light into darkness and darkness] into light —
16. [Enlil and Ninlil] gave (these powers) to holy Inana.
(Rest of obverse and the reverse are lost.)
```

### Notes / uncertain words
The tablet runs parallel to ETCSL c.2.5.4.11 (Išme-Dagan K) lines 1-15. Its line 16 = composite 15, and there is no line 6 in CDLI's numbering. Bracketed restorations come from the ETCSL composite, except where the tablet's own signs require a different wording (noted below). Lines 1-3, 5, 8 (=7), 12 (=11), 15 (=14) and 16 (=15) match without drift.
Variants and corrections: tablet 4 may restore '[proceeds proudly]' from ETCSL 'who proceeds proudly with her head reaching the heavens'. Tablet 7 (=6) has im-zal where ETCSL has im-ma-zal (recorded as a variant); ETCSL leaves the verb untranslated ('……'), so the '...' is kept. Tablet 9 (=8): the tablet ATF reads nam-nim gal-be2; ETCSL reads nam-nin ('ladyship'). The translation follows ETCSL ('act as their great lady') but notes 'ATF nam-nim (sic, or misreading of NIN); composite nam-nin' (reviewer, medium). Tablet 10 (=9): 'gisz gisz-e la2-e' is now given as ETCSL's 'to wreak carnage (?)'. Tablet 11 (=10): 'aged wild bull' withdrawn — ETCSL 'like a wild bull', lemma am sumun2 'wild cow'; 'aged' was drift from sumun 'old'. Use 'like a wild bull/cow'. Tablet 13 (=12): 'scattered' replaced with ETCSL's 'overwhelmed(?)'; igi-a su8-ga-bi = 'to make them serve'. Tablet 14 (=13): 'to make the land change hands' withdrawn. ETCSL: 'to make the people ascend from below to above, to make the {foreign} {(1 ms.:) numerous} people change their place'. The tablet reads ug3 šar2, i.e. the 'numerous' variant; it may be the one manuscript ETCSL cites (reviewer guess, low).
The ATF header labels it 'ETCSL 2.5.4.10', but CDLI's genre note says 2.05.04.11, and the ETCSL text 2.5.4.11 is the one that matches. l. 5: the tablet's 'bi2#?-[gi]' differs from the composite's 'bi2-gen6'. Published in JCS 28 (pp. 101-106), p. 105 (history), per CDLI. Išme-Dagan was king of Isin (ca. 1953-1935 BC, middle chronology), but these opening lines do not name him.

### Revised after review (2026-12-03)
Confidence lowered from Medium-high to Medium because several lines drifted from ETCSL or needed tablet-variant notes. Restored '[proceeds proudly]'; recorded im-zal vs im-ma-zal; noted ATF nam-nim vs composite nam-nin; added ETCSL's 'to wreak carnage (?)'; 'aged wild bull' to 'wild bull/cow'; 'scattered troops' to 'overwhelmed(?)' + 'to make them serve'; 'land change hands' to 'numerous people change their place' (tablet has the šar2 variant).

## P122896 — NYPL 358
- CDLI: https://cdli.earth/artifacts/122896 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/122896)
- One-line description: Ur III Umma witnessed receipt: Ur-Šulpa’e the silversmith receives from Lu-kalla 57 shekels of the merchant Inim-ma-dingir’s silver, to be returned to him; a clause mentions interest for 2 years.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NYPLC 319 (New York Public Library, New York, New York, USA)
- Dimensions: 50.0 x 41.0 x 20.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.02.05.00
- Publications: AOS 32 KK26 (history); NYPL 358 (primary)
- Images: /workspace/sumerian-tablets/batch4/P122896/P122896.jpg, /workspace/sumerian-tablets/batch4/P122896/P122896_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261208)
- **Category: Receipts & Transactions; Legal Texts**
- **Confidence: Medium**

### Plain English
```
Ur-Šulpa’e the silversmith received from Lu-kalla silver that was to be returned to Inim-ma-dingir the merchant. The amount is described, uncertainly, as interest for 2 years, and the whole sum is 1 mina less 3 shekels, that is 57 shekels. The witnesses are Ur-Nungal, perhaps Ur-Šara the overseer of the troops, Lu-uršaga, Lugal-nesage, and Ku-Ninura. The month is Dal, the fifth month at Umma. The year is the one in which the boat of Enki was caulked, the 2nd year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P122896 = NYPL 358 
#atf: lang sux 
@tablet 
@obverse 
1. [x] gin2 ku3 mu 2(disz) masz-ta 
2. ku3 inim-ma-dingir dam-gar3 
3. ku3-bi 1(disz) ma-na la2 3(disz) gin2 
4. inim-ma-dingir-ra 
5. gi4-gi4-de3 
6. ki lu2-kal-la-ta 
7. ur-{d}szul-pa-e3 ku3-dim2 szu ba-ti 
@reverse 
1. igi ur-{d}nun-gal-sze3 
2. igi ur-{d}szara2? nu-banda3 erin2-na-sze3 
3. igi lu2-ur4-sza3-ga-sze3 
4. igi lugal-nesag-e-sze3 
5. igi ku3-{d}nin-ur4-ra-sze3 
6. iti dal 
# some text moved to next line 
7. mu ma2 {d}en-ki ba-ab-du8
```

### Tentative translation
```
Obv. 1. [x] shekels of silver, (as) interest(?) for 2 years (mu 2(diš) maš-ta),
2. silver of Inim-ma-dingir, the merchant (dam-gar3);
3. its silver (in all): 1 mina less 3 shekels (= 57 shekels),
4-5. to return (gi4-gi4-de3) to Inim-ma-dingir,
6. from Lu-kalla
7. Ur-Šulpa’e, the silversmith (ku3-dim2), received.
Rev. 1. Before Ur-Nungal;
2. before Ur-Šara(?), overseer (nu-banda3) of the troops;
3. before Lu-urša(g)a;
4. before Lugal-nesage;
5. before Ku-Ninura.
6. Month: Dal (Umma month 5).
7. Year: "the boat of Enki was caulked" (= Šu-Suen 2).
```

### Notes / uncertain words
Metrology: Ur III silver weight (1 mina = 60 shekels). Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P122896, fetched 2026-12-03 with curl -k). BDTNS was not cited: a scripted search returned no usable record (reviewer; a browser is needed). AOS 32 KK26, which cites this tablet, was not consulted.

Glosses follow the ORACC lemmatization: maš 'interest (on a loan)', damgar 'merchant, trader', gi4 'to turn, return', kugdim 'gold or silver smith', nubanda 'overseer, captain', lal 'less (= minus sign)'. ePSD2 lists maš [INTEREST] "interest (on a loan); an irrigation tax; fee", written maš₂ or maš, so the MAŠ spelling is recorded (reviewer, ePSD2).

'mu 2(diš) maš-ta' is taken as '(as) interest(?) for 2 years'. The syntax is unclear (Medium-low). The exact string has no other hit in the ORACC Ur III corpus (reviewer), so there is no direct parallel to fix the meaning.

The 57-shekel breakdown is unknown. The tablet does not say how the total is made up, and the broken number in obv. 1 is not legible on the line art (P122896_l.jpg); the left edge is lost. At the standard Ur III silver rate of 20 % a year (1 shekel per 5; lexicon.md, P121569), principal + 2 years' simple interest = 1.4 × P, and 57 / 1.4 ≈ 40.71; compounded, 57 / 1.44 ≈ 39.58. Neither is a whole or usual fractional shekel amount. One year at 20 % fits exactly (47½ + 9½ = 57). So either [x] in obv. 1 is a separate item and 57 is not principal + interest, or the rate or term differs. (Arithmetic: High; any breakdown: Low. Do not state a breakdown.)

Year: short form of Šu-Suen 2b, 'Šu-Suen ... made/caulked the boat of Enki, ibex of the abzu' (CDLI wiki year_names_shu-suen). 3a is 'mu us2-sa ma2 dara3-abzu {d}en-ki ba-ab-du8 ba-dim2'. The passive ba-ab-du8 of this tablet is the wording of the 3a formula without us2-sa. The short form without us2-sa is conventionally ŠS 2, and CDLI's date field (Šū-Suen.02.05) agrees. A dropped us2-sa (= ŠS 3) cannot be excluded from the wording alone. Middle Chronology: ŠS 2 ≈ 2034 BC (MC; Sallaberger & Schrakamp 2015, Šu-Suen 2035–2027) [ref via scholarship-review.md §5; reviewer].

Month dal = Umma month 5 (High): the CDLI wiki ur_iii_calendars lists the Umma months in order, with dal in fifth place (še-sag11-ku5, sig4-ĝeš-i3-šub-ba-ĝar, še-kar-ra-ĝal2-la, nesag, dal).

The igi PN-še3 witness list makes this a witnessed (quasi-legal) transaction, so it is filed under two categories (Receipts & Transactions; Legal Texts).

**Scholarly disagreement (short year form).** The conventional identification is ŠS 2 (wiki 2b; CDLI date field). A dropped us2-sa would make it ŠS 3 (wiki 3a). Our choice: ŠS 2, with the alternative noted (reviewer; scholarship-review.md disagreement 11).

### Revised after review (2026-12-03)
Confidence stays Medium. English of obv. 1 changed from 'from the interest of 2 years' to '(as) interest(?) for 2 years'; the syntax is flagged as unclear. The 57-shekel breakdown is now marked unknown, with a 20 % arithmetic note (2 years does not yield a usual principal; 1 year would fit 47½ + 9½). Year kept as the ŠS 2 short form, with the 3a (dropped us2-sa) alternative and an MC date (≈ 2034 BC) added. Month dal = Umma 5 confirmed from the wiki month list. One-line description no longer states that the 57 shekels include two years' interest.

## P135159 — TRU 395
- CDLI: https://cdli.earth/artifacts/135159 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/135159)
- One-line description: Ur III Drehem receipt: 20 two-year-old cows from Inta’ea, taken in charge by Ur-mes on day 3.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: ICP 0395 (Institut Catholique, Paris, France)
- Dimensions: 31.0 x 27.0 x 16.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.07.09.03
- Publications: ASJ 7, p.165-188 p. 183 (collation); TRU 395 (primary)
- Images: /workspace/sumerian-tablets/batch4/P135159/P135159.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261208)
- **Category: Receipts & Transactions; Accounts & Inventories**
- **Confidence: High**

### Plain English
```
On day 3 Ur-mes took charge of 20 two-year-old cows from Inta’ea. The month is Ezem-mah, the ninth month of the Drehem calendar before Šu-Suen’s third year. The year is the one in which Huhnuri was destroyed, the 7th year of King Amar-Suen. The edge repeats the number 20.
```

### Transliteration (CDLI ATF)
```
&P135159 = TRU 395 
#atf: lang sux 
@tablet 
@obverse 
1. 2(u) ab2 mu 2(disz) 
2. u4 3(disz)-kam 
3. ki in-ta-e3-a-ta 
4. ur-mes# 
5. i3-dab5 
@reverse 
1. iti ezem-mah# 
2. mu hu-uh2-nu-ri{ki} ba-hul 
@left 
1. 2(u)
```

### Tentative translation
```
Obv. 1. 20 two-year-old cows (ab2 mu 2),
2. day 3,
3. from Inta’ea
4. Ur-mes
5. took charge (i3-dab5).
Rev. 1. Month: Ezem-mah (month 9 in the pre-Šu-Suen 3 Drehem calendar).
2. Year: "Huhnuri was destroyed" (= Amar-Suen 7).
Left edge: 20.
```

### Notes / uncertain words
Metrology: animal count (no capacity or weight units). Parallel source: ORACC Ur III lemmatization of this tablet. BDTNS was not cited (scripted search unavailable; reviewer).

Standard Drehem formula (ki PN-ta, PN i3-dab5; reference library formulae.md). ORACC lemmatizes ab 'cow', dab 'to seize, take, hold', and Huhnuri as a settlement. The year 'mu hu-uh2-nu-ri{ki} ba-hul' is a short form of Amar-Suen 7b, which lists Bitum-rabium, Jabru, their territories and Huhnuri (CDLI wiki amar-suen_year-names). 8a is 'year after Huhnuri was destroyed', so the short form here = AS 7, matching CDLI's date field Amar-Suen.07.09.03 (High).

Ezem-mah = month 9 in the pre-Šu-Suen 3 Drehem calendar (High). The CDLI wiki ur_iii_calendars says Drehem šu-eš5-ša was month 8 before the reforms in Šu-Suen's 3rd year, and a2-ki-ti was month 6 before ŠS 3 and month 7 after it. Firth (CDLJ 2016:1 §1.2) shows that before the ŠS 3 reform še-sag11-ku5 was month 12 at Drehem and became month 1 afterwards. So ezem-mah (after šu-eš5-ša) = 9 before ŠS 3 and 10 after. AS 7 is before the reform, so 9 is correct. The CDLI month table (cdli-gh.github.io/ur3months) has separate Drehem columns for '< ŠS3' and 'ŠS3' (reviewer).

The edge total (20) matches line 1. CDLI also lists a collation in ASJ 7, p. 183.

### Revised after review (2026-12-03)
Confidence stays High. No change to the translation of the animals or the year (AS 7 = short form of 7b). Ezem-mah is now identified as month 9 in the pre-Šu-Suen 3 Drehem calendar (Firth CDLJ 2016:1; CDLI wiki ur_iii_calendars), replacing the draft's note that a month-number list had not been found.

## P292798 — BIN 07, 106
- CDLI: https://cdli.earth/artifacts/292798 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/292798)
- One-line description: Old Babylonian Larsa sale: Lu-igisa buys a 1-sar empty house lot from Rim-Sin (a private person) for 9 shekels of silver; oath by Nanna, Utu and King Sumu-el, 20-shekel penalty, warranty against claims.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Larsa (mod. Tell as-Senkereh)
- Genre: Administrative
- Museum no.: NBC 05330 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 83.0 x 42.0 x 24.0 mm (H x W x T)
- Date (CDLI): Sumu-el.12.12.00 (us2 year)
- Publications: BIN 7 106 (primary); CBCY 2 p. 16, NBC 5330 (citation); YNER 4 18 (history)
- Images: /workspace/sumerian-tablets/batch4/P292798/P292798.jpg, /workspace/sumerian-tablets/batch4/P292798/P292798_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261208)
- **Category: Legal Texts**
- **Confidence: Medium-high**

### Plain English
```
Lu-igisa bought from Rim-Sin one sar of empty house plot beside the house of Ili-ennam, and paid him 9 shekels of silver as the full price. Rim-Sin swore by Nanna, Utu, and King Sumu-el that in future he would not say “My house.” If he does, he must pay one third of a mina, 20 shekels, of silver. If a claim arises, he will answer it. The witnesses are Ili-ennam, Nidnuša, perhaps Danni-šid, Abba-duga, and Iddin-Sin. The month is Še-sag-ku, the twelfth month of the Larsa calendar. The year is the year after the army was smitten, the 12th year of King Sumu-el. The seal perhaps names Rim-Sin, son of Urnia.
```

### Transliteration (CDLI ATF)
```
&P292798 = BIN 07, 106  
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) sar kislah 
2. a2 e2 i3-li2-en-nam 
3. e2 ri-im-{d}suen 
4. ki ri-im-{d}suen 
5. {disz}lu2-igi-sa6 
6. in-szi-sa10 
7. 9(disz) gin2 ku3-babbar 
8. sam2 til-la-ni-sze3 
9. in-na-la2 
10. u4-kur2-sze3 u4 nu-me-a-ak 
11. ri-im-{d}suen 
12. e2-mu nu-ub-be2-a 
@reverse 
1. mu {d}nanna {d}utu 
2. u3 su2-mu-dingir in-pa3 
3. tukum-bi 
4. e2-mu na-ab-be2-a 
5. 1/3(disz) ma-na ku3-babbar 
6. i3-la2-e 
7. u3 tukum-bi 
8. inim-gar-ra ba-an-tuku 
9. in-na-ib-gi4-gi4 
10. igi i3-li2-en-nam 
11. igi ni-id-nu-sza 
12. igi dan-ni-szi-id# 
13. igi ab-ba-du10-ga 
14. igi i-din-{d}suen 
15. iti sze-sag11-ku5 
16. mu us2-sa ugnim#  
@seal 1 
1. ri#?-im#?-{d#}suen#? 
2. dumu ur-ni!-ia
```

### Tentative translation
```
Obv. 1. 1 sar of empty house lot (kislah),
2. beside the house of Ili-ennam,
3. the house (plot) of Rim-Sin —
4. from Rim-Sin
5. Lu-igisa
6. bought it (in-szi-sa10).
7. 9 shekels of silver
8. as its full price (sam2 til-la-ni-sze3)
9. he weighed out to him.
10. In future (u4-kur2-še3), in days to come (u4 nu-me-a-ak, lit. 'of days that are not (yet)'),
11. Rim-Sin
12. will not say "My house!",
Rev. 1-2. he swore by Nanna, Utu and Sumu-el.
3. If
4. he says "My house!",
5-6. he shall weigh out 1/3 mina (= 20 shekels) of silver.
7. And if
8. a claim (inim-gar-ra) arises,
9. he will answer it for him (in-na-ib-gi4-gi4).
10. Before Ili-ennam;
11. before Nidnuša;
12. before Danni-šid(?);
13. before Abba-duga;
14. before Iddin-Sin.
15. Month: Še-sag-ku5 (Larsa month 12; Nippur-based Southern-Mesopotamian calendar).
16. Year after (the year) the army (of Kiš was smitten) (mu us2-sa ugnim, abbreviated) (= Sumu-el 12).
Seal 1: Rim-Sin(?), son of Urnia.
```

### Notes / uncertain words
Metrology: Old Babylonian area (1 sar ≈ 36 m², given only as a reader's aid; metrology.md) and silver weight (9 shekels; penalty 1/3 mina = 20 shekels). No online edition of this tablet was found; the ATF is from CDLI. Published BIN 7 106; YNER 4 18; CBCY 2, p. 16 (per CDLI); none consulted.

ePSD2 (checked 2026-12-03 with curl -k): kislah 'threshing floor; uncultivated, uninhabited, cleared land; empty house lot' (234×); sam tila 'full price'; inim ŋar 'to sue, to make a legal claim'. The first witness, Ili-ennam, is also the neighbour named in obv. 2.

The seller Rim-Sin is a private person (High). The oath is 'mu {d}nanna {d}utu u3 su2-mu-dingir in-pa3', so the reigning king is Sumu-el. King Rim-Sin I of Larsa reigned decades later (a later oath parallel, TCL 10 50, swears 'u3 ri-im-{d}suen lugal', with lugal, under that king). The seal gives a patronymic, 'dumu ur-ni!-ia', whereas King Rim-Sin was the son of Kudur-mabuk [ref]. The name Rim-Sin, 'gift of Sîn', was a common private name [ref] (reviewer).

Year: 'mu us2-sa ugnim#' is heavily abbreviated. On the CDLI wiki list (year_names_sumu-el) the only Sumu-el name of the form 'mu us2-sa ugnim …' is year 12: 'mu us2-sa ugnim kiš{ki} ĝeš tukul ba-an-dab5 / ba-an-sig3' (year after the army of Kiš was smitten). The other army years have their own following names (year 4 → 5 has its own name; 5 → 6; 15 → 16). Year 13 is 'mu us2-sa-a-bi ugnim …', which this tablet does not write. Sumu-el 12 therefore is the only listed 'year after … army' name (Medium-high). Alternative unlisted variants cannot be excluded, and ugnim is damaged. That identification fits CDLI's date field Sumu-el.12.12. Middle Chronology: Sumu-el 12 ≈ 1883 BC (MC; Sumu-el 1894–1866 BC) [ref; reviewer].

**Scholarly disagreement (short year form).** The conventional identification is Sumu-el 12. An unlisted variant or a further damaged writing cannot be excluded (reviewer; scholarship-review.md disagreement 11). Our choice: Sumu-el 12, with that caveat.

'u4-kur2-še3 u4 nu-me-a-ak' is a stock Larsa formula meaning 'in future, in days to come' (Medium). Charpin, RA 111 (2017), on YBC 11121 i 4' (page not noted): 'la combinaison u₄-kúr-šè u₄-nu-me-a-ak est d'une grande banalité dans le royaume de Larsa à l'époque OB' (reviewer). Parallels: TCL 10 50 obv. 13 (identical); RA 73 74–75 (P479257) rev. 1 (u4 kur2-sze3 u4-nu-me-a-ka). Grammar: Attinger 2023 s.v. me, nu-me-a 'quoique n'étant pas, sans être' (with Krebernik, dubsar 17, 2020, 139 ff.; reviewer). So u4 nu-me-a(-ak) = '(of) the day(s) not being', i.e. the not-yet-existing future. The -ak is a genitive; the precise syntax (genitive of what) is [not verified].

in-na-ib-gi4-gi4 (rev. 9) is read as the seller's warranty to answer any third-party claim (Medium-high). A parallel Larsa sale (RA 73 74–75, P479257) writes 'inim gal2-la … ba-ni-ib-gi4-gi4' in the same slot (reviewer).

Seal: I could not improve on CDLI's reading. The photo (P292798.jpg) shows faint rollings, and the line art hatches most of line 1; line 2 is 'dumu ur-ni-ia'. Kept as 'Rim-Sin(?), son of Urnia' exactly as CDLI marks it. Context supports the restoration because the seller's seal is the one expected on an OB sale document (Medium; diplomatic practice per Charpin 2017 [general, page not checked]; reviewer).

Month še-sag11-ku5 = Larsa month 12 (Medium-high). Larsa used the Nippur-based 'Southern-Mesopotamian' calendar, in which the harvest month is 12 (Cohen 1993, 'Overview' and 'Larsa' chapter; reviewer). Cohen treats še-sag-ku5 and še-kin-ku5 as variant spellings at Umma, and Nippur's še-sag11-ku5 = 12 (CDLI month table). Caveat: Cohen notes there are no Larsa tablets dated before the Isin calendar spread, and a Sumu-el-period Larsa month list was not found (reviewer; [not verified] here).

### Revised after review (2026-12-03)
Confidence stays Medium-high. Year note corrected: Sumu-el 12 is the only listed 'mu us2-sa ugnim …' year; the draft's suggestion that it could refer to the years after 4 or 5 is withdrawn, with unlisted variants and the damaged ugnim still flagged, plus an MC date (≈ 1883 BC). 'u4-kur2-še3 u4 nu-me-a-ak' is now glossed as the stock Larsa formula 'in future, in days to come' (Charpin 2017; Attinger 2023 nu-me-a). The seller Rim-Sin is confirmed as a private person (oath by Sumu-el; seal patronymic vs Kudur-mabuk). Warranty supported by the RA 73 parallel. Seal left as CDLI's queried reading; it is not legible on the photo. Month 12 now cited from the Southern-Mesopotamian calendar (Cohen 1993), not only from CDLI's date field.

## P303502 — BPOA 07, 2730
- CDLI: https://cdli.earth/artifacts/303502 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/303502)
- One-line description: Ur III Drehem receipt of a dead animal: one female lamb, a mountain-sheep hybrid, died on day 10; received by Šulgi-iriĝu from Tahišatal.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: NCBT 01454 (Newell Collections of Babylonian Tablets, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 18.0 x 18.0 x 10.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.08.09.10
- Publications: BPOA 7 2730 (primary)
- Images: /workspace/sumerian-tablets/batch4/P303502/P303502.jpg, /workspace/sumerian-tablets/batch4/P303502/P303502_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261208)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
On day 10 Šulgi-iriĝu received from Tahišatal one dead female lamb, a hybrid of a mountain sheep. The month is Ezem-mah, the ninth month of the Drehem calendar before Šu-Suen’s third year. The year is the one in which the priest of Eridu was installed, the 8th year of King Amar-Suen. The edge says one sheep.
```

### Transliteration (CDLI ATF)
```
&P303502 = BPOA 7, 2730 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) kir11 a-udu hur-sag 
2. ba-usz2 u4 1(u)-kam 
3. ki tah-sza-tal-ta 
@reverse 
1. {d}szul-gi-iri-mu 
2. szu ba-ti 
3. iti ezem-mah 
4. mu en eridu{ki} ba-hun 
@left 
1. 1(disz) udu
```

### Tentative translation
```
Obv. 1. 1 female lamb, mountain-sheep hybrid (kir11 a udu hur-sag, lit. '(of) the semen of a mountain sheep'),
2. dead (ba-usz2), day 10,
3. from Tahišatal
Rev. 1. Šulgi-iriĝu
2. received.
3. Month: Ezem-mah (month 9 in the pre-Šu-Suen 3 Drehem calendar).
4. Year: "the en-priest(ess) of Eridu was installed" (= Amar-Suen 8).
Left edge: 1 sheep.
```

### Notes / uncertain words
Metrology: animal count. Parallel source: ORACC Ur III lemmatization of this tablet (admin/ur3/P303502). BDTNS was not cited (scripted search unavailable; reviewer).

ORACC lemmas: kir 'female lamb', a 'semen, sperm', udu 'sheep', hursaŋ 'mountain, foothills', uš 'to die'. The phrase is taken as 'mountain-sheep hybrid' (Medium-high), literally '(of) the semen of a mountain sheep'. Ozaki 2024 §3.4 (CDLB 2024:5): by analogy with 'maš2 a dara3', 'ud5 a dara4', 'gu4 a am' (domestic animal + a + wild male), 'A.LU hur-saĝ … should be read as a udu hur-saĝ … Beyond doubt, "water" here means "semen"', so these animals 'must have been hybrids'. He also documents deliberate crossbreeding ('…-e ak-de3', §4) (reviewer). The same phrase occurs elsewhere in the ORACC Ur III corpus: '1 sila4 a udu hur-sag' (ASJ 19 202 08), '1 sila4 ga a udu hur-sag' (SA 001b), '2 udu a udu hur-sag' (CUSAS 40-2 488), and '1 kir11 a-udu hur-sag' in TLB 3 127 (P134268) (reviewer).

**Scholarly disagreement (A.LU / a udu hur-sag).** (a) a udu = 'semen of (mountain) sheep' → hybrid: Ozaki 2024; Evosheep 2023 ('sheep (of) mountain sheep sperm … hybrid'). (b) a-lu = a breed or characteristic of sheep, or a ram: CAD A/1 374 s.v. alu A ('a fine breed of sheep'); PSD A/1 106 a-lu A 'meaning unknown'; ePSD1 alu 'ram'; Cohen, Annotated Sumerian Dictionary (2024) '(breed or characteristic of sheep)'. All of these are as quoted by Ozaki §2 (reviewer). (c) Fertility of the hybrids is also disputed: Evosheep says they were fertile (breeding rams 'udu a-udu hur-sag ĝeš-du3', PDT 2 1052 iii 24); Ozaki says 'whether these hybrids could leave their offspring remains unknown'. Our choice: 'mountain-sheep hybrid', with the a-lu 'breed' reading noted.

Year: Amar-Suen 8b (en eridu ba-hun; reference library year-names.md; CDLI wiki 8b names the en-priestess Ennungalanna). The date (AS 8, month 9, day 10) matches CDLI's date field (High). Ezem-mah = month 9 in the pre-Šu-Suen 3 Drehem calendar (see P135159; Firth CDLJ 2016:1; CDLI wiki). ORACC's automatic lemma tags ba-hun as huŋ 'to hire'; in year names it means 'was installed'. The edge total is 1 sheep.

### Revised after review (2026-12-03)
Confidence stays High. English of obv. 1 changed from 'offspring of a mountain sheep' to 'mountain-sheep hybrid' (Ozaki CDLB 2024:5), with the literal 'semen of a mountain sheep' kept in parentheses. A Scholarly disagreement note now flags the a-lu 'breed or ram' reading (CAD, PSD, ePSD1, Cohen ASD 2024) and the disputed fertility of the hybrids (Evosheep vs Ozaki). Month ezem-mah is specified as month 9 in the pre-ŠS 3 calendar.

## P130844 — Syracuse 293
- CDLI: https://cdli.earth/artifacts/130844 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/130844)
- One-line description: Ur III Umma field-work record: 900 sar of earth 'cut' at 15 sar per worker-day and 395 sar of hoeing at 5 sar per worker-day by the ox-drivers, foreman Agugu, sealed by Ur-Utu.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: SUL 373 (Syracuse University Library, Syracuse, New York, USA)
- Dimensions: not listed
- Date (CDLI): Šū-Suen.02.00.00
- Publications: TENUS 293 (primary)
- Images: /workspace/sumerian-tablets/batch4/P130844/P130844.jpg, /workspace/sumerian-tablets/batch4/P130844/P130844_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261208)
- **Category: Labor Records**
- **Confidence: Medium-high**

### Plain English
```
Nine hundred sar of earth were cut, perhaps by breaking up the soil, at a rate of 15 sar per worker-day, and 395 sar were hoed at 5 sar per worker-day. This was the labour of the ox-drivers. The foreman was Agugu, and the tablet is the sealed document of Ur-Utu. The year is the one in which the boat of Enki was caulked, the 2nd year of King Šu-Suen. The seal names Ur-Utu, son of Alla, the secretary.
```

### Transliteration (CDLI ATF)
```
&P130844 = Syracuse 293 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz'u) 5(gesz2) sar 
2. sahar ku5-ra2 1(u) 5(disz)-ta 
3. 6(gesz2) 3(u) 5(disz) sar 
4. al 5(disz) sar-ta 
@reverse 
1. a2 sza3-gu4-ka 
2. ugula a-gu-gu 
3. kiszib3 ur-{d}utu 
$ 1 line blank 
4. mu ma2 {d}en-ki ba-ab-du8 
@seal 1 
1. ur-{d}utu 
2. dumu al-la sukkal
```

### Tentative translation
```
Obv. 1. 900 sar (1(gesz'u) 5(gesz2) sar):
2. earth 'cut' (sahar ku5-ra2; exact operation unclear, perhaps breaking up the soil), at 15 sar per worker-day;
3. 395 sar (6(gesz2) 3(u) 5(disz) sar):
4. hoeing (al), at 5 sar per worker-day.
Rev. 1. Labour of the ox-drivers (a2 sza3-gu4-ka);
2. foreman: Agugu;
3. sealed document of Ur-Utu.
4. Year: "the boat of Enki was caulked" (= Šu-Suen 2).
Seal: Ur-Utu, son of Alla, the sukkal (secretary).
```

### Notes / uncertain words
Metrology: Ur III area in sar (not volume). Parallel source: ORACC Ur III lemmatization of this tablet (admin/ur3/P130844). BDTNS was not cited (scripted search unavailable; reviewer).

Numerals: 1(gesz'u) = 600 and 1(gesz2) = 60 (sign-readings.md), so obv. 1 = 600 + 300 = 900 and obv. 3 = 360 + 35 = 395. Implied labour (not written on the tablet): 900/15 = 60 and 395/5 = 79 worker-days, 139 in all.

The 15 and 5 sar figures are rates per worker-day, measured as area (High for the type of rate). Hoeing rates in this exact format are explicitly per man per day: 'al ak guruš-e u4 1(diš)-a 8(diš) sar-ta' (ITT 5 06942), 'N guruš u4 1(diš)-še3 al 7(diš) / 6(diš) sar-ta' (ITT 5 08233). 'al 5(diš) sar-ta' itself occurs at Umma (Banca d'Italia 2/2 38 r 4; ITT 3 05196 o 4). Search 'sar-ta al': 1176 hits; typical al rates are 2–10 sar (reviewer).

A volume reading is impossible (High). Ur III earth-moving by volume is rated in shekels (1/60 of a volume-sar) per man-day: 'N sar sahar guruš-e 7(diš) 1/2(diš) gin2-ta' / '1(u) gin2-ta' (BPOA 1 0779; BPOA 6 1183; Syracuse 144; Nisaba 15 0073; search 'gin2-ta sahar', 19 hits), i.e. 1/8–1/6 sar ≈ 2–3 m³. A rate of 15 volume-sar ≈ 270 m³ per man-day is impossible, so the 15 sar here is area. Another area-type parallel is '3(geš2) 2(u) sar u2 kul? sahar 1(u) sar-ta' (Nisaba 23 138 r 2) (reviewer).

The exact operation named 'sahar ku5-ra2' is uncertain (Low-medium). The string occurs only on this tablet in ORACC (search 'sahar ku5-ra2', 8 hits: the other 7 are all 'kab2-ku5-ra2 sahar si-ga', 'filling earth at the weir/regulator'; kab2-ku5 alone has 758 hits) (reviewer). ORACC lemmas: sahar 'soil, earth', kud 'to separate, cut off', al 'hoe, pickax', šagud 'ox driver', sukkal 'secretary, civil servant'. ePSD2 also lists kiŋ u sahar 'earth work'.

**Collation point (Low):** check whether obv. 2 really begins with SAHAR or with a damaged kab2-ku5 phrase. The line art (P130844_l.jpg) seems to begin with a multi-wedge sign compatible with SAHAR, but it is too small to decide (reviewer).

Year: short form of Šu-Suen 2b (see P122896; Medium-high). A dropped us2-sa (= ŠS 3, wiki 3a) cannot be excluded from the wording alone. CDLI dates it Šū-Suen.02.00.00. Middle Chronology: ŠS 2 ≈ 2034 BC (MC; Sallaberger & Schrakamp 2015) [ref; reviewer]. No month is given.

**Scholarly disagreement (short year form).** Conventional identification ŠS 2, with the ŠS 3 (dropped us2-sa) alternative noted. Our choice: ŠS 2, as in the CDLI date field.

### Revised after review (2026-12-03)
Confidence raised from Medium to Medium-high. Rates of 15 and 5 sar are now treated as per-worker-day area rates (parallels such as ITT 5 06942), and the volume reading is withdrawn as impossible (Ur III volume digging is rated in shekels of a sar per man-day). 'sahar ku5-ra2' is flagged as a hapax whose exact operation is unclear ('perhaps breaking up the soil'); a collation note asks whether obv. 2 might be a damaged kab2-ku5 phrase. Year kept as the ŠS 2 short form, with the 3a alternative and an MC date added.

## P342785 — RIME 4.04.01.04, ex. add066
- CDLI: https://cdli.earth/artifacts/342785 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/342785)
- One-line description: Early Old Babylonian clay-tablet copy of a Sîn-kāšid inscription (RIME 4.4.1.4, ETCSRI Q002241): the king of Uruk and of the Amnanum built his royal palace when he built the Eanna.
- Period: Early Old Babylonian (ca. 2000-1900 BC)
- Provenience: not listed
- Genre: Official or display (witness)
- Museum no.: NYPLC 495 (New York Public Library, New York, New York, USA)
- Dimensions: 105.0 x 62.0 x 27.0 mm (H x W x T)
- Date (CDLI): Sin-kashid.00.00.00
- Publications: none listed
- Images: /workspace/sumerian-tablets/batch4/P342785/P342785.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261208)
- **Category: History & Royal Inscriptions**
- **Confidence: High**

### Plain English
```
Sîn-kāšid, the mighty man, king of Uruk, king of the Amnanum, and provider of the Eanna, built the palace of his kingship when he built the Eanna.
```

### Transliteration (CDLI ATF)
```
&P342785 = RIME 4.04.01.04, ex. add66 
#atf: lang sux 
@tablet 
@obverse 
1. {d}suen-ga-szi-id 
2. nita kal-ga 
3. lugal unu{ki}-ga 
4. lugal am-na-nu-um 
5. u2-a e2-an-na 
6. u4 e2-an-na 
@reverse 
1. mu-du3-a# 
2. e2-gal 
3. nam-lugal-la-ka-ni 
4. mu-du3 
$ blank space
```

### Tentative translation
```
Obv. 1. Sîn-kāšid,
2. mighty man,
3. king of Uruk,
4. king of the Amnanum,
5. provider (u2-a) of the Eanna:
6. when (u4) the Eanna
Rev. 1. he built,
2-3. the palace of his kingship (e2-gal nam-lugal-la-ka-ni)
4. he built.
```

### Notes / uncertain words
Parallel source: ETCSRI composite Q002241, 'Sin-kašid 04 (RIME 4.04.01.04 composite)', https://oracc.museum.upenn.edu/etcsri/Q002241. ETCSRI lists this very exemplar among its sources ('[EX004] RIME 4.04.01.04, ex. add066'). RIME 4 (Frayne 1990) itself was not consulted; the translation of u2-a and the composite wording are taken via ETCSRI, which follows RIME 4 [ref; reviewer]. CDLI lists no publication; ETCSRI catalogues it as an 'add' exemplar (presumably added after RIME 4 was published; [not verified]). The draft's 'Early Old Babylonian … provenience not listed' is kept; ETCSRI places the composite at Uruk.

The tablet matches the 10-line composite line for line (obv. 1–6 = ll. 1–6, rev. 1–4 = ll. 7–10) (High). Spelling notes: CDLI '{d}suen-ga-szi-id' vs ETCSRI '{d}suen-ka3-ši-id' is the same GA sign (ka₃ = GA), and 'nita kal-ga' vs 'kalag-ga' is the same KAL sign. These are transliteration choices, not variants. Formula: 'nita kal-ga' mighty man; 'lugal am-na-nu-um' king of the Amnanum (an Amorite tribal group). 'u4 ... mu-du3-a' is a subordinate 'when ...' clause. The photo (P342785.jpg) shows a small tablet with six lines on the obverse and four on the reverse, matching the ATF.

'u2-a' = 'provider' is confirmed (High). ETCSRI (following RIME 4) translates the composite: 'When Sin-kašid, the powerful man, king of Unug, king of Amnanum, provider of the E-ana, built the E-ana, then he (also) built his royal palace'. Attinger 2023: u2-a s. 'pourvoyeur' (litt. 'nourriture eau'). ePSD2 has nam-u2-a 'status as provider, provisioner' (namua) (reviewer).

**Scholarly disagreement (u2-a).** (a) A noun 'provider', lit. 'food (and) water': Attinger 2023; ETCSRI/RIME. (b) A headless genitive 'the one of the plant / of the fodder (food)': G. Selz, ASJ 17 (1995) 273 n. 101; AOAT 253 (1998) 301 n. 93 (as cited by Attinger n. 5093; reviewer). Attinger objects that one would expect u2-k, not u2-a-k, and that u2-a ends in a vowel. Our choice: 'provider', the reading of RIME, ETCSRI and Attinger.

### Revised after review (2026-12-03)
Confidence stays High. The unverified 'conventional' gloss of u2-a is replaced by ETCSRI Q002241 (which lists this exact exemplar, ex. add066) and Attinger 2023 ('pourvoyeur'). A Scholarly disagreement note records Selz's alternative (headless genitive 'the one of the plant/food'; ASJ 17, 1995; AOAT 253, 1998). Spelling differences vs ETCSRI (ga/ka3, kal-ga/kalag-ga) are identified as the same signs, not variants. RIME 4 itself remains unconsulted and is cited via ETCSRI.

## P123951 — OIP 121, 221
- CDLI: https://cdli.earth/artifacts/123951 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/123951)
- One-line description: Ur III Drehem receipt: 10 sheep and lambs (fattened, aslum, fat-tailed) from Abbasaga, taken in charge by Nalu on day 10.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: OIM A04822 (Institute for the Study of Ancient Cultures West Asia & North Africa Museum, Chicago, Illinois, USA)
- Dimensions: 28.0 x 25.0 x 13.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.05.06.10
- Publications: OIP 121 221 (primary)
- Images: /workspace/sumerian-tablets/batch4/P123951/P123951.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261208)
- **Category: Receipts & Transactions; Accounts & Inventories**
- **Confidence: High**

### Plain English
```
On day 10 Nalu took charge, from Abbasaga, of 3 grain-fed sheep, 1 sheep, 1 aslum sheep, 1 fat-tailed sheep, and 4 lambs, 10 animals in all. The month is Akiti, the sixth month of the Drehem calendar before Šu-Suen’s third year. The year is the one in which the priest of Inana was installed, the 5th year of King Amar-Suen. The edge repeats 10.
```

### Transliteration (CDLI ATF)
```
&P123951 = OIP 121, 221 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) udu niga 
2. 1(disz) udu 
3. 1(disz) udu a-lum 
4. 1(disz) gukkal 
5. 4(disz) sila4 
6. u4 1(u)-kam 
@reverse 
1. ki ab-ba-sa6-ga-ta 
2. na-lu5 i3-dab5 
3. iti a2-ki-ti 
4. mu en-unu6-gal {d}inanna ba-hun 
@left 
1. 1(u)
```

### Tentative translation
```
Obv. 1. 3 grain-fed sheep (udu niga),
2. 1 sheep,
3. 1 aslum sheep (udu a-lum),
4. 1 fat-tailed sheep (gukkal),
5. 4 lambs,
6. day 10,
Rev. 1. from Abbasaga
2. Nalu
3. took charge.
4. Month: Akiti (month 6 in the pre-Šu-Suen 3 Drehem calendar).
5. Year: "the en-priest(ess) of Inana was installed" (= Amar-Suen 5).
Left edge: 10.
```

### Notes / uncertain words
Metrology: animal count. Parallel source: ORACC Ur III lemmatization of this tablet (admin/ur3/P123951). BDTNS was not cited (scripted search unavailable; reviewer).

Total checks: 3+1+1+1+4 = 10 = left edge (High). ORACC lemmas: niga '(to be) fattened', aslum 'a sheep' (written aslumx(A.LUM)), gukkal 'fat-tailed sheep', sila 'lamb'. Abbasaga and Nalu are lemmatized as personal names. The year is Amar-Suen 5b (year-names.md); CDLI dates it Amar-Suen.05.06.10 (High). Akiti = Drehem month 6 before Šu-Suen 3 (CDLI wiki ur_iii_calendars: 'The sixth month before Shu-Suen's third year'; High). AS 5 is before the ŠS 3 calendar reform (see P135159).

The breed sense of aslum is not specified in the ePSD2 gloss, so it is left untranslated, as 'aslum sheep'.

**Scholarly disagreement (aslum / A.LUM), optional.** ePSD2 reads aslum 'a sheep' (aslumx(A.LUM)). CAD A/1 takes (UDU.)A.LUM as an Akkadian loan *alu*, 'a fine breed of sheep', perhaps the maned sheep. PSD separates a-lum from a-lu (as quoted by Ozaki CDLB 2024:5 §2.1; reviewer). Our choice: leave 'aslum sheep' untranslated.

### Revised after review (2026-12-03)
Confidence stays High. Totals, year (AS 5b) and the translation are unchanged. Akiti is now specified as month 6 in the pre-Šu-Suen 3 Drehem calendar. An optional Scholarly disagreement note records CAD's *alu* 'fine breed' reading of A.LUM beside ePSD2 aslum; the English still leaves the word untranslated.

## P109065 — DAS 351
- CDLI: https://cdli.earth/artifacts/109065 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/109065)
- One-line description: Ur III Girsu letter-order fragment addressed to Abbakala (“say to ...”); the request itself is too broken to follow.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Letter
- Museum no.: AO 27540 (Louvre Museum, Paris, France)
- Dimensions: not listed
- Date (CDLI): --.--.00.00
- Publications: DAS 351 (primary)
- Images: /workspace/sumerian-tablets/batch4/P109065/P109065.jpg, /workspace/sumerian-tablets/batch4/P109065/P109065_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre-targeted draw (Letter pool, seed 20261209)
- **Category: Letters**
- **Confidence: Low**

### Plain English
```
This is a letter, and most of it is broken. It begins perhaps “to Abbakala” and then “say.” The next line is left untranslated: ki zu-ad-da-ni, it is one. The notes offer two readings of that line, the place of Zu-Addani is one, or a person named Ki-zu-Addani, it is one person. Then perhaps Nur-Šara, and the rest of the line is broken. On the back there is perhaps a place and a chariot, then broken lines, one of them perhaps mentioning a neck, and a last broken line.
```

### Transliteration (CDLI ATF)
```
&P109065 = DAS 351 
#atf: lang sux 
@tablet 
@obverse 
1. [...] ab-ba-kal-la# 
2. u3-na-a-du11 
3. ki zu-ad-da-ni 1(disz)-am3 
4. [nu?]-ur2?-{d}szara2 x x KA 
@reverse 
1. ki#? {gesz}gigir [x] 
2. NI [...] 
3. x BI gu2 x-kam 
4. [...]
```

### Tentative translation
```
Obv. 1. [To ...] Abbakala
2. say:
3. ki zu-ad-da-ni(?): it is one (1(disz)-am3) ...
4. Nur(?)-Šara ... ...
Rev. 1. place(?) ... chariot ([gesz]gigir) [...]
2. ... [...]
3. ... neck(?) (gu2) ...-kam
4. [...]
```

### Notes / uncertain words
Parallel source: ORACC Ur III text https://oracc.museum.upenn.edu/epsd2/admin/ur3/P109065. BDTNS was not cited (scripted search unavailable; reviewer). The tablet is published as DAS 351 (B. Lafont, Documents administratifs sumériens provenant du site de Tello conservés au Musée du Louvre, Paris 1985) [ref]; that copy was not consulted. Museum no.: Louvre AO 27540.

The opening 'PN u3-na-a-du11' ('to PN say:') is the standard Ur III letter-order formula (formulae.md; ORACC lemmatizes u3-na-a-du11 as dug 'to speak'). ORACC also lemmatizes Abbakala and Nu-ur2-Šara as personal names, and gigir as 'chariot'.

'ki zu-ad-da-ni 1(disz)-am3' cannot be decided (Low). 'zu-ad-da' occurs nowhere else in the ORACC Ur III corpus (1 hit = this line). Ad-da-ni is attested as a personal name ('1(diš) ad-da-ni', CUSAS 3 322 and 562, AUCT 1 381; 'a-tu ad-da-ni', NATN 920) (reviewer). '1(diš)-am3' with the enclitic copula is 'it is one' (grammar.md G5, Zólyomi 2017 §8.1; parallel 'kab2-ku5-bi 1(diš)-am3', 'its weir is one', ITT 5 06864) (reviewer). There is no -ta, so 'ki PN-ta' ('from PN') is not what is written. 'ki' may be 'place (of)', or the first sign of a name.

Possible renderings: (a) 'the place of Zu-Addani(?) is one (single)'; (b) 'Ki-zu-Addani(?) (PN): it is one (person)'. The English leaves the string uninterpreted as 'ki zu-ad-da-ni(?): it is one' and does not translate 'Zuadda(ni)' as a place.

The reverse cannot be read further on the photo (High for 'nothing more legible on this image'). The reverse is heavily abraded, and the line art is mostly hatching; nothing is visible beyond the CDLI ATF (reviewer). The original (Louvre AO 27540) or the DAS 351 copy could still help.

### Revised after review (2026-12-03)
Confidence stays Low. Obv. 3 is no longer translated as 'at the place of Zuadda(ni)(?)'. It is now left as 'ki zu-ad-da-ni(?): it is one', with both options in the notes: (a) 'the place of Zu-Addani(?) is one'; (b) 'Ki-zu-Addani(?) (PN): it is one (person)'. 'zu-ad-da' is a hapax in ORACC Ur III; Addani is a known personal name; 1(diš)-am3 is the enclitic copula. The reverse still cannot be read further on the photo or line art.

## P256219 — CDLI Literary 000381, ex. 030
- CDLI: https://cdli.earth/artifacts/256219 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/256219)
- One-line description: Old Babylonian Nippur tablet (tablet & envelope) with lines 181-214 of the Lament for Nippur: the 7th kirugu (Enlil relents; Nippur and the Ekur restored), its ĝišgiĝal, and the first line of the 8th.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Literary (ETCSL 2.02.04 Lament for Nippur (witness) Nippur Lament; 24x13 lines)
- Museum no.: UM 29-15-419 + UM 29-15-419b (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Date (CDLI): not listed
- Publications: none listed
- Images: /workspace/sumerian-tablets/batch4/P256219/P256219.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre-targeted draw (Literary + Royal Inscription pool, seed 20261210)
- **Category: Religion & Mythology**
- **Confidence: Medium (sense guided by ETCSL; many small variants)**
- Parallel source: ETCSL composition 2.2.4, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.2.2.4

### Plain English
```
The city is asked how long its brickwork will look upward in tears. Its lord, the great mountain Enlil, called Mullil, has taken the lament off the brickwork and made the city’s mood favourable. Father Enlil, lord of all lands, commanded that the city be restored, and mother Ninlil laid prayers before him. The brickwork of Nippur had asked him to steady the trembling and to rebuild its house and its women’s quarters. After he decided, Enlil removed the distress he himself had turned on the city. He brought back joy and daylight, promised choice beer and syrup poured out to overflowing, and said it was time to stop the lament. He told the city, which had been living as if no one were there, that Nippur had placated his holy heart and that he had returned. He decreed a great fate and a long reign for the true city and for Nippur, the second of those names broken on the tablet.

He commanded him, identified in the parallel text as Išme-Dagan, that the Ekur, a broken name, should shine like the day. In the Ki-ur, also broken, he brought in daylight like true daylight rising, and perhaps a shrine. Ninlil decreed the city’s fate in the Ĝaĝišua. Enlil and Ninlil founded daises in the Ekur, perhaps dined there, and enjoyed choice beer. They planned to settle the people securely, brought the devastated people back, and gathered children who had been turned away from their mothers. The people perhaps go with the city to their strongholds. The great mountain Enlil has returned to the shrine Nippur.

This is the seventh section of the poem. A short refrain says: how you suffer, and how exhaustion wears your heart down. It is perhaps the refrain of that section. The next line opens the following section: at your feet, Sumer and Akkad are to be restored. The rest of the tablet is blank.
```

### Transliteration (CDLI ATF)
```
&P256219 = UM 29-15-419 + UM 29-15-419b 
#atf: lang sux 
@tablet 
@obverse 
1. sze#-eb en3-sze3 er2-ra a-sze-er-ra i-bi2 mi#-ni#-ib-zi-zi#-zi 
>>Q000381 181 
2. a2-sze u3-mu-un-zu kur gal {d}mu-ul-lil2 an ki#-a dirig-ga 
>>Q000381 182 
3. sze-eb-zu a-sze-er ib2-ta-an#-e3-a ur5#-zu in#-sa6#-ge# 
>>Q000381 183 
4. i3-ne-esz2 uru2 u3-mu-un-zu arhusz# sza3#-ne#-sza4 za-a-ar# ma-ra-an-tuku-a 
>>Q000381 184 
5. a-a {d}mu-ul-lil2 u3-mu-un-zu# kur-kur-ra-ka gur-ru-za bi2-in-du11-ga 
>>Q000381 185 
6. ama gal {d}nin-lil2-le a-ra-zu-a u3-gul mu-ni-in-gar-ra 
>>Q000381 186 
7. nibru{ki} sag sag3-ge-bi gar-ra sze-eb in-na-an-du11-ga-a 
>>Q000381 187 
8. e2!(GA2)-gu10 du3-ma-ab ama5#-gu10 sig9-ma-ab in-na-an-du11-ga-a 
>>Q000381 188 
9. sza3-ba-ni-a ad i-ni-in-gi4-esz-a e-ne-eg3 bi2-in-esz-a 
>>Q000381 189 
10. {d}mu-ul-lil2 e-ne-eg3 zi du11-ga-ni-a in-na#-gen-na 
>>Q000381 190 
11. e2 zi ag2 ha-lam-ma ba-e-a-ak-a sa6-ga-asz i-ni-in-ku4-ra 
>>Q000381 191 
12. ag2 ur5-ra-ra e-ra-ni-ib2-gi4-a e-ne ib2-ta!(AB)-an-ed3-de3 
>>Q000381 192 
13. sig9-ga-bi mu-un-du3-un-na-gin7 hul2 u4 mi-ni-in-ku4-ra 
>>Q000381 193 
14. za-pa-ag2 kurun2 lal3 dirig-sze3 bala-bala-e na-ag2-sze3 bi2-ib-tar-re 
>>Q000381 194 
15. ib2-si u4 en3-sze3 er2 gul-e e-ne e-ra-an-du11-ga 
>>Q000381 195 
16. ag2 mu-lu nu-tuku-gin7 ba-til3-le-na-asz na-ag2-zu in-tar#-ra 
>>Q000381 196 
17. uru2-gu10 sza3 ku3-gu10 mu-e-szi-hug za-a-ar ma-ra-an-gur-ra-am3# 
>>Q000381 197 
18. nibru{ki} sza3 ku3-gu10 mu-e-szi-hug za-a-ar ma-ra-an-gur-ra-am3 
>>Q000381 198 
19. uru2# zi# na#-ag2 gal-zu in-tar-re bala-zu in-su3-u4-da 
>>Q000381 199 
20. [nibru{ki}] na#-ag2 gal-zu in-tar-re bala-zu in-su3-u4-da 
>>Q000381 200 
21. [e2-kur-ra] u4-gin7# kar2#-kar2#-ka e-ne in-na-an-du11-ga 
>>Q000381 201 
22. [ki-ur3]-ra# u4 zi-gin7# e3#-a# x esz3 u4# ma#-ra#-an#-[ku4-ra] 
>>Q000381 202 
@reverse 
1. [{d}nin]-lil2#-le ga2-gesz#-szu2-a#-ka# na-ag2#-zu in#-[tar-ra] 
>>Q000381 203 
2. [{d}en]-lil2# {d}nin-lil2-le e2-kur-ra bara2 mu#-[ni-in-ri-esz-a] 
>>Q000381 204 
3. [sza3-bi]-a# u2 mi-ni-ib-su3-su3-de3 kurun2 mi-ni-[in-dug3-ge-esz-a] 
>>Q000381 205 
4. sag#-ge6# ki-tusz#-ba gi-ne2-de3 ad-bi mu-un-gi4#-esz#-a 
>>Q000381 206 
5. ug3# sug#-za3#-ge4 ba-ab-gu7-a-asz za-a-ar ma-ra-ab-lah4 
>>Q000381 207 
6. dumu ama-ni ba-da-an-gur-re-esz-a gu2 mu-un-gar-re-esz 
# several erased signs 
>>Q000381 208 
7. nam-lu2-ulu3 ki-sag-gal2-la-ba ba-e-de3-re7-esz-a 
>>Q000381 209 
8. esz3 nibru{ki} kur gal {d}mu-ul-lil2-le za-a-ar ma-ra-an-gur-ra-am3!# 
>>Q000381 210 
9. ki-ru-gu2 imin-kam-ma-am3 
>>Q000381 211 
10. ur5-zu a-gin7 i3-tab#! sza3 sag3 a-gin7 i3-kusz2#-u3#-de3-en 
>>Q000381 212 
11. gesz-gi4-gal2 ki-ru-gu2-da-kam 
>>Q000381 213 
12. a2!-sze me-ri-zu-a ki-en-gi ki-uri# ki-bi gi4-gi4-da 
>>Q000381 214 
$ double ruling 
$ rest blank
```

### Tentative translation
```
(Line numbers are ETCSL c.2.2.4 = CDLI composite Q000381.)
181 (obv. 1). How long will the brickwork lift its eyes upward in tears and lamentation?
182-183 (2-3). Now your lord, the great mountain Mullil (Enlil), surpassing in heaven and earth, has removed lament from your brickwork; he has made your mood favourable.
184 (4). Now, city, your lord, who felt compassion and pity for you,
185 (5). father Mullil, your lord of all lands, who commanded that you be restored,
186 (6). and the great mother Ninlil, who laid prayers and supplications before him there,
187-188 (7-8). and the brickwork of Nibru, which said to him 'Steady the trembling!' and 'Build my house, restore my women's quarters!',
189 (9). — when he had taken counsel within himself and decided the matter,
190 (10). Mullil, who found his true word of command agreeable,
191 (11). who entered with favour the true house that had suffered destruction,
192 (12). — he himself removes what he had turned upon you in distress.
193 (13). Just as he had silenced you, (so) he made joy and daylight enter again;
194 (14). he decreed as your fate the sound of choice beer and syrup poured out to overflowing.
195 (15). 'Enough! It is time to stop the lament,' he himself said to you.
196 (16). Because you had been living in neglect (lit. 'like something without anyone'), he who decreed your fate (said):
197 (17). 'My city, you have placated my holy heart towards you.' He has returned to you!
198 (18). 'Nibru, you have placated my holy heart towards you.' He has returned to you!
199 (19). True city, he has decreed your great fate and made your reign long!
200 (20). [Nibru], he has decreed your great fate and made your reign long!
201 (21). He himself commanded him (= Išme-Dagan, per ETCSL) that [the Ekur] should shine like the day;
202 (22). [In the Ki-ur], like true daylight, rising … (x) shrine(?) …, he has brought daylight in for you.
203 (rev. 1). Ninlil has decreed your fate in the Ĝaĝišua.
204 (2). Enlil and Ninlil founded daises in the Ekur;
205 (3). there they dined(?) (variant u2 ... su3-su3-de3, unclear) and enjoyed choice beer;
206 (4). they took counsel to make the black-headed people secure in their dwellings.
207 (5). The people who had been devastated they brought back to you;
208 (6). they gathered together the children turned away from their mothers.
209 (7). The populace goes with you(?) to their strongholds;
210 (8). Shrine Nibru, the great mountain Mullil has returned to you!
211 (9). It is the 7th kirugu (section).
212 (10). How you suffer! How exhaustion wears your heart down!
213 (11). It is the ĝišgiĝal of(?) the kirugu.
214 (12). Now, at your feet, Sumer and Akkad are to be restored ...
(double ruling; rest blank)
```

### Notes / uncertain words
Parallel source: ETCSL c.2.2.4 and t.2.2.4 (local copies in refs/). The standard edition is S. Tinney, The Nippur Lament (Philadelphia 1996) [ref, not consulted]. The tablet matches ETCSL lines 181-214 line for line, ending at l. 214 with a double ruling.

The one-line description of the first draft ('end of the 6th kirugu and start of the 7th') was wrong. ETCSL places the 6th kirugu at l. 178 and its ĝišgiĝal at 179-180. Lines 181-211 are therefore the whole 7th kirugu (l. 211 'ki-ru-gu2 7-kam-ma-am3' closes it), 212-213 are its ĝišgiĝal, and 214 opens the 8th section (8th kirugu at l. 244) (High; reviewer).

My English closely follows the ETCSL translation (t.2.2.4), which renders lines in blocks, so line-level wording is my own split of ETCSL's sentences, adjusted for tablet variants. ePSD2: kirugu 'a division notation in certain literary compositions'; ŋešgiŋal 'a musical refrain'. The Mullil and u3-mu-un spellings are Emesal forms. Rev. 1 '[{d}nin]-lil2' and other bracketed words are restorations from the composite. CDLI records it as a 'tablet & envelope' with no publication. Category remains Religion & Mythology; ETCSL's catalogue files city laments under 'Compositions with a historical background', so a second category History & Royal Inscriptions would be defensible (optional; left unchanged).

**Scholarly disagreement (addressee of in-na-an-du11-ga, l. 201).** The composite names Išme-Dagan only at ll. 172, 276 and 308, never in 181-214, so leaving the name out of the Sumerian is right. But the tablet's l. 201 has in-na-an-du11-ga 'he said to him' (dative -na-). ETCSL (following Tinney 1996 [ref, not consulted]) identifies that 'him' with Išme-Dagan (antecedent at composite l. 172): 'Enlil himself has commanded Išme-Dagan that the E-kur should shine like the day'. ETCSL does the same at l. 214 ('they command Išme-Dagan'), where the composite has only the infinitive gi4-gi4-da; no name is added there. A strictly literal rendering would leave 'him' unresolved. Our choice: keep 'him' and add the name in brackets with 'per ETCSL' (Medium-high; reviewer).

Variants against the composite (from the ATF; not all checked on the photo):
- 183 (obv. 3) in-sa6-ge for in-sag9-ga.
- 184 (obv. 4) word order arhuš šag4-ne-ša4.
- 185 (obv. 5) u3-mu-un-zu kur-kur-ra-ka ('your lord of all lands') vs composite u3-mu-un kur-kur-ra-ke4; the English adds 'your'.
- 187 (obv. 7) gar-ra (no -ab) … in-na-an-du11-ga-a vs ĝar-ra-ab … -ga-am3.
- 188 (obv. 8) the two nouns are swapped (tablet e2!(GA2) du3 / ama5 sig9; composite ama5 du3 / e2 sig9); the English follows the tablet.
- 189 (obv. 9) e-ne-eg3 bi2-in-esz-a vs e-ne-ej3-bi bi2-in-dug4-ga.
- 190 (obv. 10) in-na-gen-na vs in-de3-a-ĝen-na.
- 195 (obv. 15) er2 gul-e for gul-la.
- 199-200 in-tar-re vs in-tar-ra-am3. The tablet's form looks marû ('decrees'; methodology D, grammar.md G3). Low; noted only, and the English keeps 'has decreed'.
- 202 (obv. 22) u4 zi-gin7 e3-a x esz3 u4 ma-ra-an-[ku4-ra] vs composite ud zid ba-an-e3-am3 ud ma-ra-ni-in-kur9-ra-am3. The English now follows the tablet ('like true daylight, rising … (x) shrine(?) …'), not ETCSL's 'steady daylight shines'.
- 204 (rev. 2) {d}nin-lil2-le vs -bi.
- 205 (rev. 3) u2 … su3-su3-de3 for sug4-sug4-ge-eš (kept 'dined(?)'; ETCSL 'They dined there and enjoyed choice beer').
- 207 (rev. 5) ba-ab-lah4 for ma-ra-an-lah4-e-eš.
- 208 (rev. 6) erased signs.
- 209 (rev. 7) ba-e-de3-re7-eš for mu-e-de3-re7-eš.
- 213 (rev. 11) ĝeš-gi4-ĝal2 ki-ru-gu2-da-kam vs composite ĝeš-gi4-ĝal2-bi-im; translated 'it is the ĝišgiĝal of(?) the kirugu', not 'its ĝišgiĝal'.

### Revised after review (2026-12-03)
Confidence stays Medium (still guided by ETCSL, with many small variants). The description is corrected: this is the whole 7th kirugu, its ĝišgiĝal, and the first line of the 8th, not the end of the 6th and start of the 7th. Line 201 now keeps the dative 'to him' and adds '(= Išme-Dagan, per ETCSL)' in brackets, with a Scholarly disagreement note (ETCSL/Tinney vs an unresolved 'him'). Line 185 adds 'your' (tablet u3-mu-un-zu). Line 202 follows the tablet ('like true daylight…') instead of ETCSL's 'steady daylight shines'. Line 213 is 'the ĝišgiĝal of(?) the kirugu', not 'its ĝišgiĝal'. The variants list now includes 185, 189, 190, 199-200 (marû in-tar-re, noted only), 202, 204 and 213, and says the two nouns (not the two commands) are swapped in l. 188.

## P410608 — CDLI Literary 000482, ex. 060
- CDLI: https://cdli.earth/artifacts/410608 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/410608)
- One-line description: Old Babylonian round school tablet: line 45 of the praise poem Lipit-Eštar B, written once on each face: Nuska the chief minister is Lipit-Eštar’s helper.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Literary (CUSAS 42: Lipit-Eštar B l. 45 | ETCSL 2.05.05.02 Lipit-Ishtar B ('Tetrad no. 1') (witness))
- Museum no.: CUNES 49-08-133 (Department of Near Eastern Studies, Cornell University, Ithaca, New York, USA)
- Dimensions: 73.0 x 74.0 x 28.0 mm (H x W x T)
- Date (CDLI): not listed
- Publications: CUSAS 42 627 (primary); Gadotti, Alhena, & Kleinerman, Alexandra, forthcoming (history)
- Images: /workspace/sumerian-tablets/batch4/P410608/P410608.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre-targeted draw (Literary + Royal Inscription pool, seed 20261210)
- **Category: School Work; History & Royal Inscriptions**
- **Confidence: High (identification via CDLI composite Q000482 and ETCSL c.2.5.5.2 l. 45)**
- Parallel source: ETCSL composition 2.5.5.2, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.2.5.5.2

### Plain English
```
Both faces of this round school tablet carry the same line. Nuska, perhaps called the prince, the chief minister, is your helper in all matters. A published translation of the same line says that chief minister Nuska is your aid in all matters.
```

### Transliteration (CDLI ATF)
```
&P410608 = CDLI Literary 000482, ex. 60 
#atf: lang sux 
@tablet 
@obverse  
1-2. {d#}nusku# nun#? sukkal# mah# a2#-tah# inim#-ma#-zu  
>>Q000482 045 
@reverse 
1-2. {d#}nusku# nun#? sukkal mah a2#-tah inim#-ma!-zu! 
>>Q000482 045
```

### Tentative translation
```
Obverse (lines 1-2, = composite line 45): Nuska, the prince(?), the chief minister, (is) your helper in all matters.
Reverse (lines 1-2, = composite line 45): (the same).
(ETCSL's block translation of lines 40-50 renders l. 45 'Chief minister Nuska is your aid in all matters.')
```

### Notes / uncertain words
Parallel source: ETCSL c.2.5.5.2 l. 45 and t.2.5.5.2 (local copies in refs/); CDLI composite Q000482. CUSAS 42 627 commentary was not consulted.

ETCSL composite l. 45 is '{d}nuska sukkal-mah a2-tah inim-ma-zu-um'. The tablet (both faces) has '{d#}nusku# nun#? sukkal# mah# a2#-tah# inim#-ma#-zu', with an extra 'nun?' ('prince') and without the final -um. The missing -um is the 3sg enclitic copula /am/, not 2sg 'you are'. Composite '… a2-tah inim-ma-zu-um' = -zu 'your' + /am/ → -zu-um, 'is your helper'. The same pattern is in l. 44 'maškim kalag-ga-zu-um' ('is your mighty commissioner'); the 2sg is '-me-en' in l. 46 (pad3-da-me-en). Copula: Zólyomi 2017 §8.1 (grammar.md G5) (High; reviewer). Dropping the copula on a school extract does not change the sense.

'a2-tah inim-ma-zu': Attinger 2023 cites exactly this line: a2-taḫ enim-ma-k 'aide, soutien dans (toutes) les circonstances' ou 'aide/soutien dans les affaires', Lipit-Eštar B 45 (reviewer). English: 'Nuska, the prince(?), the chief minister, (is) your helper in all matters' (High). ePSD2: atah 'helper'; sukkalmah 'an official', conventionally 'chief minister / grand vizier' (conventional rendering, flagged as such; lexicon.md).

'nun?' is not in the ETCSL composite, and the photo (P410608.jpg) is too worn to confirm it. It is kept as '(prince?)' in brackets, marked as a reading by the CUSAS 42 editors via CDLI. Low that it really is nun (reviewer).

Categorized under School Work and History & Royal Inscriptions as royal praise poetry for Lipit-Eštar of Isin; it is not a royal inscription in the strict sense. ETCSL's catalogue places 'Royal praise poetry' (2.5, Isin dynasty) in its section of compositions with a historical background (reviewer; checked there). This is the same type of round Cornell school tablet as P410979 (batch 2), from the same CUSAS 42 group (here no. 627).

### Revised after review (2026-12-03)
Confidence stays High (identification via the composite and ETCSL l. 45). The missing -um is now identified as the 3sg copula 'is', not 'you are'. The English is 'Nuska, the prince(?), the chief minister, (is) your helper in all matters', following Attinger 2023 on this line. 'nun?' is kept in brackets as a CUSAS 42/CDLI reading, marked Low and unverifiable on the photo. The dual category is kept, with the note that this is a royal praise poem, not a royal inscription.

## P105244 — BCT 2, 003
- CDLI: https://cdli.earth/artifacts/105244 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/105244)
- One-line description: Ur III Umma account of livestock arrears: 5 'mountain' sheep, ewes, female goats and billy goats owed (stated total 195); taken in charge by Utu-ge(?), with the accounting period running from the year 'the accounts of the hoe(s) were made' (Šulgi 21) to month Dal of the year 'Simurrum was destroyed' (Šulgi 25).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: A.0594_1982 (Birmingham Museums and Art Gallery, Birmingham, UK)
- Dimensions: 45.0 x 38.0 x 18.0 mm (H x W x T)
- Date (CDLI): Šulgi.21.00.00, Šulgi 25.05.00
- Publications: OLZ 89 540 (collation); BCT 2 3 (primary)
- Images: /workspace/sumerian-tablets/batch6/P105244/P105244.jpg, /workspace/sumerian-tablets/batch6/P105244/P105244_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Accounts & Inventories**
- **Confidence: Medium (structure and dates good; the total does not match the items as transliterated; line rev. 2 and the name in rev. 3 uncertain)**

### Plain English
```
This is an account of livestock still owed: 5 mountain sheep, 85 ewes, 12 female goats, and 102 billy goats. The stated total is 195 mixed sheep and goats, which does not match those figures as they are written. It is a deficit. After the account, its withdrawals were booked out, and Utu-ge, the name uncertain, took charge. The account runs from the year the accounts of the hoes were made, perhaps, the 21st year of King Šulgi, to month Dal of the year Simurrum was destroyed, his 25th year.
```

### Transliteration (CDLI ATF)
```
&P105244 = BCT 2, 003 
#atf: lang sux 
@tablet 
@obverse 
1. la2-ia3 5(disz) udu kur 
2. 1(gesz2) 2(u) 5(disz) u8 
3. 1(u) 2(disz) x ud5 
4. 1(gesz2) 4(u) 2(disz) masz2 
$ blank space 
5. szunigin 3(gesz2) 1(u) 5(disz) udu masz2 hi-a 
@reverse 
1. la2-ia3-am3 
2. egir6 nig2-ka9-ta zi-zi-ga-bi i3-zi 
3. {d#}utu-ge6-ke4 i3-dab5 
4. mu nig2-ka9#-ak# al#-la-ta 
5. iti dal 
# text moved to next line 
6. mu si-mu-ru-um{ki} ba-hul-sze3 
7. nig2-ka9#-bi ba-a
```

### Tentative translation
```
Obv. 1. Arrears (la2-ia3): 5 'mountain' sheep (udu kur),
2. 85 ewes (u8),
3. 12 ... female goats (ud5),
4. 102 billy goats (maš2);
(blank space)
5. total: 195 sheep and goats, mixed (hi-a).
Rev. 1. It is a deficit (la2-ia3-am3).
2. After the account (egir6 nig2-ka9-ta), its withdrawals (zi-zi-ga-bi) were booked out(?) (i3-zi);
3. Utu-ge(?) ({d}utu-ge6-ke4) took charge (i3-dab5).
4. From the year 'the accounts of the hoe(s)(?) were made' (mu nig2-ka9 ak al-la-ta)
5. (to) month Dal (Umma month 5)
6. of the year 'Simurrum was destroyed' (mu si-mu-ru-um{ki} ba-hul-sze3):
7. its account was made (nig2-ka9-bi ba-a(k)).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P105244, fetched 2026-12-14 with curl -k; refs/oracc_P105244.html). BCT 2 (the Birmingham edition) and the OLZ 89 collation were not consulted. BDTNS not consulted.

Metrology: animals are simple counts; Ur III sexagesimal place values: 1(geš2) = 60, so 1(geš2) 2(u) 5(diš) = 85, 1(geš2) 4(u) 2(diš) = 102, 3(geš2) 1(u) 5(diš) = 195 (methodology B).

**Arithmetic does not agree (High that it does not; cause unknown).** 5 + 85 + 12 + 102 = 204, but the total in obv. 5 is 195, 9 fewer. The line art (P105244_l.jpg) shows hatched (damaged) areas after the numbers in obv. 2 and obv. 3, and obv. 3 has an unread 'x' before ud5. So one of the numbers may be read wrongly or incompletely, or the scribe erred. Do not 'correct' it; the edition or a collation (OLZ 89, 540 is a collation) may resolve it [not verified].

Glosses (ePSD2 / ORACC lem.): la2-ia3 = laʾu 'arrears; surplus' (ePSD2; lexicon.md); udu kur = udukurak 'a breed of sheep' (ePSD2 udukurak, 116 attestations, Ur III); literally 'mountain sheep', kept as a breed name. u8 'ewe', ud5 = uzud '(female) goat', maš2 'billy goat' (ORACC lem.); hi-a 'mixed, assorted' (ORACC lemmatizes as hi 'to mix'). nig2-ka9 = niŋkas 'account' (ePSD2). zi-zi-ga-bi i3-zi: ORACC lemmatizes both as zig 'to rise'; in accounts zi-ga = 'expenditure, withdrawal'. 'After the account, its withdrawals were withdrawn/booked out' is my reading of the syntax (Medium-low). 

Name in rev. 3: ATF {d}utu-ge6-ke4; ORACC leaves it as UTU.MI (unnormalized PN). -ke4 = ergative of a name ending in -k (or a genitive; grammar.md G4). Rendered 'Utu-ge(?)', reading and normalization uncertain [not verified].

**Year names (rev. 4-6).** 'mu nig2-ka9 ak al-la' is Šulgi 21d in the CDLI wiki list ('mu nig2-ka9 ak al-la', 'Year: The accounting of the hoes'; also 22c and 23a with mu us2-sa). ORACC's automatic lemmatization of this tablet takes al-la as a personal name 'Alla' and the first 'mu' as 'name'. The wiki year-name entry is the better guide (methodology C: automatic lemmas are hints only). Whether al-la means 'hoe(s)' in this year name or is something else is not settled here: the gloss is the wiki's [not verified]. 'mu si-mu-ru-um{ki} ba-hul' = Šulgi 25b (wiki) or the short form of Ibbi-Suen 3 (year-names.md). Šulgi 25 is chosen because the account opens in Šulgi 21 and CDLI's date field gives 'Šulgi.21.00.00, Šulgi 25.05.00'. So this is a closing account for about 4 years: Š 21 to Š 25 month 5 ≈ 2072-2068 BC (MC; Šulgi 2092-2045, Sallaberger & Schrakamp 2015 via scholarship-review.md §5). -ta ... -še3 = 'from ... to'.

Month dal = Umma month 5 (CDLI wiki ur_iii_calendars, Umma list: še-sag-ku5, sig4, še-kar-ra-gal2-la, nesag, dal).

'nig2-ka9-bi ba-a(k)' (ba-a for ba-ak): 'its account was made' (ORACC: niŋkas + ak 'to do') (High).

**Scholarly disagreement (al-la in rev. 4).** ORACC's automatic lemma: personal name Alla. CDLI wiki: part of the Šulgi 21 year name, 'hoes'. Our choice: the year name, because the CDLI date field and the -ta ... -še3 span both need a year here.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: ATF kept verbatim; place values checked; total mismatch (204 vs 195) flagged, not corrected; year names checked on the CDLI wiki (Š 21d, Š 25b) with MC dates; ORACC lemma 'Alla' rejected in favour of the year name, with reasons.


## P112435 — Kyoto 30
- CDLI: https://cdli.earth/artifacts/112435 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/112435)
- One-line description: Ur III Umma loan receipt: Akala (scribe, his seal) takes 1/3 shekel of silver, with interest '1', from Inim-Šara; month Pa-u'e, year 'the wall was built' (probably Šulgi 37).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: KUJ — (Kyoto University, Kyoto, Japan)
- Date (CDLI): Šulgi.37.11.00
- Publications: Kyoto Kyoto 30 (primary)
- Images: /workspace/sumerian-tablets/batch6/P112435/P112435.jpg, /workspace/sumerian-tablets/batch6/P112435/P112435_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Receipts & Transactions**
- **Confidence: Medium-high for the main sense; Low for the interest figure and the year (short form)**

### Plain English
```
Akala took one third of a shekel of silver from Inim-Šara. The interest is written as 1, but the unit is not given, and that figure is uncertain. The month is Pa-u'e, the eleventh month at Umma. The year is the one in which the wall was built, probably the 37th year of King Šulgi, though the short year name is uncertain. The seal names Akala the scribe, son of someone whose name is broken.
```

### Transliteration (CDLI ATF)
```
&P112435 = Kyoto 30 
#atf: lang sux 
@tablet 
@obverse 
1. igi-3(disz)-gal2 ku3-babbar 
2. masz2-bi 1(disz) 
3. ki inim-{d}szara2-ta 
4. a-kal-la i3-dab5 
5. iti pa4-u2-e 
@reverse 
1. mu bad3 ba-du3 
@seal 1 
1. a-[kal-la] 
2. dub-[sar] 
3. dumu x-[...]
```

### Tentative translation
```
Obv. 1. 1/3 (shekel) of silver (igi-3-gal2 ku3-babbar),
2. its interest (maš2-bi): 1 (unit not written);
3. from Inim-Šara
4. Akala took (i3-dab5).
5. Month: Pa-u'e (Umma month 11).
Rev. 1. Year: 'the wall was built' (mu bad3 ba-du3; probably Šulgi 37).
Seal 1. Akala,
2. scribe (dub-[sar]),
3. son of x-[...].
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P112435, fetched 2026-12-14; refs/oracc_P112435.html). The Kyoto edition was not consulted. BDTNS not consulted.

Metrology: Ur III weight system, 1 shekel (gin2) = 180 grains (še); igi-3-gal2 = 1/3 (ORACC: igi n ŋal, the fraction 'one third'); with silver and no unit written, a third of a shekel is the normal reading (≈ 2.8 g, reader's aid only, taking 1 shekel ≈ 8.3 g; metrology.md) (High).

maš2-bi 1(diš): ORACC lemmatizes maš as 'interest (on a loan)' (ePSD2 maš [INTEREST]; see batch4 P122896). The unit of '1' is not written. At the standard Ur III silver rate of 20 % a year (lexicon.md, P121569), the interest on 1/3 shekel would be 1/15 shekel = 12 grains, so '1' is not a straightforward 20 % figure in shekels or grains. It might be 1 (sila of barley?) or a scribal shorthand; I cannot tell [not verified]. (Interest unit: Low.)

i3-dab5 'took, took charge of' (ePSD2 dab 'to seize, take, hold'): here the borrower 'takes' the silver, which is the usual way an Ur III loan receipt records the debtor receiving it; the debtor's own seal (Akala) supports this (Medium-high).

Names: ORACC normalizes a-kal-la as 'Ayakala'. The tablet writes a-kal-la, not a-a-kal-la (the Umma governor's name in P211784 of this batch), so 'Akala' is kept as written; ORACC's normalization may simply merge the spellings [not verified]. inim-{d}šara2 = Inim-Šara ('word of Šara').

Month pa4-u2-e = Umma month 11: the CDLI wiki ur_iii_calendars lists it after {d}li9-si4 (9) and UR / ezem-šulgi (10), before {d}dumu-zi; CDLI's date field (Šulgi.37.11) agrees (Medium-high; the wiki list does not number this month).

**Year (Scholarly disagreement / ambiguity).** 'mu bad3 ba-du3' is shorter than any formula in the CDLI wiki lists. Closest: Šulgi 37c 'mu bad3 ma-da ba-du3' ('the wall of the land was built'), which CDLI's date field follows (Šulgi.37.11). Ibbi-Suen 6b short form is 'mu bad3-gal ba-du3' (year-names.md), and Šu-Suen 4b/5 (the Amorite wall) use 'mu-du3' with the king's name. Our choice: Šulgi 37 ≈ 2056 BC (MC), as CDLI, but Low-medium because the wording lacks ma-da. Prosopography (Inim-Šara, Akala) could decide it; not checked.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: fraction and silver weight checked; interest figure flagged as unresolved (does not fit 20 %); ORACC's 'Ayakala' normalization not adopted; month number taken from the wiki list and CDLI field; short year form flagged with alternatives.


## P211784 — SANTAG 6, 298
- CDLI: https://cdli.earth/artifacts/211784 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/211784)
- One-line description: Ur III Umma receipt: 10 (units of) bread 'du' from Insasa, under the sealed document of the governor Ayakala, within the bala obligation; year after the Amorite wall (Šu-Suen 5); sealed with Ayakala's servant seal dedicated to Šu-Suen.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: Erm 08013 (State Hermitage Museum, St. Petersburg, Russian Federation)
- Date (CDLI): Šū-Suen.05.00.00 (us2 year)
- Publications: SANTAG 6 298 (primary)
- Images: /workspace/sumerian-tablets/batch6/P211784/P211784.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Receipts & Transactions**
- **Confidence: Medium-high (formulaic; the bread qualifier 'du' and the unit of '10' uncertain)**

### Plain English
```
Ten units of bread, perhaps loaves, of an uncertain ordinary kind called du, came from Insasa under the sealed document of the governor Ayakala, within the bala obligation. The year is the year after Šu-Suen, king of Ur, built the Amorite wall, his 5th year. The seal says that Ayakala, governor of Umma, is the servant of Šu-Suen, mighty king, king of Ur and of the four quarters.
```

### Transliteration (CDLI ATF)
```
&P211784 = SANTAG 6, 298
#atf: lang sux
@tablet
@obverse
1. 1(u) ninda du
2. ki in-sa6-sa6-ta
3. kiszib3 ensi2-ka
4. a-a-kal-la
5. sza3 bala-a
@reverse
$ seal impression
1. mu us2-sa {d}szu-{d}suen lugal uri5{ki}-ma-ke4 bad3 mar-tu mu-du3
@seal 1
@column 1
1. {d}szu-{d}suen
2. lugal kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
@column 2
1. a-a-kal-la
2. ensi2
3. umma{ki}
4. ARAD2-zu
```

### Tentative translation
```
Obv. 1. 10 (loaves? of) bread, 'du' (ordinary?) (ninda du),
2. from Insasa;
3. sealed document (kišib3) of the governor (ensi2-ka):
4. Ayakala.
5. Within the bala (ša3 bala-a).
Rev. (seal impression)
1. Year after (mu us2-sa): 'Šu-Suen, king of Ur, built the Amorite wall' (= Šu-Suen 5).
Seal, col. 1: 1. Šu-Suen, 2. mighty king, 3. king of Ur, 4. king of the four quarters (an-ub-da limmu2-ba):
col. 2: 1. Ayakala, 2. governor (ensi2) 3. of Umma, 4. (is) your servant.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P211784, fetched 2026-12-14; refs/oracc_P211784.html). SANTAG 6 (the edition) not consulted. BDTNS not consulted.

'ninda du': ORACC's automatic lemma takes du as 'to go' (imperfect of ĝen), which makes no sense here (methodology C). In Ur III accounts 'du' after ninda or kaš is usually understood as a quality term, 'ordinary', opposed to 'fine' (saĝ) [not verified: I found no ePSD2 entry for 'ninda du' or 'kaš du' on 2026-12-14]. The ORACC Ur III corpus has 990 hits for 'ninda du' (prefix search, so it includes ninda du8), showing the phrase is common. Kept as 'bread, du (ordinary?)'. The unit of '10' is not written; bread is often counted in sila or by the piece, so 'loaves?' is a guess (Low).

kišib3 = kišib 'cylinder seal; sealed tablet' (ePSD2; lexicon.md). ensi2-ka: genitive -ak of ensik 'governor', i.e. '(the) seal of the governor', followed by his name (grammar.md G4) (Medium-high). ša3 bala-a: 'in the bala', the rotating provincial tax/service obligation (ORACC lemmatizes bala 'to turn, rotate'; the administrative sense 'bala duty' is conventional) [not verified this session].

Year: CDLI wiki year_names_shu-suen no. 5: 'mu us2-sa {d}šu-{d}suen lugal uri5{ki}-ma-ke4 bad3 mar-tu mu-ri-iq ti-id-ni-im mu-du3'. The tablet omits 'mu-ri-iq ti-id-ni-im' (Muriq-Tidnim, the wall's name); the rest matches. Šu-Suen 5 ≈ 2031 BC (MC; Šu-Suen 2035-2027, Sallaberger & Schrakamp 2015 via scholarship-review.md §5). CDLI date field: Šū-Suen.05 (us2 year). Note 6a adds 'mu us2-sa-a-bi' at the end, which the tablet lacks (High for ŠS 5). No month is written.

Seal: a standard Ur III 'servant' seal dedicated to the king (ORACC lem.: lugal kalag 'mighty king', an-ub-da limmu2 'four quarters', arad 'servant'). Ayakala as governor of Umma under Šu-Suen is consistent with the seal and the date.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: ORACC 'du = to go' rejected; 'ordinary' marked not verified; year name matched to the wiki (ŠS 5) with the omitted wall name noted; MC date given.


## P290864 — BPOA 06, 1168
- CDLI: https://cdli.earth/artifacts/290864 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/290864)
- One-line description: Ur III Umma note of arrears: 880+[...] bales of fresh reed owed, to be made good by Lu-igisasa, for the period from month Dal to day 20 of month Min-eš; year 'the en-priestess of Nanna was chosen by omen' (Šulgi 43); sealed by Lu-igisasa, scribe, servant of Ur-Lisi, governor of Umma.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 00593 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 49.0 x 43.0 x 17.0 mm (H x W x T)
- Date (CDLI): Šulgi.43.05.00, Šulgi.43.07.20
- Publications: CBCY 3 p. 034, NBC 00593 (citation); BPOA 6 1168 (primary)
- Images: /workspace/sumerian-tablets/batch6/P290864/P290864.jpg, /workspace/sumerian-tablets/batch6/P290864/P290864_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Accounts & Inventories**
- **Confidence: Medium (formula clear; total partly broken; short year form)**

### Plain English
```
Lu-igisasa is to replace arrears of 880 bales of fresh reed, plus a further number that is broken. The period runs from month Dal, the fifth month at Umma, to month Min-eš, the seventh month, until 20 days had passed. The year is the one in which the priestess of Nanna was chosen by omen, the 43rd year of King Šulgi. The seal names Lu-igisasa the scribe as servant of Ur-Lisi, governor of Umma.
```

### Transliteration (CDLI ATF)
```
&P290864 = BPOA 6, 1168
#atf: lang sux
@tablet
@obverse
1. la2-ia3 1(gesz'u) 4(gesz2) 4(u) [...] gu-nigin2 gi-zi
2. la2-ia3 su-su lu2-igi-sa6-sa6
3. iti dal-ta
# some text moved to next line
4. iti min-esz3
5. u4 2(u)-am3 zal-la-asz
6. mu en {d}nanna masz-e i3-pa3
@reverse
$ blank space
# seal impression
@seal 1
@column 1 
1. ur-{d}li9-si4 
2. ensi2 
3. umma{ki} 
@column 2 
1. lu2-igi-sa6-sa6 
2. dub-sar 
3. ARAD2-zu 
$ (following Mayr; Seal of Ur-Lisi given in edition)
```

### Tentative translation
```
Obv. 1. Arrears (la2-ia3): 880 [+ ...] bales (gu-nigin2) of fresh reed (gi-zi);
2. arrears to be replaced (su-su) by Lu-igisasa.
3. From month Dal (Umma month 5)
4. (to) month Min-eš (Umma month 7),
5. until 20 days had passed (u4 2(u)-am3 zal-la-aš).
6. Year: 'the en-priestess of Nanna was chosen by omen' (Šulgi 43).
Rev. (blank space; seal impression)
Seal, col. 1: 1. Ur-Lisi, 2. governor (ensi2) 3. of Umma:
col. 2: 1. Lu-igisasa, 2. scribe, 3. (is) your servant.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P290864, fetched 2026-12-14; refs/oracc_P290864.html). ORACC's version of the seal is a royal seal (Šulgi, nita kalag-ga, lugal Urim ... Ur-Lisi ensi2 Umma, arad), while CDLI's ATF gives the Ur-Lisi / Lu-igisasa seal with the comment '(following Mayr; Seal of Ur-Lisi given in edition)'. CDLI's ATF is followed; the seal reading is a point to check against BPOA 6 [not verified]. BPOA 6 and CBCY 3 not consulted.

Numbers: 1(geš'u) = 600, 4(geš2) = 240, 4(u) = 40, so 880, followed by a break [...] (methodology B; place values as in the batch-4 header). The total is at least 880 bales (High for 880, the rest lost).

Glosses: la2-ia3 = laʾu 'arrears' (ePSD2); gu-nigin2 = guniŋin 'bale' (ePSD2, 1,357 attestations, Lagash II-OB); gi-zi = gizi 'fresh reed' (ePSD2). su-su: ORACC lemmatizes sug 'to replace' (lexicon.md: la2-ia3 su-ga 'repaid arrears'). Here the reduplicated marû form is taken as 'to be replaced, to be made good' (grammar.md G3: marû for future/obligation) (Medium). zal 'to pass (time)' (ORACC lem.); u4 2(u)-am3 zal-la-aš: '(until) the 20th day had passed', with -aš terminative (Medium).

Months: dal = Umma 5, min-eš3 = Umma 7 'before Amar-Suen's 7th year and after Šu-Suen's 2nd year' (CDLI wiki ur_iii_calendars), so Šulgi 43 uses min-eš3 as month 7, as expected. CDLI's date field (Šulgi.43.05, Šulgi.43.07.20) agrees.

**Year (ambiguous short form).** 'mu en {d}nanna maš-e i3-pa3' = short form of Šulgi 43b 'mu en-ubur-zi-an-na en-{d}nanna maš-e maš2-e i3-pa3' (CDLI wiki). Amar-Suen 4c/4d also choose an en of Nanna by omen ('mu en-mah-gal-an-na en-{d}nanna maš2-e i3-pa3'; 'mu en-{d}nanna {d}amar-{d}suen-ra ki-ag2-an-na maš2-e i3-pa3'). The Ur-Lisi seal and CDLI's date field point to Šulgi 43 ≈ 2050 BC (MC). The tablet writes maš-e (as in Š 43b) rather than maš2-e (as in AS 4c/d), which slightly favours Šulgi [observation; not verified as diagnostic]. Ur-Lisi's term as governor of Umma was not checked this session [not verified].

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: place values checked (880 + break); marû su-su rendered as obligation; months numbered from the wiki; short year form compared with Š 43b and AS 4c/d; seal discrepancy between CDLI and ORACC noted.


## P106496 — BIN 05, 062
- CDLI: https://cdli.earth/artifacts/106496 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/106496)
- One-line description: Ur III Umma receipt: 10 female goats and 35 billy goats, goats of the emblem (šu-nir) of Ninura, received from Abbani by a runner (kas4); year 'Enmahgalanna was installed' (Amar-Suen 4).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 02719 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): Amar-Suen.04.00.00
- Publications: BIN 5 62 (primary); CBCY 3 114, NBC 02719 (citation)
- Images: /workspace/sumerian-tablets/batch6/P106496/P106496.jpg, /workspace/sumerian-tablets/batch6/P106496/P106496_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Receipts & Transactions**
- **Confidence: Medium (clear wording; the role of the šu-nir goats and of the 'runner' as receiver uncertain)**

### Plain English
```
A runner took charge of 10 female goats and 35 billy goats, goats of the emblem of Ninura, from Abbani. Whether the runner is the receiver, and what role the emblem goats play, is uncertain. The year is the one in which Enmahgalanna was installed, the 4th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P106496 = BIN 05, 062 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) ud5 
2. 3(u) 5(disz) masz2 
3. masz2 szu-nir-ra {d}nin-ur4-ra 
4. ki a-ab-ba-ni-ta 
@reverse 
1. kas4 i3-dab5 
2. mu en-mah-gal-an-na ba-hun
```

### Tentative translation
```
Obv. 1. 10 female goats (ud5),
2. 35 billy goats (maš2):
3. goats of the emblem (šu-nir) of Ninura,
4. from Abbani
Rev. 1. the runner (kas4) took charge (i3-dab5).
2. Year: 'Enmahgalanna was installed' (Amar-Suen 4).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P106496, fetched 2026-12-14; refs/oracc_P106496.html). BIN 5 and CBCY 3 not consulted. BDTNS not consulted.

Arithmetic: 10 + 35 = 45 goats; no total is written (place values: 1(u) = 10, 3(u) 5(diš) = 35) (High).

Glosses: ud5 = uzud '(female) goat', maš2 'billy goat' (ORACC lem.; lexicon.md); šu-nir = šunir 'emblem' (ePSD2 šunir [EMBLEM], 533 attestations), the cult standard of a deity; {d}nin-ur4-ra = Ninura, goddess worshipped at Umma (ORACC: DN Ninura). 'Goats of the emblem of Ninura' probably means animals assigned to (offerings for) the goddess's emblem; the exact administrative sense is not known to me [not verified]. kas4 = kaš 'runner, courier' (ePSD2 kaš [RUNNER]). The text says only 'runner', with no name; a runner as the receiving party is unusual and may mean 'the courier' acting for someone (Low-medium for that interpretation; the reading kas4 itself is not in doubt per CDLI).

Year: CDLI wiki amar-suen_year-names 4b 'mu en-mah-gal-an-na en-{d}nanna ba-hun-ga2'. The tablet omits en-{d}nanna (the same abbreviation is in year-names.md for P106691, AS 4b). 5a adds mu us2-sa, absent here. Amar-Suen 4 ≈ 2041 BC (MC; Amar-Suen 2044-2036). CDLI date field: Amar-Suen.04 (High). No month written. ORACC's automatic lemmatization takes Enmahgalanak as a PN and ba-hun as huŋ 'to hire'; in year names this verb is conventionally 'installed' (of a priestess), as in year-names.md (methodology C).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: numbers checked; year matched to wiki AS 4b with MC date; ORACC 'hire' noted and not followed; uncertain sense of šu-nir goats and the unnamed runner flagged.


## P128499 — RTC 346
- CDLI: https://cdli.earth/artifacts/128499 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/128499)
- One-line description: Ur III Girsu 'messenger text': beer rations (5, 5, 3 and 5 sila) for four sukkal-envoys who came from Anšan and went to Ur; month 'Festival of Dumuzi' (Girsu month 6); no year.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: AO 03483 (Louvre Museum, Paris, France)
- Date (CDLI): 00.00.06.00
- Publications: RTC 346 (primary)
- Images: /workspace/sumerian-tablets/batch6/P128499/P128499.jpg, /workspace/sumerian-tablets/batch6/P128499/P128499_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Accounts & Inventories**
- **Confidence: High for the content; Medium for the name readings; no year, so no date beyond the month**

### Plain English
```
This is a messenger text with no year, only a month. Four envoys who came from Anšan and went to Ur received beer: 5 sila for Nanna-dalla, 5 sila for perhaps Durra-ili, 3 sila for Aršiah, and 5 sila for perhaps Ili-kiah. The month is the Festival of Dumuzi, the sixth month at Girsu.
```

### Transliteration (CDLI ATF)
```
&P128499 = RTC 346 
#atf: lang sux 
@tablet 
@obverse 
1. 5(disz) sila3 kasz 
2. {d}nanna-dalla sukkal 
3. 5(disz) sila3 kasz 
4. dur-ra-i3-li2 sukkal 
5. 3(disz) sila3 kasz 
6. ar-szi-ah sukkal 
@reverse 
1. 5(disz) sila3 kasz 
2. i3-li2-ki-ah sukkal 
3. an-sza-an{ki}-ta gen-na 
4. uri2{ki}-sze3 gen#-na# 
# sic uri2 in copy 
5. iti ezem-{d}dumu-zi
```

### Tentative translation
```
Obv. 1. 5 sila of beer:
2. Nanna-dalla, envoy (sukkal);
3. 5 sila of beer:
4. Durra-ili(?), envoy;
5. 3 sila of beer:
6. Aršiah, envoy;
Rev. 1. 5 sila of beer:
2. Ili-kiah(?), envoy;
3. (they) came from Anšan,
4. (and) went to Ur.
5. Month: Festival of Dumuzi (Girsu month 6).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P128499, fetched 2026-12-14; refs/oracc_P128499.html). RTC (Thureau-Dangin 1903) not consulted. Standard Girsu 'messenger text' type (compare the messenger text in batch 1, /workspace/sumerian-tablets/translations.md).

Metrology: Ur III capacity, sila3 ≈ 1 litre (reader's aid; metrology.md). Total 5 + 5 + 3 + 5 = 18 sila of beer; no total is written (High).

Glosses: kaš 'beer'; sukkal: ePSD2 'secretary, civil servant'; in messenger texts sukkal is conventionally rendered 'envoy, messenger' (a courier-official) [conventional rendering, flagged]. an-ša-an{ki} = Anšan, in Elam (ORACC SN Anšan). ĝen 'to go' (ORACC): gen-na '(who) came/went', a non-finite participle; the -ta / -še3 cases give 'from Anšan' and 'to Ur'. The ATF note says the copy has uri2{ki} 'sic'; uri2{ki} and uri5{ki} are both ordinary ATF spellings of Ur, so the meaning is not affected (ORACC lemmatizes Urim) [not verified what exactly the editor flagged as sic].

Names: {d}nanna-dalla = Nanna-dalla (ORACC). dur-ra-i3-li2 and i3-li2-ki-ah are left unnormalized by ORACC (Dur.ra.i₃.li₂, I₃.li₂.ki.ah); they look Akkadian but the normalizations 'Durra-ili' and 'Ili-kiah' are mine (Low). ar-ši-ah = Aršiah (ORACC), likely a foreign (non-Sumerian, non-Akkadian) name [not verified].

Month: ezem-{d}dumu-zi = Girsu month 6 (CDLI wiki lagash_ii_calendar, which says the Lagash II names are almost the same as early Šulgi Girsu usage); CDLI's date field '00.00.06.00' agrees. No year is written, so the tablet cannot be dated within Ur III from its text alone.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: sila amounts and total checked; sukkal flagged as a conventional rendering versus ePSD2's gloss; name normalizations marked as mine; month number taken from the wiki.


## P120096 — MVN 18, 735
- CDLI: https://cdli.earth/artifacts/120096 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/120096)
- One-line description: Badly damaged Ur III (Umma) tablet: only a possible 'reed mat(?)' (kid?), the foreman (ugula) Ur-nigar, month Lisi and the start of a Šu-Suen year name survive; the seal is illegible.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: MM 1125 (Montserrat Museum, Barcelona, Spain)
- Dimensions: 42.0 x 36.0 x 16.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.01.09.00
- Publications: MVN 18 735 (primary); AuOr. Suppl. 11 735 (history)
- Images: /workspace/sumerian-tablets/batch6/P120096/P120096.jpg, /workspace/sumerian-tablets/batch6/P120096/P120096_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Other**
- **Confidence: Low (most of the text is lost; type of transaction unknown)**

### Plain English
```
Most of this tablet is lost, and the kind of transaction is unknown. What survives is perhaps a reed mat, the foreman Ur-nigar, month Lisi, the ninth month at Umma, and the start of a year name, probably the 1st year of King Šu-Suen. The seal cannot be read.
```

### Transliteration (CDLI ATF)
```
&P120096 = MVN 18, 735 
#atf: lang sux 
@tablet 
@obverse 
1. [...] kid? [...] 
2. [...] x x x 
3. ugula# ur-nigar[{gar}] 
@reverse 
1. iti {d}li9-[si4] 
$ seal impression 
2. mu {d}szu-{d}suen# [lugal] 
@seal 1 
$ (legend broken)
```

### Tentative translation
```
Obv. 1. [...] reed mat(?) (kid?) [...]
2. [...] ... [...]
3. foreman (ugula): Ur-nigar.
Rev. 1. Month: Lisi (Umma month 9),
(seal impression)
2. Year: 'Šu-Suen [(is) king]' (probably Šu-Suen 1).
Seal: legend broken.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P120096, fetched 2026-12-14; refs/oracc_P120096.html), which lemmatizes kid as 'a reed mat or woven object', ugula 'overseer, foreman', Urniŋar (PN), month Lisin, and Šu-Suen + lugal. MVN 18 and AuOr Suppl. 11 not consulted. The line art (P120096_l.jpg) shows the left third of the obverse broken away and the middle of the obverse abraded; only a few signs remain in obv. 1-3.

kid? = kid 'reed mat' (ORACC lem.); the sign is marked uncertain in the ATF, so 'reed mat(?)' (Low). With only 'ugula PN' left, the text could be a delivery by, or a labour/ration entry for, the team of the foreman Ur-nigar; I do not choose between these, so the category is 'Other' (content lost). ur-nigar{gar} = Ur-nigar (ORACC Urniŋarak).

Month {d}li9-si4 = Umma month 9 (CDLI wiki ur_iii_calendars, Umma list after e2-iti-6; CDLI date field Šū-Suen.01.09 agrees).

**Year (broken).** 'mu {d}šu-{d}suen# [lugal]' is restored by CDLI as Šu-Suen 1, i.e. 1b 'mu {d}šu-{d}suen lugal(-am3)' (CDLI wiki year_names_shu-suen). Since the end of the line is broken, a longer Šu-Suen formula beginning 'mu {d}šu-{d}suen lugal uri5{ki}-ma-ke4 ...' (2b, 3b, 4b, 6b, 7b) cannot be ruled out from the wording; the line art leaves little room for a long formula on the reverse, which favours the short ŠS 1 form (Medium-low). Šu-Suen 1 ≈ 2035 BC (MC).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: nothing restored beyond CDLI's brackets; ORACC lemma 'kid' kept as a hint with (?); year restoration discussed with alternatives; category 'Other' because the transaction type is lost.


## P124671 — Orient 16, 053 47
- CDLI: https://cdli.earth/artifacts/124671 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/124671)
- One-line description: Ur III Drehem transfer of suckling lambs on days 6, 8 and 10 of month 'Festival of An' (month 11): Urim-kidu takes charge, booked out from Dudu; year 'Šu-Suen erected the great stele for Enlil and Ninlil' (Šu-Suen 6); royal servant seal.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: WML 51.63.001 (World Museum Liverpool, Liverpool, UK)
- Date (CDLI): Šū-Suen.06.11.06, Šū-Suen.06.11.10
- Publications: Orient 16 (pp. 1-110) p. 53 47 (primary)
- Images: /workspace/sumerian-tablets/batch6/P124671/P124671.jpg, /workspace/sumerian-tablets/batch6/P124671/P124671_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Receipts & Transactions**
- **Confidence: Medium (frame formula and date High; the destinations ma-NE-še3 / 2 mun?-na-še3 / 2 min-na-še3 unresolved; seal owner uncertain)**

### Plain English
```
On days 6, 8, and 10 of the Festival of An, the eleventh month at Drehem, suckling lambs were transferred. A broken number went for ma-NE, and single lambs went for two destinations whose names cannot be read. Urim-kidu took charge, and they were booked out from Dudu. The year is the one in which King Šu-Suen erected the great stele for Enlil and Ninlil, his 6th year. The seal is a royal servant seal, but the servant’s name is uncertain.
```

### Transliteration (CDLI ATF)
```
&P124671 = Orient 16, 053 47
#atf: lang sux
@tablet
@obverse
1. [x] sila4 ga
2. ma-NE-sze3
3. 1(disz) sila4 ga
4. 2(disz) mun?-na-sze3
5. u4 6(disz)-kam
6. 1(disz) sila4 ga
7. 2(disz) mun?-na-sze3
8. u4 8(disz)-kam
@reverse
1. 1(disz) sila4 ga
2. 2(disz) min-na-sze3
3. u4 1(u)-kam
4. uri5{ki}-ki-du10 i3-dab5
5. [ki] du-u2-du-ta
6. ba-zi
7. iti ezem-an-na
8. [mu] {d}szu-{d}suen lugal [na-ru2]-a-mah {d}en-lil2 [{d}]nin-lil2-ra mu-ne-[du3]
@seal 1
@column 1
1. {d}szu-{d}suen
2. lugal kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
@column 2
1. lugal-x-da-x
2. ki gu4? muhaldim?
3. ARAD2-[zu]
```

### Tentative translation
```
Obv. 1. [x] suckling lamb(s) (sila4 ga)
2. for ma-NE (ma-NE-še3; meaning unknown);
3. 1 suckling lamb
4. for '2 mun?-na' (2(diš) mun?-na-še3; meaning unknown);
5. day 6.
6. 1 suckling lamb
7. for '2 mun?-na';
8. day 8.
Rev. 1. 1 suckling lamb
2. for '2 min-na' (2(diš) min-na-še3; meaning unknown);
3. day 10.
4. Urim-kidu took charge (i3-dab5);
5. [from] Dudu
6. booked out (ba-zi).
7. Month: Festival of An (ezem-an-na; Drehem month 11).
8. [Year]: 'Šu-Suen, the king, erected the great stele for Enlil and Ninlil' (= Šu-Suen 6).
Seal, col. 1: 1. Šu-Suen, 2. mighty king, 3. king of Ur, 4. king of the four quarters:
col. 2: 1. Lugal-x-da-x(?), 2. ... ox(?) ... cook(?) (ki gu4? muhaldim?), 3. (is) your servant.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P124671, fetched 2026-12-14; refs/oracc_P124671.html). Orient 16 (the edition) not consulted. BDTNS not consulted.

Numbers: lambs [x] + 1 + 1 + 1 = 3 + [x]; no total written (High for the legible figures).

Glosses: sila4 ga 'suckling lamb' (ORACC: sila 'lamb' + ga 'milk'; ePSD2 sila [LAMB]); i3-dab5 'took charge' (ePSD2 dab); ki PN-ta ... ba-zi 'booked out from PN' (ORACC zig 'to rise'; the Drehem transfer formula: one official receives, the other's account is debited) (High for the frame).

**Unresolved (Low).** ma-NE-še3 (obv. 2), 2(diš) mun?-na-še3 (obv. 4, 7) and 2(diš) min-na-še3 (rev. 2) are destinations or purposes in the terminative (-še3). ORACC takes ma-NE as an unnormalized PN and mun as 'salt', which gives no sense ('for 2 salt'). An ORACC Ur III corpus search (2026-12-14) found 'mun?-na-še3' only on this tablet (and one doubtful 'igi? mun?' in ASJ 19, 211 32), and 'min-na-še3' here and in two unrelated contexts. The obverse 'mun?' and reverse 'min' are probably the same word, one of them misread or written differently; the line art (P124671_l.jpg) does not settle it for me. Left untranslated [not verified]. 

Names: uri5{ki}-ki-du10 = Urim-kidu (ORACC Urimkidug); du-u2-du = Dudu (ORACC). 

Seal: CDLI col. 2 '1. lugal-x-da-x / 2. ki gu4? muhaldim? / 3. ARAD2-[zu]'. The line art's seal transcription has four lines in col. 2, with line 3 apparently '...ki-du10-...' and line 4 'ir11-[zu]', which would fit a seal of [Urim]-kidu, the receiver. This differs from the CDLI ATF and is my reading of the hand copy, not verified (Low). The ORACC 'ox' and 'cook' lemmas are hints only.

Month: ezem-an-na. CDLI wiki ur_iii_calendars: the Drehem calendar was shifted after Šu-Suen 3 (še-sag-ku5 became month 1, a2-ki-ti month 7). On that basis ezem-an-na is month 11 in Šu-Suen 6 (my inference from the wiki, which does not number this month; CDLI's date field Šū-Suen.06.11.06 / .11.10 agrees).

Year: CDLI wiki year_names_shu-suen 6b 'mu {d}šu-{d}suen lugal uri5{ki}-ma-ke4 na-ru2-a mah {d}en-lil2 {d}nin-lil2-ra mu-ne-du3'. The tablet omits 'uri5{ki}-ma-ke4' and partly restores [na-ru2]-a; otherwise it matches (High). 7a = 'mu us2-sa ... na-ru2-a mah mu-du3' (not this). Šu-Suen 6 ≈ 2030 BC (MC).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: frame formula and dates checked against the wiki; ORACC 'salt' rejected as meaningless; terminative destinations left untranslated; seal discrepancy between CDLI and the hand copy flagged.


## P130654 — Syracuse 103
- CDLI: https://cdli.earth/artifacts/130654 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/130654)
- One-line description: Ur III Umma sealed receipt: 27 sheepskins 'a-gar-x gu7-a' for (the use of) the farmers, from Dadaga, under the seal of Lugal-ukkene; intercalary month(?); year 'Simurrum and Lullubum destroyed for the 9th time' (Šulgi 44).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: SUL 206 (Syracuse University Library, Syracuse, New York, USA)
- Date (CDLI): Šulgi.44.13.00 (intercalated)
- Publications: TENUS 103 (primary)
- Images: /workspace/sumerian-tablets/batch6/P130654/P130654.jpg, /workspace/sumerian-tablets/batch6/P130654/P130654_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: Receipts & Transactions**
- **Confidence: Medium (frame and date good; the skin qualifier a-gar-x gu7-a and the month sign uncertain)**

### Plain English
```
Twenty-seven sheepskins of an uncertain kind went for the farmers, from Dadaga, under the seal of Lugal-ukkene. The month may be the extra, intercalary month. The year is the one in which Simurrum and Lullubum were destroyed for the ninth time, the 44th year of King Šulgi. The seal names Lugal-ukkene, perhaps a scribe, son of someone whose name is broken.
```

### Transliteration (CDLI ATF)
```
&P130654 = Syracuse 103 
#atf: lang sux 
@tablet 
@obverse 
1. 2(u) 7(disz) kusz udu a-gar-x gu7-a 
2. mu engar-sze3 
3. ki da-da-ga-ta 
4. kiszib3 lugal-ukken-ne2 
@reverse 
1. iti diri? 
2. mu su-mu-ru-um{ki} lu-lu-bum2 a-ra2 1(u) la2 1(disz)-kam ba-hul 
@seal 1 
1. lugal-ukken-ne2 
2. dub#?-[sar?] 
3. dumu [...]
```

### Tentative translation
```
Obv. 1. 27 sheepskins (kuš udu), 'a-gar-x gu7-a' (treated with agar? / of pasture-fed sheep?),
2. for the farmers (mu engar-še3),
3. from Dadaga;
4. sealed document (kišib3) of Lugal-ukkene.
Rev. 1. Month: Extra (diri?; Umma intercalary month 13),
2. Year: 'Simurrum (and) Lullubum were destroyed for the 9th time' (= Šulgi 44).
Seal 1. Lugal-ukkene,
2. scribe(?) (dub#?-[sar?]),
3. son of [...].
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P130654, fetched 2026-12-14; refs/oracc_P130654.html). TENUS (Sigrist, Syracuse) not consulted. BDTNS not consulted.

Number: 2(u) 7(diš) = 27 (High).

Glosses: kuš 'skin, hide', udu 'sheep', gu7 'to eat, consume' (ORACC lem.); engar 'farmer' (ORACC; often 'ploughman'); mu X-še3 'on account of, for X' (ORACC lemmatizes mu as 'name', which is the literal source of this idiom) (Medium-high). kišib3 'sealed document' (lexicon.md).

**'a-gar-x gu7-a' (Low).** The x is an unread sign (line art: the phrase runs onto the right edge). Two readings are possible and I cannot decide between them: (1) a tanning term: hides that have 'eaten' (absorbed) a-gar3, a substance used in leather working [not verified: I recall this from Ur III leather texts but found no ePSD2 entry with this sense; ePSD2 agar has only 'meadow' and 'lead']; (2) 'sheep that grazed (ate) the meadow' (ePSD2 agar [MEADOW], written a-gar3), i.e. skins of pasture-fed sheep. ORACC leaves a-gar-x unlemmatized. ORACC corpus searches for 'a-gar3 gu7' and 'kusz udu a-gar3' found no hits (2026-12-14), so the usual spelling may differ.

Month: 'iti diri?' (sign doubtful in the ATF). The Umma calendar's intercalary month is 'diri, Extra' (CDLI wiki ur_iii_calendars); CDLI's date field gives Šulgi.44.13 (intercalated) (Medium).

Year: CDLI wiki year_names_shulgi 44b 'mu si-mu-ru-um{ki} u3 lu-lu-bu-um/bum2{ki} a-ra2 1(u) la2 1-kam-aš ba-hul'. The tablet writes su-mu-ru-um (su for si), omits u3 'and' and -aš; '10 less 1' = 9th time. 45a/45c with 'a-ra2 9-kam' are different. Šulgi 44 ≈ 2049 BC (MC). ORACC leaves Su.mu.ru.um unnormalized; it is a variant spelling of Simurrum [not verified as attested elsewhere].

Seal: Lugal-ukkene, dub#?-[sar?] (restoration CDLI's, marked uncertain), son of [...]. The holder of the seal is the person who issued the sealed receipt.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: number and year checked (Š 44b, variant spellings noted); the skin qualifier given with two readings and no choice; mu ... -še3 idiom explained against ORACC's literal lemma.


## P417436 — RIME 3/1.01.07.037, ex. add1238
- CDLI: https://cdli.earth/artifacts/417436 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/417436)
- One-line description: Lagash II clay cone of Gudea, ruler of Lagaš (RIME 3/1.1.7.37): for Ningirsu he built and restored the E-ninnu, his 'White Anzud' temple.
- Period: Lagash II (ca. 2200-2100 BC)
- Provenience: not listed
- Genre: Official or display
- Museum no.: ROM 967.287.073 (Royal Ontario Museum of Archaeology, Toronto, Ontario, Canada)
- Date (CDLI): Gudea.00.00.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch6/P417436/P417436.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261217)
- **Category: History & Royal Inscriptions**
- **Confidence: High (standard formula; identified via ETCSRI composite Q000908)**

### Plain English
```
This is a clay cone of Gudea, ruler of Lagaš. For Ningirsu, the mighty hero of Enlil, Gudea made what is fitting appear: he built Ningirsu’s E-ninnu, the White Anzud temple, and restored it for him.
```

### Transliteration (CDLI ATF)
```
&P417436 = RIME 3/1.01.07.037, ex. add1459 
#atf: lang sux 
@object cone 
@surface a 
1. {d}nin-gir2-su 
>>Q000908 001 
2. ur-sag kal-ga 
>>Q000908 002 
3. {d}en-lil2-la2-ra 
>>Q000908 003 
4. gu3-de2-a 
>>Q000908 004 
5. ensi2 
>>Q000908 005 
6. lagasz{ki}-ke4 
>>Q000908 006 
7. nig2-du7-e pa mu-na-e3 
>>Q000908 007 
8. e2-ninnu anzu2{muszen}-babbar2-ra-ni 
>>Q000908 008 
9. mu-na-du3 
>>Q000908 009 
10. ki-be2 mu-na-gi4 
>>Q000908 010 
$ blank space
```

### Tentative translation
```
Surface a
1. For Ningirsu,
2. mighty hero
3. of Enlil,
4. Gudea,
5. ruler (ensi2)
6. of Lagaš,
7. made what is fitting (nig2-du7-e) appear (pa ... e3) for him:
8. his E-ninnu, the White Anzud(-bird),
9. he built for him,
10. (and) restored it for him (ki-be2 ... gi4).
(blank space)
```

### Notes / uncertain words
Parallel source: ORACC ETCSRI composite Q000908 'Gudea 037 (RIME 3/1.01.07.037 composite)', fetched 2026-12-14 with curl -k (refs/etcsri_Q000908.html). ETCSRI's English: 'For Ninĝirsu, the powerful warrior of Enlil, Gudea, ruler of Lagaš, brought about perfection: he built and restored his E-ninnu-anzud-babbar.' The tablet's ten lines match the composite lines 1-10 line for line (the ATF links each line, >>Q000908 001-010). Source ranking for royal inscriptions: RIME/ETCSRI first (methodology G); RIME 3/1 itself (Edzard 1997) was not consulted. ETCSL is not relevant (royal inscription, not literary).

Line 7, sign reading: the CDLI ATF has 'nig2-du7-e', the ETCSRI composite 'niŋ2-ul-e'. DU7 and UL are readings of the same sign, so this is a difference of reading, not of text. ePSD2 has niŋdu 'that which is appropriate', written niŋ2-du7 (35 attestations, ED IIIb-OB, including Lagash II). ETCSRI's 'brought about perfection' follows the same idea. 'pa ... e3' = 'to make appear, make resplendent' (literally 'make the branch come out') [conventional; not checked in ePSD2 this session]. My English 'made what is fitting appear for him' is more literal than ETCSRI's (Medium-high for the sense).

Line 8: e2-ninnu anzu2{mušen}-babbar2-ra-ni, 'his E-ninnu, the White Anzud', the name of Ningirsu's temple at Girsu (ETCSRI E-ninnu-anzud-babbar). -ra after babbar2 is taken as the vowel /a/ written with a phonetic complement (babbar-a), and -ni = 'his'; the analysis of -ra is mine [not verified]. The English follows ETCSRI's treatment as one temple name (Medium-high).

Grammar: mu-na- = ventive + 3sg dative 'for him' (grammar.md G2: mu- ventive; the dative -na- refers to Ningirsu). ki-be2 ... gi4 'to restore' (literally 'return to its place') follows ETCSRI's 'restored' (High).

Object and numbering: the ATF says '@object cone'; CDLI's catalogue lists the artifact type as 'tablet' and the designation as 'ex. add1238', while the ATF header says 'ex. add1459'. These CDLI inconsistencies are recorded, not resolved. Provenience is not listed by CDLI; Gudea's cones of this text are generally from Girsu [not verified for this exemplar]. Date: reign of Gudea, Lagash II (CDLI period ca. 2200-2100 BC); no absolute MC date is given here because the Lagash II chronology was not checked against scholarship-review.md [not verified].

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: composite match checked line by line; DU7/UL reading difference explained (same sign); ePSD2 niŋdu cited; CDLI metadata inconsistencies (cone vs tablet; add1238 vs add1459) noted.


## P292473 — BPOA 06, 1270
- CDLI: https://cdli.earth/artifacts/292473 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/292473)
- One-line description: Ur III Umma record of ox-drivers' field work on the Endudu field: an area plowed, two areas harrowed(?) 2–3 times at 4½ iku each, and 25 ox-drivers hoeing at 3 sar each; foreman Išarrum, sealed by the scribe Ukkene; year 'Simanum was destroyed' (Šu-Suen 3).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 00716 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 63.0 x 47.0 x 19.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.03.00.00
- Publications: CBCY 3 p. 040, NBC 00716 (citation); BPOA 6 1270 (primary)
- Images: /workspace/sumerian-tablets/batch7/P292473/P292473.jpg, /workspace/sumerian-tablets/batch7/P292473/P292473_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Labor Records**
- **Confidence: Medium-low**

### Plain English
```
Ox-drivers worked the Endudu field. One area was plowed, two areas were perhaps harrowed two or three times at 4 and a half iku each, and 25 ox-drivers hoed at 3 sar each. The exact field measures are uncertain. The foreman was Išarrum, and the scribe Ukkene sealed the tablet. The year is the one in which Simanum was destroyed, the 3rd year of King Šu-Suen. The seal names Ukkene, scribe, son of Ur-gigir.
```

### Transliteration (CDLI ATF)
```
&P292473 = BPOA 6, 1270 
#atf: lang sux 
@tablet 
@obverse 
1. 2(barig) 2(iku) 1/2(iku) GAN2 tug2-gurx(|SZE.KIN|) 
2. 1/2(iku) 1(disz) sar GAN2 gesz a-ra2 3(disz) 4(iku) 1/2(iku) GAN2-ta 
3. 2(barig) 1(iku) 1/2(iku) GAN2 gesz a-ra2 2(disz) 4(iku) 1/2(iku) GAN2-ta 
4. 2(u) 5(disz) gurusz sza3-gu4 al 3(disz) sar-ta 
5. a-sza3-ge kin ak 
@reverse 
1. a-sza3 en-du8-du 
2. ugula i-szar-ru-um 
3. kiszib3 ukken-ne2 
4. mu si-ma-num2{ki} ba-hul 
@seal 1 
1. ukken-ne2 
2. dub-sar 
3. dumu ur-{gesz}gigir
```

### Tentative translation
```
Obv. 1. 2 eše(?) 2½ iku of field: plowing (tug2-sagax);
2. ½ iku 1 sar of field, (worked with) the implement(?) 3 times (ĝeš a-ra2 3), at 4½ iku of field each;
3. 2 eše(?) 1½ iku of field, (worked with) the implement(?) 2 times, at 4½ iku of field each;
4. 25 workers (who are) ox-drivers, hoeing (al) at 3 sar each:
5. work done on the field.
Rev. 1. Field: Endudu.
2. Foreman: Išarrum.
3. Sealed document of Ukkene.
4. Year: "Simanum was destroyed" (= Šu-Suen 3).
Seal: Ukkene, scribe, son of Ur-gigir.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P292473, fetched 2026-12-14 with curl -k; refs/oracc_P292473.html). ORACC transliterates the numbers the same way as CDLI. The edition (BPOA 6, 1270) was not consulted. Metrological system: Ur III area (metrology.md): 100 sar = 1 iku, 6 iku = 1 eše3, 18 iku = 1 bur3.

Numbers, place value: '2(barig)' in lines 1 and 3 is a capacity-unit label inside an area statement. Both CDLI and ORACC print it this way. I take it as the area unit eše3 (6 iku), which is written with a similar sign (Medium-low) [not verified]. On that reading, line 1 = 14½ iku ≈ 5.2 ha, line 3 = 13½ iku ≈ 4.9 ha, and line 2 = 51 sar (≈ 0.18 ha). Modern values are a reader's aid only. If '2(barig)' means something else, the areas in lines 1 and 3 change. I did not try to resolve this from the photo.

Glosses: tug2-sagax(ŠE.KIN) = tugsaga 'a plow' (ePSD2, 491 attestations, refs/epsd2_tugsaga.html). The entry tugsaga ak 'to plow (with a tugsaga-plow)' supports 'plowing' here (High for the word). 'ĝeš a-ra2 N': ORACC lemmatizes ĝeš 'tree' + ara 'times (with numbers)'. Literally the phrase is 'wood, N times', so a wooden implement passed over the field N times. An ORACC Ur III corpus search for 'a ur3-ra' (refs/s_aur3ra.html) found the fuller phrase 'N GAN2 geš-ur3-ra a-ra2 1(diš)' (Banca d'Italia 2/2, 38 o 5), 'field harrowed (ĝeš ur3) 1 time'. So 'ĝeš a-ra2 N' is probably a short form of 'harrowed N times' (Medium) [the short-form equation is my inference]. 'GAN2-ta' after 4½ iku is a rate, 'at 4½ iku each'; the unit it applies to (per team, per day) is not stated. ša3-gu4 = šagud 'ox driver'; al = 'hoe' (ORACC). The '3 sar-ta' hoeing rate lies inside the 2-10 sar per worker-day range given in metrology.md (labour rates, P130844). 'a-sza3-ge kin ak' = 'work done on the field' (formulae.md, Ur III Umma field work, P106691).

Arithmetic: line 4 most likely means 25 worker-days at 3 sar each = 75 sar hoed. The tablet gives no total, and no area for the hoeing. For line 2, ½ iku 1 sar × 3 passes = 153 sar of passes; at 4½ iku (450 sar) per unit that is 0.34 of a unit. These are figures, not a claim about how the scribe calculated.

Rev. 1: ORACC lemmatizes en-du8-du as a personal name. 'a-sza3 PN' is usually a field named after a person, so I give 'Field: Endudu' without deciding whether it was a field name or a field-holder (Medium). Išarrum is an Akkadian name (ORACC Išarum).

Year: 'mu si-ma-num2{ki} ba-hul' is a short form of Šu-Suen 3b, 'Šu-Suen, the king of Ur, destroyed Simanum' (CDLI wiki year_names_shu-suen; the full form has mu-hul). 4a adds mu us2-sa. CDLI's date field (Šū-Suen.03) agrees. ŠS 3 ≈ 2033 BC (MC; Šu-Suen 2035-2027).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: metrological system named; the '2(barig)' area anomaly flagged rather than corrected; ePSD2 tugsaga cited; 'harrowing' for ĝeš a-ra2 supported by one ORACC parallel (ĝeš-ur3-ra a-ra2), marked as inference; year checked on the CDLI wiki (ŠS 3b short form) with MC date.


## P407152 — HSS 68, 254
- CDLI: https://cdli.earth/artifacts/407152 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/407152)
- One-line description: Ur III Puzriš-Dagan (Drehem) account of livestock: 1,214 cattle, sheep and goats in all, most spent for the bala, with 11 fattened sheep for preserved and dried meat and 10 lambs for gugutum, then broken down by the number of bala days served by the šabra administrators of Enki, Nanna, Ningal, An and others; the date is lost.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: SM 1911.10.117 (Harvard Museum of the Ancient Near East, Harvard University, Cambridge, Massachusetts, USA)
- Dimensions: 129.0 x 84.0 x 21.0 mm (H x W x T)
- Date (CDLI): --.--.--.--
- Publications: HSS 68 254 (primary)
- Images: /workspace/sumerian-tablets/batch7/P407152/P407152.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Accounts & Inventories**
- **Confidence: Medium**

### Plain English
```
This is a livestock account of 1,214 cattle, sheep, and goats in all. Most were spent for the bala. Eleven fattened sheep went for preserved and dried meat, and 10 lambs for gugutum. The rest is divided by how many bala days the administrators of Enki, Nanna, Ningal, An, and others served. Several numbers and names are broken, the later columns are largely lost, and the date is gone.
```

### Transliteration (CDLI ATF)
```
&P407152 = HSS 68, 254 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. [n] gu4 niga 
2. [n] ab2 mu 2(asz) niga 
3. [n] 8(disz) gu4 
4. 4(disz) ab2 mu 2(asz) 
5. 1(disz) dusu2 munus mu 2(asz) 
6. 5(gesz2) 7(disz) udu niga 
7. 4(gesz2) 4(u) 4(disz) udu 
8. 3(gesz2) 5(u) 1(disz) sila4 
9. 2(u) 5(disz) u8 
10. 8(disz) kir11 
11. 2(u) 6(disz) ud5 masz2 nu-a 
12. 1(u) 3(disz) ud5 
13. 1(u) {munus}asz2-gar3 
14. 3(gesz2) 2(u) 6(disz) masz2 
15. bala-a zi-ga 
16. 1(u) 1(disz) udu niga 
17. mu mu-du-lum u3 uzu had2-sze3 
18. 1(u) sila4 
19. gu-gu-tum-sze3 
$ blank space 
20. szunigin 5(u) gu4 niga 
21. szunigin 3(u) 2(disz) gu4 
22. szunigin 1(disz) dusu2 
23. szunigin 5(gesz2) 1(u) 8(disz) udu niga 
24. szunigin 9(gesz2) 1(u) 8(disz) udu 
@column 2 
1. szunigin 4(gesz2) 1(u) 5(disz) masz2 
$ blank space 
2. 2(gesz'u) 1(u) 4(disz) 
$ blank space 
3. sza3-bi-ta 
4. 3(disz) gu4 niga 
5. 2(disz) gu4 
6. 3(disz) ab2 mu 2(asz) 
7. 4(u) 3(disz) udu niga 
8. 3(u) 4(disz) udu 
9. 3(u) 7(disz) sila4 
10. 3(disz) kir11 
11. 4(disz) {munus}asz2-gar3 
12. 2(u) la2 1(disz) masz2 
13. bala u4 4(disz) szabra {d}en-ki gu4 udu-bi ki in-ni-ta 
14. 2(u) 5(disz) gu4 niga 
15. 3(disz) ab2 mu 2(asz) niga 
16. 1(u) 7(disz) gu4 
17. 1(disz) dusu2 munus mu 2(asz) 
18. 2(gesz2) 5(u) la2 1(disz) udu niga 
19. 2(gesz2) 6(disz) udu 
20. 2(gesz2) 3(u) 7(disz) sila4 
21. 1(u) 5(disz) u8 
22. 1(u) 6(disz) ud5 masz2 nu-a 
23. [...] masz2 
@column 3 
1. bala u4 1(u) 6(disz) szabra {d}nanna 
2. 5(disz) gu4 niga 
3. 1(disz) ab2 mu 2(asz) niga 
4. 3(disz) gu4 
5. 3(u) 2(disz) udu niga 
6. 4(u) 4(disz) udu 
7. 1(u) 8(disz) sila4 
8. 5(disz) u8 
9. 6(disz) ud5 
10. 1(u) 1(disz) masz2 
11. bala u4 3(disz) szabra {d}nin-gal 
12. 4(disz) gu4 niga 
13. 1(disz) ab2 mu 2(asz) niga 
14. 2(disz) gu4 
15. 2(u) 7(disz) udu niga 
16. 3(u) 3(disz) udu 
17. 1(u) 8(disz) sila4 
18. 5(disz) u8 
19. 3(disz) ud5 masz2 nu-a 
20. 1(u) 1(disz) masz2 
21. bala u4 2(disz) 1/2(disz) szabra an-na 
22. 4(disz) gu4 niga 
23. 1(disz) ab2 mu 2(asz) niga 
24. 2(disz) gu4 
25. 2(u) 7(disz) udu niga 
26. 3(u) 2 udu 
27. 5(disz) sila4 
28. 3(disz) [n] kir11 
@reverse 
@column 1 
1. 3(disz) ud5 masz2 nu-a 
2. [...] ud5 
3. [...] masz2 
4. [bala u4 x] szabra 
$ (several lines lost) 
5. [...] masz2 
6. [bala u4 x] szabra {d}en-ki 
$ blank space 
@column 2 
$ broken 
@column 3 
$ beginning broken 
1'. u4 [...] 
2'. iti [...] 
3'. mu [...]
```

### Tentative translation
```
Obv. col. i
1. [n] grain-fed oxen,
2. [n] grain-fed 2-year-old cows,
3. [2]8 oxen (restored from the total in i 21),
4. 4 2-year-old cows,
5. 1 female equid (dusu2), 2 years old,
6. 307 grain-fed sheep,
7. 284 sheep,
8. 231 lambs,
9. 25 ewes,
10. 8 female lambs (kir11),
11. 26 she-goats not (yet) mated(?) (ud5 maš2 nu-a),
12. 13 she-goats,
13. 10 female kids,
14. 206 billy goats:
15. spent for the bala.
16. 11 grain-fed sheep
17. for preserved meat (mudulum) and dried meat;
18. 10 lambs
19. for gugutum.
20. Total: 50 grain-fed oxen;
21. total: 32 oxen;
22. total: 1 equid;
23. total: 318 grain-fed sheep;
24. total: 558 sheep;
col. ii
1. total: 255 goats;
2. (grand total) 1,214.
3. Out of this:
4. 3 grain-fed oxen, 5. 2 oxen, 6. 3 2-year-old cows,
7. 43 grain-fed sheep, 8. 34 sheep, 9. 37 lambs, 10. 3 female lambs,
11. 4 female kids, 12. 19 billy goats:
13. bala of 4 days of the šabra of Enki; its cattle and sheep from Inni(?) (ki in-ni-ta).
14. 25 grain-fed oxen, 15. 3 grain-fed 2-year-old cows, 16. 17 oxen,
17. 1 female equid, 2 years old,
18. 169 grain-fed sheep, 19. 126 sheep, 20. 157 lambs, 21. 15 ewes,
22. 16 she-goats not mated(?), 23. [...] billy goats:
col. iii
1. bala of 16 days of the šabra of Nanna.
2. 5 grain-fed oxen, 3. 1 grain-fed 2-year-old cow, 4. 3 oxen,
5. 32 grain-fed sheep, 6. 44 sheep, 7. 18 lambs, 8. 5 ewes, 9. 6 she-goats,
10. 11 billy goats:
11. bala of 3 days of the šabra of Ningal.
12. 4 grain-fed oxen, 13. 1 grain-fed 2-year-old cow, 14. 2 oxen,
15. 27 grain-fed sheep, 16. 33 sheep, 17. 18 lambs, 18. 5 ewes,
19. 3 she-goats not mated(?), 20. 11 billy goats:
21. bala of 2½ days of the šabra of An.
22. 4 grain-fed oxen, 23. 1 grain-fed 2-year-old cow, 24. 2 oxen,
25. 27 grain-fed sheep, 26. 32 sheep, 27. 5 lambs, 28. 3 [+n?] female lambs,
Rev. col. i
1. 3 she-goats not mated(?), 2. [...] she-goats, 3. [...] billy goats:
4. [bala of x days of the] šabra [of DN].
(several lines lost)
5. [...] billy goats:
6. [bala of x days of the] šabra of Enki.
Rev. col. ii: broken.
Rev. col. iii: 1'. Day [...], 2'. month [...], 3'. year [...].
```

### Notes / uncertain words
Parallel source: none found online. The tablet has no ORACC Ur III page (the fetch returned an empty page, refs/oracc_P407152.html). Glosses therefore come from ePSD2 and from the ORACC lemmatizations of the other Drehem tablets in this batch, and the edition (HSS 68, 254) was not consulted. CDLI's genre comment is 'SM catalogue: account of animals'. Large tablet (129 × 84 mm), three columns per side.

Arithmetic (all checked, High). Grain-fed sheep: 307 + 11 = 318 ✓ (ii 23 total). Sheep: 284 + 231 lambs + 25 ewes + 8 female lambs + 10 lambs (for gugutum) = 558 ✓, so lambs, ewes and kir11 are counted as 'sheep'. Goats: 26 + 13 + 10 + 206 = 255 ✓. Grand total: 50 + 32 + 1 + 318 + 558 + 255 = 1,214 ✓ = 2(gesz'u) 1(u) 4(disz) (2 × 600 + 14; place value checked). The oxen total of 32 = [x]8 + 4, so i 3 must be 28; the restoration is mine. The 50 grain-fed oxen include the grain-fed cows of i 2. Partial check of the breakdown: the grain-fed sheep in the surviving sections add up to 43 + 169 + 32 + 27 + 27 = 298 of 318, which leaves 20 for the lost sections (fewer if the 11 for preserved meat are outside the breakdown). Bala days in the surviving sections: 4 + 16 + 3 + 2½ + ... No contradiction found.

Glosses: dusu2 = dusu 'equid' (ePSD2, 1,037 attestations); 'female equid' follows munus. munus aš2-gar3 = ašgar 'female kid' (ePSD2). mu-du-lum = mudulum 'preserved meat' (ePSD2). uzu had2 'dried meat': uzu 'meat' + had2, taken as had 'dry' (ePSD2 lists ah/had 'dried'; the reading of had2 here is mine) (Medium). gu-gu-tum = gugutum 'a plant; a designation of sheep' (ePSD2), so 'lambs for gugutum' is left untranslated (Low for the purpose). kir11 'female lamb', ud5 'she-goat', u8 'ewe', ab2 'cow', and mu 2(asz) 'two years (old)' are conventional glosses [not checked in ePSD2 this session]. ud5 maš2 nu-a, literally 'she-goat (that the) billy goat has not lain with(?)', is my own reading of a stock phrase; I take it as 'not yet mated' (Low) [not verified]. bala here is the rotating provincial/institutional obligation (formulae.md: 'bala PN ensi2 GN'). Here, though, the bala is credited to the šabra administrators of temple households (of Enki, Nanna, Ningal, An), counted in days. Who these šabra were and which city they served (Ur? Nippur?) is not stated [not verified]. ii 13 'gu4 udu-bi ki in-ni-ta' could mean 'its cattle and sheep (came) from Inni', with Inni a personal name, or contain an unrecognized word (Low).

Rev. iii 26 has '3(u) 2 udu' without the sign label (CDLI ATF verbatim). iii 28 '3(disz) [n] kir11' is unclear: the ATF puts a gap between the number and the noun.

Date: lost (rev. iii 1'-3'). The CDLI date field is empty. Month numbering therefore cannot be checked.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: all totals checked in native counts (grand total 1,214 ✓); restoration [2]8 derived from the total and marked as mine; 2(gesz'u) place value checked; no ORACC edition, so glosses taken from ePSD2 with the rest marked conventional/not verified; date lost.


## P209799 — Ontario 2, 407
- CDLI: https://cdli.earth/artifacts/209799 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/209799)
- One-line description: Ur III Umma receipt for leather goods: 10 pairs of sandals and 10 leather waterskins received for the royal scribes of the field survey, via Lu-Nanna, from Akalla (of?) the lady; sealed by the scribe Lu-kalla; year 'Amar-Suen destroyed Urbilum' (Amar-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: ROM 910x209.281 (Royal Ontario Museum of Archaeology, Toronto, Ontario, Canada)
- Date (CDLI): Amar-Suen.02.00.00
- Publications: Ontario 2 407 (primary)
- Images: /workspace/sumerian-tablets/batch7/P209799/P209799.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
For the royal scribes of the field survey, 10 pairs of sandals, three of them broken as to type and seven perhaps with wood, and 10 leather waterskins were received via Lu-Nanna, son of Inim-Šara, from Akalla of the lady, that last link uncertain. The scribe Lu-kalla sealed the tablet. The year is the one in which King Amar-Suen destroyed Urbilum, his 2nd year. The seal names Lu-kalla, scribe, son of Ur-e'e, an official.
```

### Transliteration (CDLI ATF)
```
&P209799 = Ontario 2, 407 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) {kusz}e-sir2 [...] e2-ba-an 
2. 7(disz) {kusz}e-sir2 gesz e2-ba-an 
3. 1(u) {kusz}ummu3 
4. dub-sar lugal a-sza3 gid2-da-a 
@reverse 
1. szu ba-ab-ti 
2. giri3 lu2-{d}nanna 
3. dumu inim-{d}szara2-ka 
4. ki a-kal-la nin 
5. kiszib3 lu2-kal-la 
6. mu {d}amar-{d}suen lugal-e ur-bi2-lum{ki} mu-hul 
@seal 1
1. lu2-kal-la
2. dub-sar
3. dumu ur-e11-e szusz3
```

### Tentative translation
```
Obv. 1. 3 [...] pairs of (leather) sandals,
2. 7 pairs of sandals (with?) wood (ĝeš),
3. 10 leather waterskins:
4. (for) the royal scribes of the field survey (a-ša3 gid2-da-a),
Rev. 1. were received
2. via Lu-Nanna,
3. son of Inim-Šara,
4. from Akalla (of?) the lady (nin).
5. Sealed document of Lu-kalla.
6. Year: "Amar-Suen, the king, destroyed Urbilum" (= Amar-Suen 2).
Seal: Lu-kalla, scribe, son of Ur-e'e, the kuš7 (official).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P209799, fetched 2026-12-14 with curl -k; refs/oracc_P209799.html). The edition (Ontario 2, 407) was not consulted. Counted objects only, so no metrological system is involved.

Glosses (ePSD2): {kuš}e-sir2 = esir 'sandal(s), shoe(s)'; e2-ba-an = eban 'pair' (789 attestations); {kuš}ummu3 = ummud 'waterskin' (266 attestations). Line 1 has a gap between e-sir2 and e2-ba-an (probably a qualifier, cf. ĝeš in line 2). In line 2, ORACC lemmatizes ĝeš as 'tree'. '(with?) wood' could mean wooden soles or wooden sandals; that is my guess (Low) [not verified]. '3 ... pairs' and '7 pairs' make 10 pairs of sandals, matching the 10 waterskins. Sandals and waterskins are plausible kit for men walking fields, but that is an inference.

Line 4: dub-sar lugal a-ša3 gid2-da-a, literally 'royal scribes of the field that was measured/stretched'. ORACC: gid 'to be long', in the non-finite form gid2-da + genitive -a. a-ša3 gid2 is generally understood as 'to survey a field' [conventional; not checked this session]. I translate 'royal scribes of the field survey' (Medium). The line has no case marker, so '(for)' is my addition.

Rev. 1: šu ba-ab-ti (with -b-, a variant of šu ba-ti 'received'; formulae.md). The receiver is not named. Rev. 2-3: giri3 PN 'via PN' (formulae.md). inim-{d}šara2-ka = Inim-Šara + genitive -ak + locative -a (ORACC: Inimšara,ak.a). Rev. 4: ki a-kal-la nin. ORACC reads the name as a-kal-la but normalizes it as 'Ayakala' and glosses nin as 'lady'. Whether nin is a title ('the lady', i.e. the queen or the governor's wife?), part of the name, or a genitive '(servant) of the lady' is unclear (Low) [not verified].

Seal: šuš3 (CDLI) = kuš7 in ORACC, glossed 'a high official'. 'Equerry/groom' is a common rendering of kuš7 [not verified]. Following ORACC, I give 'kuš7 (official)'.

Year: Amar-Suen 2a, 'Amar-Suen, the king, destroyed Urbilum' (CDLI wiki amar-suen_year-names), written in full (High). 3a adds mu us2-sa. CDLI's date field (Amar-Suen.02) agrees. AS 2 ≈ 2043 BC (MC; Amar-Suen 2044-2036).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: ePSD2 glosses cited; pair count checked (3 + 7 = 10); ORACC's 'Ayakala' normalization noted but the ATF spelling kept; nin and ĝeš uncertainties flagged; year matched to the wiki (AS 2a) with MC date.


## P145872 — JCS 52, 049 78
- CDLI: https://cdli.earth/artifacts/145872 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/145872)
- One-line description: Ur III Umma record of female labour: 55, 75 and 4[x] woman-days 'standing at the water' (irrigation duty?) on the New field, the Udu-Ninarali field and one other; sealed by Nabasa, son of Hesa; year 'the boat of Enki was caulked' (Šu-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: ASM 12108 (Arizona State Museum, Tucson, Arizona, USA)
- Date (CDLI): Šū-Suen.02.--.00
- Publications: JCS 52 (pp. 1-53) 049 78 (primary)
- Images: /workspace/sumerian-tablets/batch7/P145872/P145872.jpg, /workspace/sumerian-tablets/batch7/P145872/P145872_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Labor Records**
- **Confidence: Medium**

### Plain English
```
Women stood at the water, perhaps on irrigation duty: 55 woman-days on the New field, 75 on the Udu-Ninarali field, and a broken number, 40 or more, on another place whose lines are broken. The tablet was sealed by Nabasa, son of Hesa, perhaps purification priest of Šara. The year is the one in which the boat of Enki was caulked, the 2nd or possibly the 3rd year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P145872 = JCS 52, 049 78 
#atf: lang sux 
@tablet 
@obverse 
1. 5(u) 5(disz) geme2 u4 1(disz)-sze3 
2. a-da gub-ba a-sza3 gibil 
3. 1(gesz2) 1(u) 5(disz) geme2 u4 1(disz)-sze3 
4. a-da gub-ba a-sza3 [u2]-du-{d}nin-a-ra-li 
@reverse 
1. 4(u) [n geme2 u4] 1(disz)-sze3 
2. [...] 
$ seal impression 
3. [...]-x 
4. [...]-nun 
5. [...]-gibil 
6. [...]-ta# 
7. [... na]-ba-sa6 
8. mu ma2 {d}en-ki ba-ab-du8 
@seal 1 
1. na-ba-[sa6] 
2. dumu he2-sa6 
3. [iszib {d}szara2]
```

### Tentative translation
```
Obv. 1. 55 female workers for 1 day (each),
2. standing at the water (a-da gub-ba), (at) the New field;
3. 75 female workers for 1 day,
4. standing at the water, (at) the field [U]du-Ninarali;
Rev. 1. 4[x female workers for] 1 day,
2. [...]
(seal impression)
3. [...] ...
4. [...]-nun
5. [...]-gibil
6. [...]-ta
7. [... Na]basa.
8. Year: "the boat of Enki was caulked" (= Šu-Suen 2, or 3; see note).
Seal: Nabasa, son of Hesa, [purification priest (išib) of Šara].
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P145872, fetched 2026-12-14 with curl -k; refs/oracc_P145872.html). The edition (JCS 52, 049 no. 78) was not consulted.

Numbers, place value: obv. 3 1(gesz2) 1(u) 5(disz) = 60 + 10 + 5 = 75 (High). Rev. 1 4(u) [n] = 40 + n. Known total: 55 + 75 + 40 = 170 + n woman-days. No total survives.

'geme2 u4 1(disz)-sze3' = 'female workers for 1 day', i.e. woman-days (ORACC: geme 'female worker', ud 'day'). 'a-da gub-ba': ORACC analyses it as a 'water' + comitative -da + gub 'to stand' (non-finite -a), 'standing with/at the water'. The phrase is a stock formula: an ORACC Ur III corpus search for 'a-da gub-ba' gives 468 hits, 457 of them from Umma, several followed by a field name as here (e.g. KM 89073 'a-da gub-ba a-ša3 iri-ul'; refs/s_adagubba.html). That it means watching or regulating irrigation water on the fields is my interpretation (Medium) [not verified]. a-ša3 gibil = 'the New field' (gibil 'new', ORACC). u2-du-{d}nin-a-ra-li is lemmatized as a field name (WN) by ORACC. The first sign is restored ([u2]) in CDLI.

Rev. 3-7 are written after the '$ seal impression' remark, which probably means that text and seal overlap. Line 7 '[... na]-ba-sa6' is probably 'kišib Nabasa' 'sealed document of Nabasa', as on other Umma receipts [restoration not verified]. The seal's third line, '[išib {d}šara2]', is CDLI's restoration; išib = 'purification priest, exorcist' (ORACC).

Year: 'mu ma2 {d}en-ki ba-ab-du8'. year-names.md (from the batch 4 review): conventionally Šu-Suen 2 (short form of 2b). The passive ba-ab-du8 is, however, the wording of 3a ('mu us2-sa ma2 dara3-abzu {d}en-ki ba-ab-du8 ba-dim2'), so a dropped us2-sa (= ŠS 3) cannot be excluded. CDLI date field: Šū-Suen.02. **Scholarly disagreement (short year form):** conventional ŠS 2 against a possible ŠS 3 (scholarship-review.md disagreement 11). Our choice: ŠS 2 ≈ 2034 BC (MC), with the alternative noted.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: sexagesimal place value checked (75); a-da gub-ba checked as a formula in the ORACC corpus, with its meaning marked as interpretation; restorations attributed to CDLI; short year form flagged with the ŠS 2/3 alternative.


## P123423 — OIP 115, 008
- CDLI: https://cdli.earth/artifacts/123423 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/123423)
- One-line description: Ur III Puzriš-Dagan (Drehem) transfer of [x] male horses, 'their noses cut(?) in two places', a royal delivery from Naram-ili taken in charge by Ea-ili; month Maš-da-gu (Drehem month 1), year 'Kimaš and Hurti were destroyed' (Šulgi 46).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: OIM A04198 (Institute for the Study of Ancient Cultures West Asia & North Africa Museum, Chicago, Illinois, USA)
- Dimensions: 38.0 x 33.0 x 16.0 mm (H x W x T)
- Date (CDLI): Šulgi.46.01.00
- Publications: OIP 115 008 (primary)
- Images: /workspace/sumerian-tablets/batch7/P123423/P123423.jpg, /workspace/sumerian-tablets/batch7/P123423/P123423_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
A broken number of male horses, their noses perhaps cut in two places, were a royal delivery from Naram-ili, and Ea-ili took them in charge. The month is Maš-da-gu, the gazelle feast, the first month at Drehem. The year is the one in which Kimaš and Hurti were destroyed, the 46th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P123423 = OIP 115, 008 
#atf: lang sux 
@tablet 
@obverse 
1. [x ansze] si2-si2-nita2 [ka]-bi ki 2(disz)-am3 i3-zi 
2. mu-kux(DU) lugal 
3. ki na-ra-am-i3-li2 
4. e2-a-i3-li2 
5. i3-dab5 
@reverse 
1. iti masz-da3-[gu7] 
2. mu ki-masz{ki} [u3] hu-ur5-ti{ki} ba-hul 
$ blank space
```

### Tentative translation
```
Obv. 1. [x] male horses ([anše]si2-si2 nita2), their noses(?) cut(?) in 2 places (kiri3-bi ki 2(diš)-am3 i3-zi),
2. delivery (for) the king,
3. from Naram-ili
4. Ea-ili
5. took in charge.
Rev. 1. Month: Maš-da-gu ('Gazelle feast'; Drehem month 1),
2. Year: "Kimaš [and] Hurti were destroyed" (= Šulgi 46).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P123423, fetched 2026-12-14 with curl -k; refs/oracc_P123423.html). The edition (OIP 115, 008) was not consulted. Counted animals only.

Line 1: {anše}si2-si2 = sisi 'horse' (ORACC; nita2 'male'). The number is lost, and the photo and line art were not collated to recover it. CDLI reads '[ka]-bi'. ORACC reads the same sign as kiri3 'nose' (KA is multivalent; sign-readings.md). ORACC gives zi as 'to cut, remove', with the finite prefix i3-. So, literally, 'their nose(s)/nostril(s): at 2 places it was cut'. This may describe marking or nose-piercing for a lead-rope or ring, but that is my guess (Low) [not verified]. An ORACC corpus search for 'i3-zi si2-si2' finds only this tablet (refs/s_sisi_izi.html), so there is no parallel. -am3 is the copula: 'it is (at) 2 places'.

'mu-kux(DU) lugal' = 'delivery (for) the king' (formulae.md; ORACC mu.DU 'delivery'). 'ki PN-ta ... PN i3-dab5' (here without -ta) = 'from PN ... PN took in charge' (formulae.md, Drehem). Naram-ili and Ea-ili are Akkadian names (ORACC Naramili, Eaʾili).

Month: maš-da3-gu7 = Drehem month 1 before the Šu-Suen 3 reform (year-names.md, calendars; CDLI date field '.01' agrees). Year: 'mu ki-masz{ki} [u3] hu-ur5-ti{ki} ba-hul', a short form of Šulgi 46b ('Šulgi ... destroyed Kimaš, Hurti and their territories in a single day'; CDLI wiki year_names_shulgi). 48b adds Harši ('ha-ar-ši ki-maš hu-ur5-ti ... ba-hul'). Without Harši, Š 46 is the reading (Medium-high; u3 is restored). CDLI date field: Šulgi.46.01. Š 46 ≈ 2047 BC (MC; Šulgi 2092-2045).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: KA read as kiri3 with ORACC (multivalent sign, noted); the unique nose phrase marked Low with a corpus search showing no parallel; Drehem month numbered pre-reform; year compared with Š 46b and 48b, MC date given.


## P461504 — Fs Milano 402-403
- CDLI: https://cdli.earth/artifacts/461504 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/461504)
- One-line description: Ur III Puzriš-Dagan (Drehem) record of animal deliveries (mu-DU) from seven people (6 oxen, 49 sheep, 7 goats), connected with a lustration (a-tu5-a) involving Ninmu(?), taken in charge by Šukubum; month Ezem-mah (Drehem month 9), year 'the governor of Anšan married the king's daughter' (Šulgi 30).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: DIA 19.024.11 (Detroit Institute of Arts, Detroit, Michigan, USA)
- Date (CDLI): Šulgi.30.09.00
- Publications: Fs Milano 402-403 (primary)
- Images: /workspace/sumerian-tablets/batch7/P461504/P461504.jpg, /workspace/sumerian-tablets/batch7/P461504/P461504_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Seven people delivered animals, 6 oxen, 49 sheep, and 7 goats, at a lustration that perhaps involved Ninmu and water of a roof, that phrase uncertain. Šukubum took them in charge. The month is Ezem-mah, the ninth month at Drehem. The year is the one in which the governor of Anšan married the king’s daughter, the 30th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P461504 = DIA 19.024.11 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) gu4 niga 5(disz) udu gu4-e-us2#-<sa> 
2. 4(disz) udu u2 1(disz) masz2 
3. nin-kal-la 
4. 1(disz) gu4 u2 4(disz) udu u2 1(disz) masz2 
5. SI-A-tum 
6. 1(disz) gu4 u2 2(disz) udu niga us2 
7. 2(disz) udu u2 1(disz) masz2 
8. me-e2-a 
9. 1(disz) gu4 u2 2(disz) udu niga us2 
10. 2(disz) udu u2 1(disz) masz2 
11. e2-a-ni-sza 
12. 1(disz) gu4 u2 1(u) la2 1(disz@t) udu 1(disz) masz2 
13. hal-hal-la 
@reverse 
1. 1(disz) gu4 u2 1(u) la2 1(disz@t) udu u2 
2. 1(disz) masz2 
3. te-s,i-in-ma-ma 
4. 1(u) udu u2 1(disz) masz2 
5. zu2?-ga-a szabra 
6. te-s,i-in-ma-ma 
$ blank space 
7. mu-kux(DU) 
8. u4 nin-mu a ur3?-ra# in a-tu5-a 
9. szu-ku8-bu-um i3-dab5 
10. iti ezem-mah 
11. mu dumu-munus lugal ensi2 an-sza-an-na{ki}-ke4 ba-an-tuku
```

### Tentative translation
```
Obv. 1. 1 grain-fed ox, 5 sheep of the 'following the oxen' grade (gu4-e-us2-<sa>),
2. 4 grass-fed sheep, 1 billy goat:
3. Ninkalla.
4. 1 grass-fed ox, 4 grass-fed sheep, 1 billy goat:
5. SI-A-tum.
6. 1 grass-fed ox, 2 grain-fed sheep of second(?) quality (niga us2),
7. 2 grass-fed sheep, 1 billy goat:
8. ME-ea (Šimat-Ea?).
9. 1 grass-fed ox, 2 grain-fed sheep of second(?) quality,
10. 2 grass-fed sheep, 1 billy goat:
11. Ea-niša.
12. 1 grass-fed ox, 9 sheep (10 less 1), 1 billy goat:
13. Halhala.
Rev. 1. 1 grass-fed ox, 9 grass-fed sheep (10 less 1),
2. 1 billy goat:
3. Teṣin-mama.
4. 10 grass-fed sheep, 1 billy goat:
5. Zuga(?), the šabra (administrator)
6. of Teṣin-mama.
7. Delivery,
8. when Ninmu(?) ... the water of(?) the roof(?) ... the lustration (u4 nin-mu a ur3?-ra in a-tu5-a).
9. Šukubum took in charge.
10. Month: Ezem-mah (Drehem month 9).
11. Year: "the governor of Anšan took the king's daughter in marriage" (= Šulgi 30).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P461504, fetched 2026-12-14 with curl -k; refs/oracc_P461504.html), under the ORACC designation DIA 19.024.11. CDLI lists it as Fs Milano 402-403. Neither edition was consulted.

Counts (my addition; no total on the tablet): oxen: obv. 1 (1 grain-fed) plus obv. 4, 6, 9, 12 and rev. 1 (1 grass-fed each) = 6 oxen. Sheep: 5 + 4 + 4 + 2 + 2 + 2 + 2 + 9 + 9 + 10 = 49. Billy goats: 7, one per delivery. '1(u) la2 1(disz@t)' = 10 less 1 = 9 (place value checked; la2 = lal 'less', ORACC).

Glosses: gu4-e-us2-sa = gudeʾusa, 'a qualification of sheep, lowest quality of grain-fed sheep' (lexicon.md, ORACC; the tablet omits -sa, restored by CDLI as <sa>). ORACC's gloss for gudeʾusa on this tablet is 'drover, ox-driver', which here would make obv. 1 '5 sheep (of the) drover'. I follow lexicon.md (sheep grade) because the phrase stands after 'udu'. **Scholarly disagreement:** ORACC lemma on this tablet ('drover') against lexicon.md (sheep grade); our choice: sheep grade. 'niga us2' = 'grain-fed, of lesser quality' (ORACC us 'to be of lesser quality'); I give 'second(?) quality' (Medium). u2 'grass' = grass-fed (ORACC).

Names: SI-A-tum is left in sign names (ORACC SI.A.tum). ME-e2-a is normalized by ORACC as Šimat-Ea [not verified]. zu2?-ga-a is doubtful in CDLI.

Rev. 8: CDLI 'u4 nin-mu a ur3?-ra in a-tu5-a'. ORACC lemmatizes Nin-mu (PN), a 'water', ur3 'roof' + genitive, in (compound-verb element) and a-tu5-a = atua 'lustration rite' (ePSD2 also lists a-tu5 'to bathe'). An ORACC corpus search for 'in-a-tu5-a' finds only this line (refs/s_inatua.html). One possible reading is a verb 'in-a-tu5-a', '(when) she/he was bathed / performed the bathing', rather than ORACC's noun. The sense of 'a ur3-ra' ('water of the roof'?) is unclear, and ur3 is doubtful in CDLI. Who Ninmu was (a royal woman?) is not established [not verified]. I give only a skeleton translation (Low).

Month: ezem-mah = Drehem month 9 before Šu-Suen 3 (year-names.md, calendars). CDLI date field Šulgi.30.09 agrees. Year: Šulgi 30a 'mu dumu-munus lugal ensi2 an-ša-an{ki}-ke4 ba-an-tuku', 'the governor of Anšan took the king's daughter in marriage' (CDLI wiki year_names_shulgi), written in full (High). 31a adds mu us2-sa. Š 30 ≈ 2063 BC (MC).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: animals counted per line (6 oxen, 49 sheep, 7 goats); 10-less-1 place value checked; ORACC's 'drover' for gu4-e-us2-sa rejected in favour of lexicon.md, recorded as a disagreement; rev. 8 marked Low after a corpus search showing no parallel; month and year checked (Š 30a), MC date given.


## P117153 — MVN 13, 381
- CDLI: https://cdli.earth/artifacts/117153 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/117153)
- One-line description: Ur III Girsu account of beer and bread for one day: fine and ordinary beer for Nanše (or for a person Nanšekam), consumed in the palace; beer and bread for the men of Ligri and for the cupbearers; day 26 of month Munu-gu (Girsu month 5), year 'the boat Ibex' (Šu-Suen 2 or 3).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: FLP 0279 (Free Library of Philadelphia, Philadelphia, Pennsylvania, USA)
- Date (CDLI): Šū-Suen.02.05.26
- Publications: MVN 13 381 (primary)
- Images: /workspace/sumerian-tablets/batch7/P117153/P117153.jpg, /workspace/sumerian-tablets/batch7/P117153/P117153_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Accounts & Inventories**
- **Confidence: Medium**

### Plain English
```
This is one day’s beer and bread. Fine and ordinary beer for Nanše, or for a person of that name, was consumed in the palace. The men of Ligri and the cupbearers received beer and bread as well, and the amounts are given in gur, barig, ban, and sila. It is day 26 of month Munu-gu, the fifth month at Girsu. The year is the boat Ibex, the 2nd or 3rd year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P117153 = MVN 13, 381 
#atf: lang sux 
@tablet 
@obverse 
1. 3(barig) 1(ban2) 6(disz) sila3 kasz saga UR 
2. 2(ban2) 8(disz) sila3 saga 3(barig) kasz du 
3. {d}nansze-kam 
4. szunigin 3(barig) 4(ban2) 4(disz) saga 3(barig) kasz du 
5. sza3 e2-gal-me 
6. 4(ban2) 8(disz) sila3 kasz saga 
7. 2(asz) 3(barig) 4(ban2) 6(disz) sila3 kasz du! gur 
8. 2(asz) 1(barig) 5(ban2) 8(disz) sila3 ninda szu? gur 
@reverse 
1. 1(asz) 2(barig) 1(ban2) 4(disz) sila3 ninda du gur 
2. lu2 li2-ig-ri2{ki}-me 
3. 1(barig) saga 3(barig) 5(ban2) du 
4. 1(asz) 4(ban2) ninda du gur 
5. sagi-me 
6. szunigin 1(barig) saga 3(barig) 5(ban2) du 1(asz) 4(ban2) ninda du gur 
7. u4 2(u) 6(disz)-kam 
8. iti munu4-gu7 
9. mu ma2-dara3!(LUL)
```

### Tentative translation
```
Obv. 1. 3 barig 1 ban 6 sila (= 196 sila) of fine beer (kaš saga), of 'UR' quality(?);
2. 2 ban 8 sila (= 28 sila) of fine (beer), 3 barig (= 180 sila) of ordinary(?) beer (kaš du):
3. it is (for) Nanše ({d}nanše-kam).
4. Total: 3 barig 4 ban 4 sila (= 224 sila) of fine (beer), 3 barig (= 180 sila) of ordinary beer;
5. they are (for) inside the palace.
6. 4 ban 8 sila (= 48 sila) of fine beer,
7. 2 gur 3 barig 4 ban 6 sila (= 826 sila) of ordinary beer,
8. 2 gur 1 barig 5 ban 8 sila (= 718 sila) of 'šu?' bread,
Rev. 1. 1 gur 2 barig 1 ban 4 sila (= 434 sila) of ordinary bread:
2. they are the men of Ligri.
3. 1 barig (= 60 sila) of fine (beer), 3 barig 5 ban (= 230 sila) of ordinary (beer),
4. 1 gur 4 ban (= 340 sila) of ordinary bread:
5. they are the cupbearers.
6. Total: 1 barig of fine (beer), 3 barig 5 ban of ordinary (beer), 1 gur 4 ban of ordinary bread.
7. Day 26,
8. month: Munu-gu (Girsu month 5),
9. year: "the boat Ibex (of the abzu)" (= Šu-Suen 2, or 3; see note).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P117153, fetched 2026-12-14 with curl -k; refs/oracc_P117153.html). The edition (MVN 13, 381) was not consulted. Metrological system: Ur III capacity (metrology.md): 10 sila = 1 ban2, 6 ban2 = 1 barig (60 sila), 5 barig = 1 gur (300 sila). Girsu used the standard Ur III gur here; the figures are consistent with it.

Arithmetic: line 4 total, fine beer: 196 + 28 = 224 sila = 3 barig 4 ban 4 sila ✓; ordinary beer 180 = 3 barig ✓ (High). The rev. 6 total repeats exactly the cupbearers' section (rev. 3-4). It is not a grand total of the tablet, and the men of Ligri section has no total. The two 'totals' are therefore section totals. Sums in sila: lines 6-8 + rev. 1 = 48 + 826 + 718 + 434. No grand total to check.

Glosses: kaš = beer; sag10 'rare, precious' = 'fine (quality)' (ORACC sag). UR after kaš saga is lemmatized by ORACC as 'a qualification of excellent beer'; I keep it as 'UR quality(?)' (Medium-low). 'kaš du': ORACC lemmatizes du as 'to go', which does not fit. 'Ordinary' is the conventional rendering of du in beer and bread qualities (batch 6, P211784, same problem) [not verified]. 'ninda šu?' in line 8: the second sign is doubtful in CDLI, so the bread type is left untranslated. The ORACC corpus has a bread 'ninda šu ur3-ra' (e.g. BM 019986 o ii 15, in refs/s_aur3ra.html). This may be the same bread written short, but that is not verified. sagi = šagia 'cup-bearer' (ePSD2; lexicon.md).

Line 3, '{d}nanše-kam': ORACC lemmatizes it as a personal name 'Nanšekam'. Here it closes a section, like '-me' 'they are' in rev. 2 and rev. 5, so it can also be read 'it is (that) of Nanše' (DN + genitive -ak + copula -am), i.e. beer for the goddess Nanše's cult. **Scholarly disagreement:** ORACC (PN) against a genitive-copula reading (mine). Both are possible. I give the DN reading in the English with the PN alternative here (Medium-low). Line 5 'sza3 e2-gal-me' = 'they are (for) inside the palace' (ORACC egal + -me). Whether it refers to lines 1-4 only is not certain.

rev. 2: 'lu2 li2-ig-ri2{ki}-me' = 'they are men of Ligri' (ORACC: Ligri is a settlement name, SN).

Date: day 26 (u4 2(u) 6(disz)-kam). Month munu4-gu7 = Girsu month 5 after Šulgi 12 (CDLI Ur III month table, refs/ur3months.html; CDLI date field '.05.26' agrees). Year 'mu ma2-dara3!(LUL)' (CDLI marks dara3 as a correction of a LUL-shaped sign) is a short form naming only the boat 'Ibex (of the abzu)'. That fits both Šu-Suen 2b ('Šu-Suen ... made/caulked the boat of Enki, Ibex of the abzu') and 3a (mu us2-sa ...) on the CDLI wiki year_names_shu-suen. CDLI's date field says ŠS 2. Our choice: ŠS 2 ≈ 2034 BC (MC), alternative ŠS 3 ≈ 2033 BC (MC); ORACC lemmatizes the boat name only.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: capacity system named; every amount converted to sila and the stated total checked (224 ✓); the second 'total' identified as a section total; ORACC 'du = go' rejected; {d}nanše-kam PN/DN disagreement recorded; Girsu month number from the CDLI table; short year form flagged.


## P103791 — AUCT 1, 946 = AUCT 3, 282
- CDLI: https://cdli.earth/artifacts/103791 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/103791)
- One-line description: Ur III Nippur purchase note: 1 (unit, not stated) of sesame oil for 5 shekels of silver, bought for (or by) Anne-mu from Ur-Suana; sealed by Anne-mu, son of Lugal-mu; month Udru (Nippur month 11), year after 'Šu-Suen built the Amurru wall' (Šu-Suen 5).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Administrative
- Museum no.: AUAM 73.0429 (Siegfried H. Horn Museum, Institute of Archaeology, Andrews University, Berrien Springs, Michigan, USA)
- Date (CDLI): Šū-Suen.05.11.00 (us2 year)
- Publications: AUCT 1 946 (primary); AUCT 3 282 (history)
- Images: /workspace/sumerian-tablets/batch7/P103791/P103791.jpg, /workspace/sumerian-tablets/batch7/P103791/P103791_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
One unit of sesame oil, the unit not stated, was bought for 5 shekels of silver for Anne-mu from Ur-Suana. Anne-mu sealed the tablet. The month is Udru, the eleventh month at Nippur. The year is the year after Šu-Suen built the Amurru wall, his 5th year. The seal names Anne-mu, son of Lugal-mu.
```

### Transliteration (CDLI ATF)
```
&P103791 = AUCT 1, 946 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) i3-gesz 
2. 5(disz) gin2 ku3-sze3 
3. an-ne2-mu-ra 
4. ki ur-{d}su4-an-na-ke4 
5. in-szi-sa10 
6. iti udru{duru5} 
@reverse 
$ blank space 
1. mu us2-sa {d}szu-{d}suen bad3 mar-tu mu-du3 
@seal 1 
1. an-ne2-mu 
2. dumu lugal#-mu
```

### Tentative translation
```
Obv. 1. 1 (unit not stated) of sesame oil
2. for 5 shekels of silver,
3. for Anne-mu,
4. from Ur-Suana
5. he bought (in-ši-sa10).
6. Month: Udru (Nippur month 11).
Rev. 1. Year after: "Šu-Suen built the Amurru wall" (= Šu-Suen 5).
Seal: Anne-mu, son of Lugal-mu.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P103791, fetched 2026-12-14 with curl -k; refs/oracc_P103791.html). The editions (AUCT 1, 946 = AUCT 3, 282) were not consulted. Metrological system: Ur III weight for silver (1 gin2 = 1/60 mina ≈ 8.3 g; metrology.md).

Line 1: '1(disz) i3-gesz': i3-ĝeš = iŋeš 'sesame oil' (ORACC). The capacity unit is not written. Liquids are normally measured in sila or capacity shekels (metrology.md), and '1(disz)' alone does not say which. I do not supply a unit. The price of 5 shekels would be very high for a single sila of oil, which suggests a larger unit or a container, but I did not check Ur III oil prices [not verified]. Line 2: ku3-sze3 'for silver' (terminative -še3 for the price; ORACC kug,eše).

Lines 3-5: 'an-ne2-mu-ra' has the dative -ra 'for Anne-mu'. 'ki ur-{d}su4-an-na-ke4' = 'from Ur-Suana' (ORACC: genitive + ergative -ak-e, absorbed into 'ki ...'; ORACC normalizes the name 'Uransiʾanak'). 'in-ši-sa10' = sa10 'to buy' (ePSD2; lexicon.md) with -ši- 'for it' (terminative) and 3sg -n-. The buyer is not named as an ergative. Anne-mu's seal is on the tablet, so he is probably the buyer, and the dative may mark him as the person the purchase was made for (Medium) [not verified]. That Ur-Suana was the seller ('from') is grammatically clear (High).

Month: udru{duru5} (ORACC Udduru) is listed as the 11th Nippur month on the CDLI wiki ur_iii_calendars page and in the CDLI Ur III month table (11). CDLI date field '.11' agrees. Year: Šu-Suen 5, 'mu us2-sa {d}šu-{d}suen ... bad3 mar-tu ... mu-du3', here shortened to 'mu us2-sa {d}szu-{d}suen bad3 mar-tu mu-du3' (CDLI wiki year_names_shu-suen: 4b = the wall built, 5 = the year after) (High). CDLI date field 'Šū-Suen.05.11.00 (us2 year)' agrees. ŠS 5 ≈ 2031 BC (MC).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: unwritten oil unit left unsupplied; price plausibility flagged, not resolved; dative/agent problem stated; Nippur month numbered from the wiki and the CDLI table; year matched to ŠS 5, MC date given.


## P130519 — SumRecDreh 22
- CDLI: https://cdli.earth/artifacts/130519 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/130519)
- One-line description: Ur III (Drehem) note of 1 gur 4 barig (540 sila) of barley as hire of a boat that the šabra sailed from Sagdana to Šulgi-hegal, issued on the authority of a letter-order ('when he had said to him'); year 'Simanum was destroyed' (Šu-Suen 3). CDLI catalogues it as a letter.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Letter
- Museum no.: DIOC — (anonymous, New York, New York, USA)
- Date (CDLI): Šū-Suen.03.00.00
- Publications: SumRecDreh 22 (primary); Nisaba 30 60 (history)
- Images: /workspace/sumerian-tablets/batch7/P130519/P130519.jpg, /workspace/sumerian-tablets/batch7/P130519/P130519_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
One gur 4 barig of barley, 540 sila, was the hire of a boat that the administrator sailed from Sagdana to Šulgi-hegal, issued because of a letter-order, when he had said to him. The year is the one in which Simanum was destroyed, the 3rd year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P130519 = SumRecDreh 22 
#atf: lang sux 
@tablet 
@obverse 
1. 1(asz) 4(barig) sze gur 
2. a2 ma2 hun-ga2 
3. sag-da-na-ta {d}szul-gi-he2-gal2{ki}-sze3 
4. szabra u3-a 
@reverse 
1. u3-na-a-du11-ta 
$ blank space 
2. mu si-ma-num2{ki} ba-hul
```

### Tentative translation
```
Obv. 1. 1 gur 4 barig (= 540 sila) of barley,
2. hire of a hired boat (a2 ma2 hun-ga2),
3. from Sagdana to Šulgi-hegal,
4. (which) the šabra sailed (u3-a),
Rev. 1. on the basis of (his) having said to him (u3-na-a-du11-ta).
2. Year: "Simanum was destroyed" (= Šu-Suen 3).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P130519, fetched 2026-12-14 with curl -k; refs/oracc_P130519.html). The edition (SumRecDreh 22) was not consulted. Metrological system: Ur III capacity (1 gur = 5 barig = 300 sila; metrology.md). 1(asz) 4(barig) gur = 300 + 240 = 540 sila ≈ 540 litres (reader's aid).

Category: CDLI's genre is 'Letter', but the tablet is not itself a letter. It has no addressee and no 'he2-na-ab-šum2-mu' order (formulae.md, letter-orders). It records a barley payment made 'from (the) "u3-na-a-du11"', i.e. on the authority of a letter-order. So it is filed under Receipts & Transactions. Rev. 1 u3-na-a-du11-ta: ORACC analyses dug4 'to say' with prospective u3-, dative -na- and ablative -ta. 'u3-na-a-du11' is the opening 'say to him' of Ur III letter-orders (formulae.md, P134762), so '-ta' here plausibly means 'from/according to the letter-order' (Medium) [not verified].

Line 2: a2 = 'rent, hire' (ORACC; ePSD2 a2 includes 'wage, wages; rent'). ma2 hun-ga2 = 'hired boat' (ORACC huŋ 'to hire, rent'; cf. lu2 hun-ga2 'hireling', lexicon.md). Line 3: Sagdana and Šulgi-hegal are lemmatized as settlement names (SN) by ORACC. Their location was not checked [not verified]. Line 4: 'szabra u3-a': šabra 'chief administrator of a temple or other household'; u3 'to sail a ship' + nominalizer -a (ORACC). The šabra is not named. The relative construction '(which) the šabra sailed' is my reading (Medium).

Provenience is given by CDLI as Puzriš-Dagan. Year: 'mu si-ma-num2{ki} ba-hul', a short form of Šu-Suen 3b (CDLI wiki year_names_shu-suen; see P292473 above), as in CDLI's date field. No month is given. ŠS 3 ≈ 2033 BC (MC).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: capacity converted (540 sila); category chosen against CDLI's 'Letter' genre with reasons; letter-order formula cited from formulae.md; year matched (ŠS 3b short form), MC date given.


## P113839 — MVN 03, 279
- CDLI: https://cdli.earth/artifacts/113839 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/113839)
- One-line description: Ur III Adab receipt: 2 gur of barley from Ilak-nuʾid and 10 + 30 (sila?) of flour from Abba-kalla and the kuš7 official Šeš-kiag-mu, via Irib, on behalf of Šena, received by the merchant Lu-Suen; year 'Šu-Suen destroyed the land of Zabšali' (Šu-Suen 7).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Adab (mod. Bismaya)
- Genre: Administrative
- Museum no.: FLP 0945 (Free Library of Philadelphia, Philadelphia, Pennsylvania, USA)
- Date (CDLI): Šū-Suen.07.00.00
- Publications: MVN 3 279 (primary)
- Images: /workspace/sumerian-tablets/batch7/P113839/P113839.jpg, /workspace/sumerian-tablets/batch7/P113839/P113839_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261218)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
The merchant Lu-Suen received, from Ilak-nuʾid, 2 gur of barley, and flour from Abba-kalla and from the official Šeš-kiag-mu, the flour amounts perhaps in sila, via Irib, on behalf of Šena. The year is the one in which King Šu-Suen destroyed the land of Zabšali, his 7th year. The seal names Lu-Suen, son of Zugali, merchant.
```

### Transliteration (CDLI ATF)
```
&P113839 = MVN 03, 279 
#atf: lang sux 
@tablet 
@obverse 
1. 2(asz) sze gur 
2. ki i-la-ak-nu-id-ta 
3. 1(u) zi3 ki ab-ba-kal-la 
4. 3(u) zi3 ki szesz-ki-ag2-mu szusz3-ta 
5. giri3 i-ri-ib 
6. mu sze-na-sze3 
@reverse 
1. ki i-la-ak-nu-id-ta 
2. lu2-{d}suen 
3. szu ba-ti 
$ seal impression 
4. mu {d}szu-{d}suen lugal uri5{ki}-ma-ke4 ma-da za-ab-sza-li{ki} mu-hul 
@seal 1 
1. lu2-{d}suen 
2. dumu zu-ga-li2 
3. dam-gar3
```

### Tentative translation
```
Obv. 1. 2 gur (= 600 sila) of barley
2. from Ilak-nuʾid;
3. 10 (sila?) of flour from Abba-kalla;
4. 30 (sila?) of flour from Šeš-kiag-mu, the kuš7 (official);
5. via Irib;
6. on behalf of (mu ... -še3) Šena.
Rev. 1. From Ilak-nuʾid
2. Lu-Suen
3. received.
(seal impression)
4. Year: "Šu-Suen, king of Ur, destroyed the land of Zabšali" (= Šu-Suen 7).
Seal: Lu-Suen, son of Zugali, merchant.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (epsd2/admin/ur3/P113839, fetched 2026-12-14 with curl -k; refs/oracc_P113839.html). The edition (MVN 3, 279) was not consulted. Metrological system: Ur III capacity (metrology.md). 2(asz) sze gur = 2 gur = 600 sila. The flour amounts '1(u) zi3' and '3(u) zi3' have no unit. Written with disz/u numerals and no gur, they are most likely sila (10 and 30 sila), but that is an assumption [not verified].

Glosses: zi3 = zid 'flour' (ORACC); szusz3 = kuš7 'a high official' (ORACC; see P209799 above for the gloss); giri3 PN 'via PN'; szu ba-ti 'received' (formulae.md); dam-gar3 = damgar 'merchant' (ORACC; lexicon.md). Line 6: 'mu Še-na-še3': mu 'name' + terminative -še3, 'on behalf of / for the sake of Šena'. ORACC lemmatizes mu as 'name' and Šena as a personal name (Medium-high).

Structure: 'ki i-la-ak-nu-id-ta' appears twice (obv. 2 and rev. 1). The first time it names the source of the barley. The second, before 'Lu-Suen received', may show that the whole delivery counts as coming from Ilak-nuʾid's account. That is my interpretation (Medium-low). Ilak-nuʾid, Irib and Zugali are Akkadian or non-Sumerian names (ORACC lemmatizes them as personal names without normalization).

Year: 'mu {d}šu-{d}suen lugal uri5{ki}-ma-ke4 ma-da za-ab-ša-li{ki} mu-hul'. This is Šu-Suen 7b without 'lugal an ub-da 4-ba' ('king of the four quarters'; CDLI wiki year_names_shu-suen) (High). 8a = mu us2-sa ma-da za-ab-ša-li{ki} ba-hul. CDLI date field Šū-Suen.07 agrees. ŠS 7 ≈ 2029 BC (MC). Provenience Adab per CDLI. No month is given.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: gur converted; unwritten flour unit marked as assumed; the repeated ki-PN-ta noted and interpreted with Medium-low confidence; year matched to ŠS 7b (shortened), MC date given.


## P479369 — NABU 2015/062
- CDLI: https://cdli.earth/artifacts/479369 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/479369)
- One-line description: Ur III Garšana-archive fish receipt (tablet and envelope): 100 split fish and 8 second-grade carp, a delivery from Dayya, received by Šu-Nisaba in Nippur; seal of Šu-Nisaba, servant of Šu-Kabta; month Kisiki-Ninazu, year after 'the boat Ibex of the Abzu was caulked' (Šu-Suen 3).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Garšana (mod. uncertain)
- Genre: Account
- Museum no.: SBen 22 (anonymous, Victoria, Australia)
- Date (CDLI): Šū-Suen.03.05.00 (us2 year) ?
- Publications: NABU 2015/062 (primary); RA 110 (pp. 23-34) 025-026 02 (history)
- Images: /workspace/sumerian-tablets/batch8/P479369/P479369.jpg, /workspace/sumerian-tablets/batch8/P479369/P479369_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Šu-Nisaba received in Nippur a delivery from Dayya of 100 split fish, perhaps gutted and dried, and 8 second-grade carp. The delivery is called an arm, perhaps a labour obligation. The month is Kisiki-Ninazu, the fifth month at Garšana. The year is the year after the boat Ibex of the Abzu was caulked, the 3rd year of King Šu-Suen. The envelope repeats the receipt, partly restored, and its year line is broken. The seal names Šu-Nisaba, scribe, servant of Šu-Kabta.
```

### Transliteration (CDLI ATF)
```
&P479369 = NABU 2015/062 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2)# 4(u)# ku6 al-dar-ra 
2. 8(disz) ku6 suhur 2(disz)-kam us2 
3. a2# mu-kux(DU) 
4. ki# [da]-a-a-ta 
@reverse 
1. szu-{d}nisaba 
2. szu ba-an-ti 
3. sza3 nibru#{ki} 
4. iti# ki#-siki-{d}nin-a-zu 
5. mu# us2#-sa ma2-dara3-abzu ba-ab-du8 
@envelope 
@obverse 
1. [1(gesz2)] 4(u)#? ku6 al-dar#-[ra] 
2. 8(disz)# ku6 suhur 2(disz)-[kam us2] 
3. a2 mu#-kux(DU)# 
4. [ki da-a]-a#-ta 
5. [szu-{d}]nisaba# 
@reverse 
1. [szu ba-an?]-ti# 
2. [sza3] nibru#{ki} 
3. [iti ki-siki]-{d#}[nin-a-zu] 
4. [mu ...] 
@seal 1 
1. szu-[{d}nisaba] 
2. [dub]-sar 
3. [ARAD2 szu-{d}]kab2-[ta]
```

### Tentative translation
```
Tablet
Obv. 1. 100 split (= gutted and dried?) fish (ku6 al-dar-ra);
2. 8 carp (suhur), second grade (2-kam us2):
3. a delivery (mu-DU) (as) "arm" (a2; = labour obligation?);
4. from Dayya
Rev. 1. Šu-Nisaba
2. received;
3. in Nippur.
4. Month: Kisiki-Ninazu (Garšana month 5).
5. Year after "the boat 'Ibex of the Abzu' was caulked" (= Šu-Suen 3).
Envelope: duplicate of obv. 1-rev. 3 (partly restored by CDLI); the year line is broken.
Seal: Šu-[Nisaba], scribe, [servant of Šu]-Kabta.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P479369/html, fetched 2026-12-14 with curl -k; refs/oracc_P479369.html). Edition NABU 2015/062 and the citation in RA 110 (pp. 23-34) were not consulted. CDLI provenience: Garšana (mod. uncertain); CDLI genre 'Account' with the comment 'fish account'. The museum no. 'SBen 22' is as given by CDLI.

Glosses follow the ORACC lemmatization: kud (ku6) 'fish', dar 'to split, break up' (al-dar-ra, stative al- + nominalizing -a), suhur 'carp', mu-DU 'delivery', šu ... teŋ 'to receive', šag4 'in (the heart of)'. 'Split fish' presumably means fish split open for drying; ePSD2 gives only 'to split, break up, crush' for dar, so 'gutted and dried' is my gloss [not verified].

'2(disz)-kam us2': ORACC lemmatizes us2 as 'side', but in Ur III livestock texts 'N-kam us2' is the standard quality grade ('N-th grade, following'; batch 5 P105191 on ORACC us 'to be of lesser quality'). I take it the same way for carp, '2nd grade' (Medium). This grade term for fish has not been checked against other fish texts [not verified].

'a2 mu-kux(DU)': ORACC lemmatizes a2 as 'arm' and mu-DU as 'delivery', without syntax. a2 commonly means 'labour, wage' in Ur III texts, so this may be a delivery owed as a labour obligation (e.g. by fishermen), but that is a guess (Low) [not verified].

Numbers: 1(geš2) 4(u) = 60 + 40 = 100 fish (High; geš2 = 60, not 1(aš)). The envelope's '[1(gesz2)] 4(u)#?' has the 60 restored by CDLI.

Month: Kisiki-Ninazu is month 5 in the Garšana column of the CDLI Ur III month table (it is month 4 at Drehem before Šu-Suen 3). CDLI's date field (Šū-Suen.03.05.00) agrees (High).

Year: 'mu us2-sa ma2-dara3-abzu ba-ab-du8' = short form of Šu-Suen 3a, 'mu us2-sa ma2 dara3-abzu {d}en-ki ba-ab-du8 ba-dim2' (CDLI wiki year_names_shu-suen; here without {d}en-ki and ba-dim2). Šu-Suen 3 (MC ≈ 2033 BC; Sallaberger & Schrakamp 2015, Šu-Suen 2035–2027) (High). CDLI dates it to ŠS 3 with the remark '(us2 year)'.

Seal: CDLI restores the master as Šu-Kabta. Šu-Kabta is known as the owner of the Garšana estate [ref, not verified this session]. 'ARAD2' (servant) is fully restored, so 'servant of Šu-Kabta' rests on CDLI's restoration (Medium).

Place: the receipt is issued 'in Nippur' (šag4 nibru{ki}), although CDLI files the tablet under Garšana (archive attribution).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: date field checked against the year name and month table; numbers checked for place value; ORACC lemmas used as hints (the us2 'side' lemma overridden by the quality-grade reading, flagged); 'a2' left as an open problem. Confidence Medium because of a2 and the grade term.


## P124214 — OIP 121, 484
- CDLI: https://cdli.earth/artifacts/124214 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/124214)
- One-line description: Ur III Drehem receipt of dead animals: 2 nanny goats and 2 billy goats of wild-goat stock (a-dara4) and 1 gazelle, dead, on day 23, from Lu-dingira, received by Šulgi-irimu; month Ezem-mah, year 'Enunugal(anna) was installed as en of Inanna' (Amar-Suen 5).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: OIM A04392 (Institute for the Study of Ancient Cultures West Asia & North Africa Museum, Chicago, Illinois, USA)
- Dimensions: 25.0 x 23.0 x 13.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.05.09.23
- Publications: OIP 121 484 (primary)
- Images: /workspace/sumerian-tablets/batch8/P124214/P124214.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Receipts & Transactions**
- **Confidence: Medium-high**

### Plain English
```
On day 23 Šulgi-irimu received from Lu-dingira 2 dead nanny goats and 2 dead billy goats of wild-goat stock, that description uncertain, and 1 dead gazelle. The month is Ezem-mah, the ninth month at Drehem. The year is the one in which Enunugalanna was installed as priest of Inanna, the 5th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P124214 = OIP 121, 484 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) ud5 a-dara4 
2. 2(disz) masz2 a-dara4 
3. 1(disz) masz-da3 
4. ba-usz2 
5. u4 2(u) 3(disz@t)-kam 
@reverse 
1. ki lu2-dingir-ra-ta 
2. {d}szul-gi-iri-mu 
3. szu ba-ti 
4. iti ezem-mah 
5. mu en-unu6-gal {d}inanna ba-hun
```

### Tentative translation
```
Obv. 1. 2 nanny goats (ud5), wild-goat hybrids(?) (a-dara4),
2. 2 billy goats (maš2), wild-goat hybrids(?),
3. 1 gazelle (maš-da3):
4. dead (ba-uš2),
5. day 23.
Rev. 1. From Lu-dingira
2. Šulgi-irimu
3. received.
4. Month: Ezem-mah (Drehem month 9).
5. Year: "Enunugal(anna) was installed (as en-priest) of Inanna" (= Amar-Suen 5).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P124214/html, fetched 2026-12-14 with curl -k; refs/oracc_P124214.html). Edition OIP 121 484 was not consulted.

Glosses follow the ORACC lemmatization: uzud (ud5) '(female) goat', maš2 'goat', a 'semen, sperm', durah (dara4) 'wild goat, mountain goat', mašda 'gazelle', uš2 'to die' (ba-uš2 'dead'), šu ... teŋ 'to receive'. Persons: Lu-dingira (lu2-dingir-ra) and Šulgi-irimu ({d}šul-gi-iri-mu; ORACC Šulgiririŋu, 'Šulgi is my city'). Šulgi-irimu receiving dead animals is a familiar Drehem pattern [not verified for this archive].

**Scholarly disagreement (a-dara4).** ORACC lemmatizes 'a' as 'semen, sperm' + durah 'wild goat', i.e. literally '(of) wild-goat seed'. By analogy with 'a udu hur-sag', which the batch 4 review (Ozaki, CDLB 2024:5) takes as a mountain-sheep hybrid, I translate 'wild-goat hybrid(?)'. An alternative is a breed or 'wild-goat type' goat without implying crossing (cf. the a-lu / breed view for the sheep term, CAD and PSD as cited in reviews/batch4.md). Our choice: 'wild-goat hybrid(?)', with the question mark (Medium). I did not find a study that treats ud5/maš2 a-dara4 specifically [not verified].

maš2 here is taken as 'billy goat' in contrast to ud5 'nanny goat' (ePSD2 maš2 is just 'goat'; the male sense is contextual, Medium-high).

Numbers: 2 + 2 + 1 = 5 animals; no total is written. '3(disz@t)' in the day number is a variant form of 3, read 23 (High).

Month: Ezem-mah = Drehem month 9 for Amar-Suen 4–5 (CDLI Ur III month table, column 'Drehem AS4-5'; reviews/batch4.md). CDLI date field Amar-Suen.05.09.23 agrees (High).

Year: 'mu en-unu6-gal {d}inanna ba-hun' = short form of Amar-Suen 5b, 'mu en-unu6-gal-an-na en-{d}inanna unu{ki}-ga ba-hun' (CDLI wiki amar-suen_year-names; year-names.md has the same short form). Amar-Suen 5 (MC ≈ 2040 BC; Sallaberger & Schrakamp 2015) (High). ORACC lemmatizes 'en-unu6-gal' as the name EnunugalAnak.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: year and month checked against the wiki and the month table; day number checked; a-dara4 flagged with a disagreement note. Confidence Medium-high (the structure is certain; the animal term is not).


## P234939 — KM 89154
- CDLI: https://cdli.earth/artifacts/234939 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/234939)
- One-line description: Ur III Drehem receipt of wool: 78 talents 8⅓ minas of native (emegir-sheep) wool, weighed(?) at 1 talent 2 minas per 'stone', the fleece of delivered sheep, received by Lukalla via the scribe Nur-Suen; month Ezem-Šulgi, year 'the Amorite wall was built' (Šu-Suen 4).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: KM 89154 (Kelsey Museum of Archaeology, University of Michigan, Ann Arbor, Michigan, USA)
- Dimensions: 39.0 x 34.0 x 16.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.04.08.20 ?
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch8/P234939/P234939.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Lukalla received 78 talents and 8 and 1/3 minas of native wool, perhaps weighed at 1 talent 2 minas per weight-stone, the fleece of sheep that had been delivered. The day is the 20th or later, the number broken. It came via the scribe Nur-Suen. The month is Ezem-Šulgi, the eighth month at Drehem after the reform in Šu-Suen’s third year. The year is the one in which the Amorite wall was built, the 4th year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P234939 = KM 89154 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 1(u) 8(asz) gu2 8(disz) 1/3(disz) ma-na siki#-gi 
2. na4 1(asz) gu2 2(disz) ma-na-ta 
3. bar udu mu-kux(DU)-[ra] 
@reverse 
1. u4 2(u) [...] 
2. mu-kux(DU)# 
3. lu2-kal-la szu ba-ti 
4. giri3 nu-ur2-{d}suen dub-sar 
5. iti ezem-{d}szul-gi 
6. mu bad3 mar-tu ba-du3
```

### Tentative translation
```
Obv. 1. 78 talents 8⅓ minas of native wool (siki-gi),
2. (at) a weight-stone (na4) of 1 talent 2 minas each,
3. fleece (bar) of the delivered sheep (udu mu-DU-ra);
Rev. 1. day 2[x];
2. delivery.
3. Lukalla received.
4. Via Nur-Suen, the scribe.
5. Month: Ezem-Šulgi (Drehem month 8 after the Šu-Suen 3 reform).
6. Year: "the Amorite wall was built" (= Šu-Suen 4).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P234939/html, fetched 2026-12-14 with curl -k; refs/oracc_P234939.html). CDLI lists no publication; the designation 'KM 89154' is the museum number (Kelsey Museum of Archaeology, University of Michigan, per CDLI). CDLI genre comment: 'Receipt of wool.'

Glosses follow the ORACC lemmatization: gun2 'talent', ma-na 'mina', sikigi 'wool of the emegir-sheep' (siki-gi, here 'native wool'), na4 'stone weight', bar 'outside, (other) side', udu 'sheep', mu-DU 'delivery', ŋiri3 'via', dubsar 'scribe'.

Metrology: Ur III weight (1 talent = 60 minas). 1(geš2) 1(u) 8(aš) gu2 = 60 + 10 + 8 = 78 talents (High: 1(geš2) = 60, and 8(aš) is the counting form used with gu2), + 8⅓ minas = 4,688⅓ minas ≈ 2,340 kg (reader's aid only, at ≈ 0.5 kg per mina; metrology.md).

'na4 1(asz) gu2 2(disz) ma-na-ta': literally 'stone: 1 talent 2 minas each'. Two readings: (a) the wool was weighed in units ('stones') of 62 minas each; (b) it was weighed with a 62-mina weight stone (a heavy talent?). The total does not divide evenly by 62 minas (4,688⅓ / 62 ≈ 75.6), so it is not a whole number of 62-mina bundles unless there is a remainder (Arithmetic: High; meaning: Low) [not verified].

'bar udu mu-kux(DU)-ra': ORACC gives bar as 'outside, (other) side'; I take bar udu as 'sheep fleece' (wool plucked from the delivered sheep), a contextual reading (Medium) [not verified]. The -ra on mu-DU is lemmatized by ORACC as the genitive ('of the delivery').

Day: 'u4 2(u) [...]' = day 20-29; the units are broken (CDLI date field gives day 20 with a question mark).

Month: Ezem-Šulgi is Drehem month 7 up to and including Šu-Suen 3 (CDLI Ur III month table); after the Šu-Suen 3 reform the old months move one place (wiki ur_iii_calendars, note on a2-ki-ti 'seventh month following Shu-Suen's third year'), giving month 8. CDLI date field Šū-Suen.04.08.20 agrees (Medium-high).

Year: 'mu bad3 mar-tu ba-du3' = short form of Šu-Suen 4b, 'mu {d}šu-{d}suen lugal uri2{ki}-ma-ke4 bad3 mar-tu mu-ri-iq ti-id-ni-im mu-du3' (CDLI wiki year_names_shu-suen). Šu-Suen 5 and 6a are 'mu us2-sa ...' of the same event, so the form without us2-sa is ŠS 4 (High). Šu-Suen 4 (MC ≈ 2032 BC; Sallaberger & Schrakamp 2015). ORACC lemmatizes mar-tu as 'westerner'; 'Amorite wall' is the conventional English.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: numbers converted in native units and checked; year and month checked; na4 ... -ta and bar udu flagged as uncertain. Confidence Medium.


## P112796 — MCS 5, 32 AOTc 377
- CDLI: https://cdli.earth/artifacts/112796 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/112796)
- One-line description: Ur III Girsu messenger-type issue: royal fine beer, semolina, dates, sesame oil and a grass-fed sheep for (the escort of) the statue of Šu-Suen going to NE-duhhu-NE; sealed by Ubar, royal messenger; extra month Še-sag-ku, year 'the en of Nanna of Karzida was installed' (Amar-Suen 9).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: AO 27553 (Louvre Museum, Paris, France)
- Date (CDLI): Amar-Suen.09.11d.00 (intercalated)
- Publications: MCS 5 32 AOTc 377 (primary); RA 077 (pp. 69-71) 69  (history); DAS 377 (history); Sallaberger, OBO 160/3 p. 302 (history)
- Images: /workspace/sumerian-tablets/batch8/P112796/P112796.jpg, /workspace/sumerian-tablets/batch8/P112796/P112796_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Royal fine beer, semolina, dates, sesame oil, and a grass-fed sheep were issued for the statue of Šu-Suen that went to a place whose name is unclear. Ubar, a royal messenger, sealed the tablet. The month is the extra month Še-sag-ku, after the eleventh month at Girsu. The year is the one in which the priestess of Nanna of Karzida was installed, the 9th year of King Amar-Suen. The seal names Ubar and a profession that is uncertain.
```

### Transliteration (CDLI ATF)
```
&P112796 = MCS 5, 32 AOTc 377 
#atf: lang sux 
@tablet 
@obverse 
1. 3(ban2) kasz saga lugal 
2. 3(ban2) n sila3 dabin 
$ erased line 
3. 1(disz) sila3 zu2-lum 
4. 1/2(disz) sila3 i3-gesz 
5. 1(disz) udu u2 
@reverse 
1. alan {d}szu-{d}suen 
2. NE-<duh>-hu-NE{ki} gen-na 
$ blank space 
# seal impression 
3. kiszib3 u-bar lu2 kin-gi4-a lugal 
4. iti diri sze-sag11-ku5 
5. mu en {d}nanna kar-zi-da ba-hun 
@seal 1 
1. u-bar 
2. u3-kul 
3. szu-{d}nin-szubur
```

### Tentative translation
```
Obv. 1. 3 ban2 (= 30 sila) of fine royal beer (kaš sag10 lugal),
2. 3 ban2 n sila of semolina (dabin),
(erased line)
3. 1 sila of dates,
4. ½ sila of sesame oil,
5. 1 grass-fed sheep (udu u2):
Rev. 1. (for) the statue of Šu-Suen
2. that went (gen-na) to NE-<duh>-hu-NE.
(seal impression)
3. Sealed document of Ubar, royal messenger (lu2 kin-gi4-a lugal).
4. Month: extra Še-sag-ku (intercalary month after Girsu month 11).
5. Year: "the en(-priestess) of Nanna of Karzida was installed" (= Amar-Suen 9).
Seal: Ubar, u3-kul (profession?), Šu-Ninšubur.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P112796/html, fetched 2026-12-14 with curl -k; refs/oracc_P112796.html). Edition MCS 5 32 (AOTc 377) and the citations RA 77 (pp. 69-71) p. 69, DAS 377 and Sallaberger, OBO 160/3 p. 302 were not consulted. That a statue of Šu-Suen is discussed in those works is likely but [not verified].

Glosses follow the ORACC lemmatization: kaš 'beer', sag10 '(to be) precious' (kaš saga lugal 'fine beer of the king', a beer quality), sila3 (capacity unit), dabin 'semolina, barley grits', zulum (zu2-lum) 'dried date', iŋeš (i3-ŋeš) 'sesame oil', udu u2 'grass(-fed) sheep', alan 'image, statue', ŋen 'to go' (gen-na 'which went'), kišib 'sealed document', kiŋgia 'messenger', dirig 'extra'.

Metrology: Ur III capacity, 1 ban2 = 10 sila (metrology.md). 3(ban2) = 30 sila (High). In obv. 2 'n' is CDLI's sign for an unread number of sila, so the semolina amount is 30 + n sila (unknown).

Place name: CDLI reads 'NE-<duh>-hu-NE{ki}' with an emended (omitted) DUH sign; ORACC leaves it unnormalized ('NE.duh.hu.NE'). I do not normalize it; the reading of NE (bi2/bil2/ne) is open and the place is not identified here (Low) [not verified].

**Scholarly disagreement (u-bar).** ORACC lemmatizes 'u-bar' in rev. 3 and on the seal as ubar 'foreigner, resident alien'. Because u-bar is the first line of the seal, where the owner's name stands, I take it as the personal name Ubar (Medium). The seal's 'u3-kul' is lemmatized by ORACC only as 'a profession' (ukul); line 3 'Šu-Ninšubur' could be the father (with dumu omitted) or the master. I leave the seal untranslated beyond the names (Low).

Statue: a statue of Šu-Suen in Amar-Suen 9, the year before Šu-Suen's accession (Šu-Suen 1 = 2035 BC MC), is interesting historically; whether it reflects the transition to his reign is for the editions to say [not verified].

Month: Girsu še-sag11-ku5 is month 11 (CDLI Ur III month table, Girsu column; the table lists 'diri še-sag11-ku5' as Girsu 11d). CDLI date field Amar-Suen.09.11d.00 '(intercalated)' agrees (High).

Year: 'mu en {d}nanna kar-zi-da ba-hun' = short form of Amar-Suen 9c (en-priestess of Nanna of Karzida installed; year-names.md lists 'mu en kar-zi-da{ki} ba-<hun>' and 'mu en ga-esz ba-hun' as AS 9). Amar-Suen 9 (MC ≈ 2036 BC; Sallaberger & Schrakamp 2015) (High).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: capacity units in native terms; year and month checked; ORACC's 'foreigner' lemma for u-bar overridden as a personal name and flagged; place name left unnormalized. Confidence Medium.


## P145240 — SAT 3, 2040
- CDLI: https://cdli.earth/artifacts/145240 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/145240)
- One-line description: Undated Ur III Umma note of two lines: a deficit of 1 shekel of silver, 'weight of Bizaza' (a person, or possibly a frog-shaped weight).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 00031 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): --.--.00.00
- Publications: SAT 3 2040 (primary)
- Images: /workspace/sumerian-tablets/batch8/P145240/P145240.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Accounts & Inventories**
- **Confidence: Low**

### Plain English
```
A short undated note. The deficit is 1 shekel of silver, the weight of Bizaza, who may be a person, or possibly a frog-shaped weight. The rest of the tablet is blank.
```

### Transliteration (CDLI ATF)
```
&P145240 = SAT 3, 2040 
#atf: lang sux 
@tablet 
@obverse 
1. la2-ia3 1(disz) gin2 ku3-babbar 
2. ki-la2 bi2-za-za
```

### Tentative translation
```
Obv. 1. Deficit (la2-ia3): 1 shekel of silver;
2. weight (ki-la2) of Bizaza (or: by the "frog" weight?).
(rest of the tablet uninscribed)
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P145240/html, fetched 2026-12-14 with curl -k; refs/oracc_P145240.html). Edition SAT 3 2040 was not consulted. The photo (P145240.jpg, YBC 31) shows two lines at the top of the obverse; the rest of the obverse, the reverse and the edges look uninscribed (my reading of the photo; some marks on the left edge could not be judged).

Glosses: la2-ia3 = laʾu 'arrears, deficit' (ORACC; lexicon.md uses 'deficit'), giŋ4 'shekel', kugbabbar 'silver', kila (ki-la2) 'weight' (ePSD2 kila [WEIGHT], 4,570 attestations).

**Scholarly disagreement (bi2-za-za).** (a) ORACC lemmatizes bi2-za-za as a personal name, Bizaza: 'weight of Bizaza'. (b) ePSD2 has bizaza 'frog; figurine of a frog', written bi2-za-za and also na4 bi2-za-za ('stone frog'). Frog-shaped weight stones are known from Mesopotamia [ref, not verified this session], so 'weight (ki-la2) of the frog' could mean silver weighed with a frog-shaped weight. Our choice: keep both; the translation gives the ORACC personal name first. Low either way.

Numbers: 1(diš) gin2 = 1 shekel (≈ 8.3 g, reader's aid; metrology.md) (High).

Date: none on the tablet; CDLI date field '--.--.00.00' (undated) and provenience Umma.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: photo checked for further text; the ORACC personal-name lemma and the ePSD2 'frog' entry both recorded. Confidence Low because the text is too short to decide line 2.


## P142006 — ViOr 8/1, 064
- CDLI: https://cdli.earth/artifacts/142006 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/142006)
- One-line description: Ur III Umma receipt: ⅓ mina (20 shekels) of silver, repaid arrears (la2-ia3 su-ga) for ghee and cheese, from Ur-e'e, received by Dadaga; month Ezem-Šulgi, year 'Kimaš was destroyed' (Šulgi 46).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: UPS — (Università Pontificia Salesiana, Rome, Italy)
- Dimensions: 39.0 x 37.0 x 17.0 mm (H x W x T)
- Date (CDLI): Šulgi.46.10.00
- Publications:  ViOr 8/1 064 (primary)
- Images: /workspace/sumerian-tablets/batch8/P142006/P142006.jpg, /workspace/sumerian-tablets/batch8/P142006/P142006_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Dadaga received from Ur-e'e one third of a mina of silver, 20 shekels, repaid arrears for ghee and cheese. The month is Ezem-Šulgi, the tenth month at Umma. The year is the one in which Kimaš was destroyed, the 46th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P142006 = ViOr 8/1, 064 
#atf: lang sux 
@tablet 
@obverse 
1. 1/3(disz) ma-na ku3-babbar 
2. la2-ia3 su-ga i3-nun ga-ar3 
3. ki ur-e11-e-ta 
4. da-da-ga 
5. szu ba-ti 
$ 1 line blank 
@reverse 
$ blank space 
1. iti ezem-{d}szul-gi 
2. mu ki-masz{ki} ba-hul
```

### Tentative translation
```
Obv. 1. ⅓ mina (= 20 shekels) of silver,
2. repaid arrears (la2-ia3 su-ga) of ghee (i3-nun) (and) cheese (ga-ar3),
3. from Ur-e'e
4. Dadaga
5. received.
(1 line blank)
Rev. (blank space)
1. Month: Ezem-Šulgi (Umma month 10).
2. Year: "Kimaš was destroyed" (= Šulgi 46).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P142006/html, fetched 2026-12-14 with curl -k; refs/oracc_P142006.html). Edition ViOr 8/1 064 was not consulted. CDLI gives the museum no. as 'UPS —'.

Glosses follow the ORACC lemmatization: ma-na 'mina', kugbabbar 'silver', laʾu (la2-ia3) 'arrears', sug (su-ga) 'to replace', inun (i3-nun) 'ghee, clarified butter', gaʾar (ga-ar3) 'cheese'. 'la2-ia3 su-ga' = 'repaid/replaced arrears' is the stock formula in our notes (formulae.md and lexicon.md, P131649) (High). The text does not say whether the silver replaces dairy produce the herdsman Ur-e'e owed; that is the usual reading of such receipts (cheese and ghee arrears paid in silver), but the tablet does not name his office [not verified].

Metrology: Ur III weight, 1 mina = 60 shekels, so ⅓ mina = 20 shekels (≈ 167 g, reader's aid; metrology.md) (High).

Month: Ezem-Šulgi = Umma month 10 (CDLI Ur III month table, Umma column Š40-AS6; before Šulgi 30 the 10th month was UR). CDLI date field Šulgi.46.10.00 agrees (High).

Year: 'mu ki-masz{ki} ba-hul' = Šulgi 46 (short form of 46b; year-names.md: 'Kimaš alone = Š46'; CDLI wiki year_names_shulgi). Šulgi 47a is 'mu us2-sa ki-maš ba-hul', so the form without us2-sa is Š 46 (High). Šulgi 46 (MC ≈ 2047 BC; Sallaberger & Schrakamp 2015, Šulgi 2092–2045).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: weight converted; formula matched to formulae.md; year and month checked. Confidence High for the translation; the background of the arrears is not stated on the tablet.


## P469736 — Nisaba 34, 0571
- CDLI: https://cdli.earth/artifacts/469736 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/469736)
- One-line description: Ur III Umma labour note: 3 workers for 7 days (for/at) the 'ĝeš-eme' of the boatmen(?); month Ezem-Šulgi; sealed by Lu-Enlila, scribe, son of Umani. No year.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: RBC 00621 (J. Rosen Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): 00.00.10.00
- Publications: Mayr, PhD diss (history); YRBC 571 (primary)
- Images: /workspace/sumerian-tablets/batch8/P469736/P469736.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Labor Records**
- **Confidence: Medium-low**

### Plain English
```
Three workers for 7 days were assigned to the wooden tongue of the boatmen, that reading uncertain. The month is Ezem-Šulgi, the tenth month at Umma. There is no year. Lu-Enlila sealed the tablet. The seal names Lu-Enlila, scribe, son of Umani.
```

### Transliteration (CDLI ATF)
```
&P469736 = BPOA 19, 0458 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) gurusz u4# 7(disz)-sze3# 
2. {gesz}eme ma2-lah5# 
3. iti <ezem> {d}szul-gi 
4. kiszib3 lu2#-{d}en-lil2-la2 
@reverse 
$ blank space 
@seal 1 
1. lu2-{d}en-lil2-la2 
2. dub-sar 
3. dumu u3-ma-ni
```

### Tentative translation
```
Obv. 1. 3 workers (guruš) for 7 days,
2. (at/for) the wooden "tongue" ({ĝeš}eme) of the boatmen (ma2-lah5)(?);
3. Month: <Ezem>-Šulgi (Umma month 10).
4. Sealed document of Lu-Enlila.
Rev. (blank space)
Seal: Lu-Enlila, scribe, son of Umani.
```

### Notes / uncertain words
Parallel source: none. ORACC returned no lemmatization for this tablet (refs/oracc_P469736.html is empty of lemmas). Editions not consulted. **Designation discrepancy:** the CDLI metadata designation is 'Nisaba 34, 0571', but the ATF header line reads '&P469736 = BPOA 19, 0458', and CDLI lists the publications 'YRBC 571 (primary)' and 'Mayr, PhD diss (history)'. I keep the CDLI designation and record the ATF header as given. Museum no. RBC 00621 (J. Rosen Collection, Yale).

Number: 3(diš) guruš u4 7(diš)-še3 = '3 workers for 7 days' = 21 worker-days (High).

'{gesz}eme ma2-lah5': ePSD2 eme [TONGUE] 'tongue; language; blade' (wr. also ŋeš eme) and eme [~PLOW] 'plow-share' (wr. ŋeš eme); malah 'sailor' (wr. ma2-lah5, also ŋeš ma2-lah5). Neither eme sense fits a boat context clearly. Possible readings: a wooden blade-shaped boat part (a rudder or oar blade?), or a reed/wood item made for the boatmen; I cannot decide (Low) [not verified]. One could also take ma2-lah5 as the workers' description ('3 boatmen workers'), but the word order guruš ... u4 7-še3 / ĝeš-eme ma2-lah5 makes it more likely a genitive phrase 'eme of the boatman' (Low).

Month: written 'iti <ezem> {d}szul-gi' with ezem omitted (CDLI emendation). Ezem-Šulgi = Umma month 10 (CDLI Ur III month table, Umma columns from Š30). CDLI date field 00.00.10.00 agrees; no year is written (High for the month).

Seal: Lu-Enlila (lu2-{d}en-lil2-la2), dub-sar, dumu u3-ma-ni (High; standard three-line seal). The photo (P469736.jpg) shows the seal rolled over the reverse with a presentation scene and the inscription panel (my observation, not collated).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: number and month checked; ĝeš-eme flagged as unidentified; designation discrepancy recorded. Confidence Medium-low because the object of the work is unclear.


## P391756 — RIME 4.04.01.03, ex. add208
- CDLI: https://cdli.earth/artifacts/391756 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/391756)
- One-line description: Early Old Babylonian clay cone with the Sîn-kāšid building inscription RIME 4.4.1.3 (ETCSRI Q002240): Sîn-kāšid, mighty man, king of Uruk, king of the Amnanum, provider of the Eanna, built his royal palace.
- Period: Early Old Babylonian (ca. 2000-1900 BC)
- Provenience: not listed
- Genre: Official or display
- Museum no.: OIM A05201 (Institute for the Study of Ancient Cultures West Asia & North Africa Museum, Chicago, Illinois, USA)
- Date (CDLI): Sin-kashid.00.00.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch8/P391756/P391756.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: History & Royal Inscriptions**
- **Confidence: High**

### Plain English
```
Sîn-kāšid, the mighty man, king of Uruk, king of the Amnanum, and provider of the Eanna, built the palace of his kingship.
```

### Transliteration (CDLI ATF)
```
&P391756 = RIME 4.04.01.03, ex. add208 
#atf: lang sux 
@object cone 
@surface a 
1. {d}suen-ga-szi-id 
2. nita kal-ga 
3. lugal unu{ki}-ga 
4. lugal am-na-nu-um 
5. u2-a e2-an-na 
6. e2-gal 
7. nam-lugal-la-ka-ni 
8. mu-du3 
$ blank space
```

### Tentative translation
```
Surface a 1. Sîn-kāšid,
2. mighty man (nita kal-ga),
3. king of Uruk,
4. king of the Amnanum,
5. provider (u2-a) of the Eanna,
6. the palace (e2-gal)
7. of his kingship
8. built.
```

### Notes / uncertain words
Parallel source: ETCSRI composite Q002240, 'Sin-kašid 03 (RIME 4.04.01.03 composite)', https://oracc.museum.upenn.edu/etcsri/Q002240 (fetched 2026-12-14 with curl -k; refs/etcsri_Q002240.html). The composite has the same 8 lines in the same order, and ETCSRI translates: 'Sin-kašid, the powerful man, king of Unug, king of Amnanum, provider of the E-ana, built his royal palace.' My English follows the Sumerian line by line and says nothing the Sumerian does not (High). This is not an ETCSL parallel (ETCSL does not cover royal building inscriptions of this kind); ETCSRI is the standard online edition for royal inscriptions (methodology.md G).

Exemplar: ETCSRI's exemplar list for Q002240 includes 36 'add' exemplars (add078 ... add391), but **ex. add208 (this cone) is not among them** (checked in refs/etcsri_Q002240_full.html). So the identification with RIME 4.4.1.3 rests on CDLI's designation and the identical wording, not on an ETCSRI listing (High for the identification). RIME 4 (Frayne 1990) itself was not consulted. CDLI lists no publication and no provenience; ETCSRI places the composite at Uruk [as in batch 4, P342785].

Spelling: CDLI '{d}suen-ga-szi-id' vs ETCSRI '{d}suen-ka3-ši-id', and 'kal-ga' vs 'kalag-ga', are the same signs (GA = ka3; KAL = kalag), not variants (reviews/batch4.md on P342785, the sister inscription RIME 4.4.1.4).

'u2-a' = 'provider': lexicon.md and reviews/batch4.md (Attinger 2023 'pourvoyeur'; ETCSRI/RIME). **Scholarly disagreement (u2-a):** (a) noun 'provider', lit. 'food (and) water' (Attinger 2023; ETCSRI/RIME 4); (b) a headless genitive 'the one of the plant/food' (G. Selz, ASJ 17, 1995; AOAT 253, 1998, as cited by Attinger). Our choice: 'provider', as in batch 4.

Grammar: e2-gal nam-lugal-la-ka-ni = e2-gal nam-lugal-ak-ani 'palace of his kingship' (genitive -ak hidden in -ka-, checked per grammar.md G4); mu-du3 = 'he built' (ventive mu- not forced into the English; grammar.md G2). Unlike RIME 4.4.1.4 (P342785, batch 4), this text has no 'when he built the Eanna' clause; Sin-kašid 02 (Q002239) is the same without u2-a e2-an-na.

Object: CDLI artifact type 'cone'; genre 'Official or display' (comment 'witness'); museum no. OIM A05201 (ISAC Museum, Chicago). Sîn-kāšid of Uruk is dated to the 19th century BC in conventional (Middle) chronology [ref, not verified this session]; CDLI's period is Early Old Babylonian (ca. 2000-1900 BC) and its date field is Sin-kashid.00.00.00.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: compared line by line with ETCSRI Q002240; exemplar listing checked (not listed); spelling differences explained; u2-a disagreement carried over from the batch 4 review. Confidence High.


## P210130 — BPOA 06, 0060
- CDLI: https://cdli.earth/artifacts/210130 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/210130)
- One-line description: Ur III Girsu expenditure: 6 sila of oil with which hedab-workers, UN-IL2 menials and the young amar-ku5 were anointed on the 'sitting day(s)'(?), via Ahua, in the sheep house; month Ezem-Baba, year 'Šašrum was destroyed' (Šulgi 42 or Amar-Suen 6).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: YBC 13464 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): Amar-Suen.06.08.00 ?
- Publications: BPOA 6 60 (primary)
- Images: /workspace/sumerian-tablets/batch8/P210130/P210130.jpg, /workspace/sumerian-tablets/batch8/P210130/P210130_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Accounts & Inventories**
- **Confidence: Medium-low**

### Plain English
```
Six sila of oil were used to anoint hedab workers, menial workers, and the young amar-ku, perhaps castrates or a group of dependants, on the sitting days, perhaps rest days. It went via Ahua, in the sheep house, and was expended. The month is Ezem-Baba, the eighth month at Girsu. The year is the one in which Šašrum was destroyed, the 42nd year of King Šulgi or a short form of the 6th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P210130 = BPOA 6, 0060 
#atf: lang sux 
@tablet 
@obverse 
1. 6(disz) sila3 i3 
2. he2-dab5 ug3-IL2 u3 amar-ku5 tur-tur 
3. u4-tusz-a-ke4 ba-ab-szesz4 
@reverse 
1. giri3 a-hu-a 
2. sza3 e2 [udu] 
3. zi-ga 
4. iti ezem-{d}ba-ba6 
5. mu sza-asz-ru-um{ki} ba-hul
```

### Tentative translation
```
Obv. 1. 6 sila of oil (i3):
2. the hedab-workers (he2-dab5), the UN-IL2 menials, and the young amar-ku5 (castrates?/a group of dependants?)
3. were anointed (with it) (ba-ab-šeš4) on the day(s) of "sitting" (u4 tuš-a-ke4) (= rest days?).
Rev. 1. Via Ahua,
2. in the [sheep] house (e2 [udu]);
3. expended (zi-ga).
4. Month: Ezem-Baba (Girsu month 8).
5. Year: "Šašrum was destroyed" (= Šulgi 42, or a short form of Amar-Suen 6; see note).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P210130/html, fetched 2026-12-14 with curl -k; refs/oracc_P210130.html). Edition BPOA 6 60 was not consulted. CDLI comment (Englund, 2010-05-14): 'u4-KU-a-ke4 ba-ab-szesz4', i.e. the sign read tusz is KU.

Glosses follow the ORACC lemmatization: sila3, i3 'oil, butter', hedab (he2-dab5) 'a worker', UN.IL2 (ug3-IL2) 'a menial', u3 'and', tur 'small' (tur-tur, plural/reduplicated), tuš 'to sit (down)', šeš4 'to anoint' (ba-ab-šeš4), ŋiri3 'via', e2 udu 'sheep house', zi-ga 'expenditure'.

**Scholarly disagreement (amar-ku5).** ORACC lemmatizes amar-ku5 as a personal name (Amar.ku5). ePSD2 has amarkud 'castrated (animals, men)', written amar-kud and amar-kux(DU). Since it stands in a list of worker groups with plural tur-tur 'small ones', I take it as a group term, 'the young amar-ku5' (castrates? or another class of dependants), not a single person (Medium-low). The precise status of this group is [not verified].

'u4 tuš-a-ke4': ORACC parses tuš 'sit' + nominalizer -a + genitive -ak + -e. Literally 'at (the time) of sitting'. I suggest 'on the rest days / when they were idle' (Low) [not verified]; it could also refer to a ceremonial 'sitting' (e.g. a seated ceremony). The sign is KU (Englund), which can be read tuš or dur2.

Metrology: 6 sila of oil ≈ 6 litres (reader's aid; metrology.md). No total.

Place: 'sza3 e2 [udu]': 'udu' is restored by CDLI (Medium).

Month: Ezem-Baba = Girsu month 8 (CDLI Ur III month table, Girsu column; same in Girsu before and after Š12). CDLI date field Amar-Suen.06.08.00 '?' agrees on the month (High).

**Scholarly disagreement (year).** 'mu sza-asz-ru-um{ki} ba-hul' matches (a) Šulgi 42, short form of 42b 'mu lugal-e ša-aš-ru-um{ki} mu-hul' (year-names.md lists 'mu sza-asz-ru{ki} ba-hul' as Šulgi 42; CDLI wiki year_names_shulgi), and (b) a shortened Amar-Suen 6b 'mu {d}amar-{d}suen lugal-e ša-aš-ru-um{ki} a-ra2 2(diš)-kam u3 šu-ru-ud-hu-um{ki} mu-hul' without 'a-ra2 2-kam' (CDLI wiki amar-suen_year-names). CDLI's date field chooses AS 6 with a question mark. The wording itself fits Š 42 better (no 'second time'), but prosopography (Ahua) would decide; I have not checked it. Our choice: Šulgi 42 (MC ≈ 2051 BC) or Amar-Suen 6 (MC ≈ 2039 BC), undecided (Medium-low).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: year short form flagged as ambiguous with both wiki entries; ORACC's personal-name lemma for amar-ku5 questioned via ePSD2; month checked. Confidence Medium-low.


## P120003 — MVN 18, 642
- CDLI: https://cdli.earth/artifacts/120003 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/120003)
- One-line description: Broken Ur III Girsu receipt: 2 gur [...] of barley(?) [...] for [...], from Ur-Eninnu, received by Dada; reverse lost.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: MM 0939 (Montserrat Museum, Barcelona, Spain)
- Dimensions: 37.0 x 33.0 x 14.0 mm (H x W x T)
- Date (CDLI): --.--.--.--
- Publications: MVN 18 642 (primary); AuOr. Suppl. 11 642 (history)
- Images: /workspace/sumerian-tablets/batch8/P120003/P120003.jpg, /workspace/sumerian-tablets/batch8/P120003/P120003_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261219)
- **Category: Receipts & Transactions**
- **Confidence: Low**

### Plain English
```
Most of this receipt is broken. Dada received from Ur-Eninnu 2 gur of something, perhaps barley, and another line of barley whose purpose is broken. The back is lost.
```

### Transliteration (CDLI ATF)
```
&P120003 = MVN 18, 642 
#atf: lang sux 
@tablet 
@obverse 
1. 2(asz) [x x gur] 
2. sze x-[...] gi [...]-na-sze3 
3. ki ur-e2-ninnu-ta 
4. da-da 
5. szu ba-ti 
@reverse 
1. [...] x-x 
$ rest broken
```

### Tentative translation
```
Obv. 1. 2 [... gur] (of barley?),
2. barley (še) x [...] gi [...] for/to [...]-na (-na-še3);
3. from Ur-Eninnu
4. Dada
5. received.
Rev. 1. [...] x-x
(rest broken)
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P120003/html, fetched 2026-12-14 with curl -k; refs/oracc_P120003.html). Editions MVN 18 642 and AuOr Suppl. 11 642 were not consulted. Museum no. MM 0939 (Montserrat Museum, Barcelona, per CDLI).

Glosses: gur (capacity unit), še 'barley', ki ... -ta 'from', šu ... teŋ 'to receive' (ORACC). ORACC lemmatizes '[...]-na-sze3' as an unknown divine name 'X.na' + terminative, and 'gi' as 'reed'; with the breaks I do not follow either into the English (Low).

Numbers: '2(asz) [x x gur]': 2(aš) is the counting form used for gur, so '2 gur' is likely, but the following signs are lost (Medium for '2', unknown for the rest). In Ur III, 1 gur = 300 sila (Girsu/Ur III standard; metrology.md).

Photo (P120003.jpg): the top of the obverse is damaged and dark; four lines are visible below; the reverse is almost completely effaced (my observation, not collated). No date survives (CDLI date field '--.--.--.--'). Persons: Ur-Eninnu (ur-e2-ninnu) and Dada (da-da); the Eninnu is Ningirsu's temple at Girsu, which fits the provenience.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: breaks respected, no restorations beyond CDLI's; ORACC lemmas for the broken line not used. Confidence Low (fragmentary).


## P304084 — Nisaba 27, 161
- CDLI: https://cdli.earth/artifacts/304084 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/304084)
- One-line description: Ur III Umma messenger-type ration list: beer, bread, garlic, oil and potash (for washing) issued to 16 named men, 9 at the higher rate (5 sila beer, 3 sila bread) and 7 at the lower (3 sila beer, 2 sila bread); totals; day 18, month Dal (Umma 5), year after 'the boat Ibex of the Abzu was caulked' (Šu-Suen 3).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NCBT 02047 (Newell Collections of Babylonian Tablets, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 32.0 x 29.0 x 13.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.03.05.18
- Publications: Nisaba 27 161 (primary); Yale Messenger 139 (history)
- Images: /workspace/sumerian-tablets/batch9/P304084/P304084.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Accounts & Inventories**
- **Confidence: Medium-High**

### Plain English
```
On day 18, beer, bread, garlic, oil, and potash for washing were issued to 16 men. Nine men, including Ur-gipar, Šara-rabi, Lugal-sa-izu, Ti-emahta, Lu-balasaga, Abba, Ur-NE-BI, Šu-Ninšubur, and Dada, got the higher rate, 5 sila of beer and 3 sila of bread. Seven men, Puzur-Mama, Šeš-kalla, U-bar, Iddin-Dagan, Imtidam, Adda, and Lu-šalim, got the lower rate, 3 sila of beer and 2 sila of bread. Everyone got 5 shekels of garlic, 3 shekels of oil, and 2 shekels of potash. The totals are 1 barig 6 sila of beer, 4 ban 1 sila of bread, 1 and 1/3 sila of garlic, 2/3 sila 8 shekels of oil, and 1/3 sila of potash plus a broken number of shekels. The month is Dal, the fifth month at Umma. The year is the year after the boat Ibex of the Abzu was caulked, the 3rd year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P304084 = Nisaba 27, 161 
#atf: lang sux 
@tablet 
@obverse 
1. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
2. ur-ge6-par3 
3. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
4. {d}szara2-ra-bi2 
5. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
6. lugal-sa6-i3-zu 
7. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
8. ti-e2-mah-ta 
9. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
10. lu2-bala-sa6-ga 
11. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
12. ab-ba 
13. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
14. ur-NE-BI 
15. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
16. szu-{d}nin-szubur 
17. 5(disz) sila3 kasz 3(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
18. da-da 
@reverse 
1. 3(disz) sila3 kasz 2(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
2. puzur4-ma-ma 
3. 3(disz) sila3 kasz 2(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
4. szesz-kal-la 
5. 3(disz) sila3 kasz 2(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
6. u-bar 
7. 3(disz) sila3 kasz 2(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
8. i-di3-da-ga-an 
9. 3(disz) sila3 kasz 2(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
10. im-ti-dam 
11. 3(disz) sila3 kasz 2(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
12. ad-da 
13. 3(disz) sila3 kasz 2(disz) sila3 ninda 5(disz) gin2 szum2 3(disz) gin2 i3 2(disz) gin2 naga 
14. lu2-sza-lim 
15. szunigin 1(barig) 6(disz) sila3 kasz szunigin 4(ban2) 1(disz) sila3 ninda 
16. szunigin 1(disz) 1/3(disz) sila3 szum2 szunigin 2/3(disz) sila3 8(disz) gin2 i3 
17. szunigin 1/3(disz) sila3 [2(disz)] gin2 naga 
@left 
1. u4 1(u) 8(disz)-kam 
# some text moved to next line 
2. iti dal 
# some text moved to next line 
3. mu us2-sa ma2-dara3-abzu {d}en-ki ba-ab-du8
```

### Tentative translation
```
Obv. 1. 5 sila of beer, 3 sila of bread, 5 shekels of garlic, 3 shekels of oil, 2 shekels of potash (soap):
2. Ur-gipar;
3-4. the same: Šara-rabi;
5-6. the same: Lugal-sa-izu;
7-8. the same: Ti-emahta;
9-10. the same: Lu-balasaga;
11-12. the same: Abba;
13-14. the same: Ur-NE-BI;
15-16. the same: Šu-Ninšubur;
17-18. the same: Dada.
Rev. 1. 3 sila of beer, 2 sila of bread, 5 shekels of garlic, 3 shekels of oil, 2 shekels of potash:
2. Puzur-Mama;
3-4. the same: Šeš-kalla;
5-6. the same: U-bar;
7-8. the same: Iddin-Dagan;
9-10. the same: Imtidam;
11-12. the same: Adda;
13-14. the same: Lu-šalim.
15. Total: 1 barig 6 sila of beer; total: 4 ban 1 sila of bread;
16. total: 1⅓ sila of garlic; total: ⅔ sila 8 shekels of oil;
17. total: ⅓ sila [2?] shekels of potash.
Left edge 1. Day 18,
2. month Dal (Umma month 5),
3. year after "the boat 'Ibex of the Abzu' of Enki was caulked" (= Šu-Suen 3).
```
("the same" stands for the full repeated ration line, which the tablet writes out each time.)

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P304084/html, fetched 2026-12-14 with curl -k; refs/oracc_P304084.html). The edition Nisaba 27, 161 and the earlier citation 'Yale Messenger 139' were not consulted. CDLI genre comment: 'messenger text'.

Glosses (ORACC/ePSD2): kaš 'beer', ninda 'bread', šum 'garlic', i3 'oil, butter', naŋa 'potash, soap' (ePSD2 naŋa [POTASH], 15,983 attestations), giŋ 'shekel'. In ration lists garlic, oil and potash are measured in capacity shekels (1 gin2 = 1/60 sila; metrology.md), not weight (High).

Arithmetic (Ur III Umma capacity, ban2 = 10 sila, barig = 60 sila; metrology.md):
- Beer: 9 × 5 + 7 × 3 = 66 sila = 1 barig 6 sila ✓.
- Bread: 9 × 3 + 7 × 2 = 41 sila = 4 ban2 1 sila ✓.
- Garlic: 16 × 5 = 80 gin2 = 1⅓ sila ✓.
- Oil: 16 × 3 = 48 gin2 = ⅔ sila (40) + 8 gin2 ✓.
- Potash: 16 × 2 = 32 gin2 = ⅓ sila (20) + **12** gin2. CDLI restores '[2(disz)] gin2', which would give 22 gin2 and not match. Either the break held 1(u) 2(disz) (12) or the scribe made an error. I translate '[2?]' and flag this (the photo was checked at the end of rev. but the break was not resolved) [not verified].
All 16 recipients get the same garlic, oil and potash; only beer and bread differ by rank (two ration levels).

Personal names follow ORACC normalizations where given (Ur-gipar, Šara-rabi, Lugal-sa-izu, Ti-emah(ta), Lu-balasaga). 'ti-e2-mah-ta' could be a name Ti-emahta or 'Ti-emah, from (-ta)'; ORACC lemmatizes Ti.e₂.mah + -ta. Since the other entries have no -ta, the -ta may be part of the name (Low). 'ur-NE-BI' is left in signs (reading uncertain). Iddin-Dagan, Imtidam, Puzur-Mama and Lu-šalim are Akkadian names [readings as CDLI].

These are travel provisions of the 'messenger text' type: one-day rations for people passing through, without a stated destination or purpose (formulae.md has no messenger-text entry yet; typology after CDLI's genre comment) (Medium).

Month: Dal is month 5 of the Umma calendar (CDLI Ur III month table). CDLI date field Šū-Suen.03.05.18 agrees (High).

Year: 'mu us2-sa ma2-dara3-abzu {d}en-ki ba-ab-du8' = Šu-Suen 3a without the final ba-dim2 (CDLI wiki year_names_shu-suen; year-names.md note on ŠS 2/3). Šu-Suen 3 (MC ≈ 2033 BC) (High).

Category: a list of issued provisions, so 'Accounts & Inventories' (as batch 8's Girsu beer-and-bread account); 'Receipts & Transactions' would also be defensible.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: all five totals recomputed (four agree; potash total conflicts with CDLI's restoration and is flagged); month and year checked against the month table and wiki; ORACC lemmas used as hints.


## P370890 — U 15028
- CDLI: https://cdli.earth/artifacts/370890 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/370890)
- One-line description: Broken undated Ur III list of personnel from Ur: a miller (Lu-Utu) 'not taken', under the foreman Amu; on the reverse, granary attendants, the scribe Lu-karzida, and workers of 'the wall' (bad3) in the city.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Ur (mod. Tell Muqayyar)
- Genre: Administrative
- Museum no.: BM — (British Museum, London, UK)
- Date (CDLI): --.00.00.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch9/P370890/P370890.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Labor Records**
- **Confidence: Low**

### Plain English
```
This undated list is badly broken. Lu-Utu the miller was not taken, under the foreman Amu, and a few other names are broken. On the back, after a broken beginning, there are attendants of the granary, the scribe Lu-karzida, a young scribe and two young men, and workers of the wall in the city.
```

### Transliteration (CDLI ATF)
```
&P370890 = U. 15028 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) lu2-{d}utu 
2. kikken2 NIG2 NE nu-dab5 
3. ugula a-mu 
4. [x]-x-ra la-gi-ip 
5. [...]-{d}dumu-zi-da 
6. [...] x [...] 
$ rest broken 
@reverse 
$ beginning broken 
1'. [...]-x 
2'. [...]-{d}nanna# 
3'. [giri3-se3]-ga# guru7-me 
4'. [x] lu2#-kar-zi-da dub-sar 
5'. 1(disz) gurusz dub-sar 2(disz) gurusz 
6'. erin2 bad3 sza3-iri x-[...]
```

### Tentative translation
```
Obv. 1. 1 (man): Lu-Utu,
2. miller, (for?) NIG2.NE, not taken (in charge? / not seized?);
3. foreman: Amu.
4. [...]-x-ra, Laqip;
5. [...]-Dumuzida;
6. [...] x [...]
(rest broken)
Rev. (beginning broken)
1'. [...]-x
2'. [...]-Nanna;
3'. they are [attendants] of the granary (guru7).
4'. [x] Lu-karzida, the scribe;
5'. 1 young man, scribe; 2 young men;
6'. workers (erin2) of the wall (bad3), in the city x-[...].
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P370890/html, fetched 2026-12-14 with curl -k; refs/oracc_P370890.html). CDLI lists no publication; the 'U.' number indicates a Woolley Ur excavation number, and the museum is given only as 'BM —' (British Museum, no museum number). No date survives.

Glosses (ORACC): kinkin 'miller' (kikken2), dab 'to seize, take, hold' (nu-dab5 'not taken'), ugula 'foreman', ŋirsiga 'an attendant' (restored [giri3-se3]-ga by CDLI), guru7 'grain store' (with -me 'they are'), dubsar 'scribe', ŋuruš 'able-bodied male worker', erin2 'people, workers', bad3 'wall, fortification', šag4 iri 'in the city'.

'NIG2 NE' (obv. 2) is not lemmatized by ORACC and is left in signs. It could be a noun qualifying the miller's work, but I have no reading (Low). 'nu-dab5' in labour lists often marks a person 'not taken in charge' / not counted (absent or not assigned); the exact sense here is unclear (Low) [not verified].

Lines 4'-6' look like a final section with a scribe, a 'young man (ŋuruš) scribe', two more workers, and 'erin2 bad3' (people/workers of the fortification); 'sza3-iri x-[...]' may be 'in the inner city' (šag4-iri) followed by a broken word, or 'in the city of ...' (Low).

'[giri3-se3]-ga' is CDLI's restoration; ŋirsiga = attendant/household staff. 'guru7-me' = 'they are (of) the granary' (Medium for the words, Low for the restoration).

Category: a list of personnel with assignments, foreman and status notes → Labor Records (Medium for the category, Low for the content).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: ATF kept verbatim; restorations marked as CDLI's; no numbers to total; no date. Most of the tablet is lost, so confidence stays Low.


## P142149 — YOS 04, 085
- CDLI: https://cdli.earth/artifacts/142149 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/142149)
- One-line description: Ur III Umma labour note: 12 women (30-sila ration class) on day 1, and 15 fullers plus 12 women on day 2, stacking sheaves (zar3 tab-ba) on the Lamah field; foreman Lugal-niĝlagare; month Še-sag-ku (Umma 1), year 'Nanna' (Šulgi 36); seal of Lugal-emahe, scribe.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 01037 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): Šulgi.36.01.00
- Publications: YOS 4 85 (primary)
- Images: /workspace/sumerian-tablets/batch9/P142149/P142149.jpg, /workspace/sumerian-tablets/batch9/P142149/P142149_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Labor Records**
- **Confidence: Medium-High**

### Plain English
```
On the Lamah field, sheaves were stacked. On day 1 there were 12 women of the 30-sila ration class. On day 2 there were 15 fullers and 12 women of the same class. The foreman was Lugal-niĝlagare. The month is Še-sag-ku, the first month at Umma. The year is a short form of the 36th year of King Šulgi. The seal names Lugal-emahe, scribe, son of perhaps Lugal-kugani.
```

### Transliteration (CDLI ATF)
```
&P142149 = YOS 04, 085 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) 2(disz) geme2 3(ban2)-ta 
2. u4 1(disz)-kam 
3. 1(u) 5(disz) gurusz lu2 azlag2 
4. 1(u) 2(disz) geme2 3(ban2)-ta 
5. u4 2(disz)-kam 
6. zar3 tab-ba 
@reverse 
1. a-sza3 la2-mah 
2. ugula lugal-nig2-lagar-e 
3. iti sze-sag11-ku5 
$ 1 line blank 
4. mu {d}nanna 
@seal 1 
1. lugal-e2-mah#-[e] 
2. dub-sar 
3. dumu lugal-ku3-ga-ni?
```

### Tentative translation
```
Obv. 1. 12 female workers, (ration class) 30 sila each,
2. 1st day;
3. 15 men, fullers;
4. 12 female workers, 30 sila each,
5. 2nd day:
6. (for) stacking sheaves (zar3 tab-ba),
Rev. 1. (on the) field Lamah;
2. foreman: Lugal-niĝlagare.
3. Month: Še-sag-ku (Umma month 1).
4. Year: "Nanna ..." (= Šulgi 36, short form).
Seal: Lugal-emahe, scribe, son of Lugal-kugani(?).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P142149/html, fetched 2026-12-14 with curl -k; refs/oracc_P142149.html). Edition YOS 4, 85 not consulted.

Glosses (ORACC/ePSD2): geme2 'female worker', ŋuruš 'male worker', azlag2 (with lu2) 'fuller', zar3 'sheaf (of barley), stack of sheaves', tab 'to double' (ORACC: tab-ba = tab + -a, nominalized), a-šag4 'field', ugula 'foreman'. 'zar3 tab-ba' is taken as 'piling/stacking (lit. doubling up) sheaves', a harvest task, which suits month 1 (Še-sag-ku = 'barley harvest') (Medium) [the idiom not verified in ePSD2 this session].

'3(ban2)-ta' = 30 sila each. In Ur III Umma labour notes this is usually the worker's monthly ration/wage class (women typically 30 sila) rather than a daily payment (Medium) [not verified for this tablet]. The fullers have no ration class written; why fullers are put to field work is not stated.

Worker-days: day 1 = 12 women; day 2 = 15 men + 12 women; total 12 + 27 = 39 worker-days (my count; the tablet gives no total).

Field: 'a-sza3 la2-mah' — ORACC treats la2-mah as a name (Lamah field) (Medium).

Year: 'mu {d}nanna' is a short form. CDLI dates the tablet Šulgi 36 (Š36.01). The Šulgi 36 names begin 'mu {d}nanna ...' (36b 'Nanna of Gaeš was brought into his temple'; 36f, Umma form, 'Nanna of Karzida was for the second time brought into his temple'), CDLI wiki year_names_shulgi. Other years also begin with {d}nanna (e.g. Šulgi 9b, 'Nanna of Karzida was brought into his temple'), so the short form is ambiguous; I follow CDLI's Š36 (Medium). Š36 = MC ≈ 2057 BC (Ur III 2110–2003 MC, Sallaberger & Schrakamp 2015; with Ur-Namma 18 years, Šulgi = 2092–2045, so year 36 ≈ 2057) [year arithmetic mine].

Month: Še-sag-ku (še-sag11-ku5) = Umma month 1 (CDLI Ur III month table) (High).

Seal: 'lugal-ku3-ga-ni?' has CDLI's query; 'Lugal-emah-e' (ORACC Lugalemahe) (Medium).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: numbers checked for place value (1(u) 2(disz) = 12; 3(ban2) = 30 sila); short year name flagged as ambiguous; ORACC lemmas used as hints.


## P211858 — Hermitage 3, 394
- CDLI: https://cdli.earth/artifacts/211858 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/211858)
- One-line description: Ur III Puzriš-Dagan (Drehem) expenditure in Nippur: 1 suckling fat-tailed sheep for Ninlil-zimu (commissioner Puzur-Eštar the barber) and 2 grain-fed sheep for Haršitum(?) when the king came from Ur (commissioner Babati), day 20, from Aba-Enlilgin; via Lu-Ninšubur the scribe and Nur-Suen the šatam; month Ezem-mah (Drehem 10), Šu-Suen 8.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: Erm 14445 (State Hermitage Museum, St. Petersburg, Russian Federation)
- Date (CDLI): Šū-Suen.08.10.20
- Publications: Hermitage 3 394 (primary)
- Images: /workspace/sumerian-tablets/batch9/P211858/P211858.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
In Nippur, 1 suckling fat-tailed sheep for Ninlil-zimu, with the barber Puzur-Eštar as commissioner, and 2 grain-fed sheep for perhaps Haršitum when the king came from Ur, perhaps as a supplement, with Babati as commissioner, were disbursed from Aba-Enlilgin on the 20th day. They went via the scribe Lu-Ninšubur and the auditor Nur-Suen. The month is Ezem-mah, the tenth month at Drehem. The year is the one in which King Šu-Suen fashioned the great barge for Enlil and Ninlil, his 8th year. The edge says 3 animals.
```

### Transliteration (CDLI ATF)
```
&P211858 = Hermitage 3, 394 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) gukkal ga 
2. {d}nin-lil2-zi-mu 
3. puzur4-esz18-dar szu-i maszkim 
4. 2(disz) udu niga ha-ar-szi-tum lugal uri5{ki}-ta du-ni nig2 dah-hu-a 
5. ba-ba-ti maszkim 
6. u4 2(u)-kam 
7. ki a-ba-{d}en-lil2-gin7-ta 
8. ba-zi 
@reverse 
1. sza3 nibru{ki} 
2. giri3 lu2-{d}nin-szubur dub-sar 
3. u3 nu-ur2-{d}suen sza3-tam 
4. iti ezem-mah 
5. mu {d}szu-{d}suen lugal uri5{ki}-ma-ke4 ma2-gur8 mah {d}en-lil2 {d}nin-lil2-ra mu-ne-dim2 
@left 
1. 3(disz)
```

### Tentative translation
```
Obv. 1. 1 suckling fat-tailed sheep (gukkal ga)
2. (for) Ninlil-zimu;
3. Puzur-Eštar, the barber, (was) the commissioner (maškim).
4. 2 grain-fed sheep (for) Haršitum(?), when the king came from Ur, (as) a supplement(?) (nig2 dah-hu-a);
5. Babati (was) the commissioner.
6. 20th day.
7. From Aba-Enlilgin
8. disbursed (ba-zi).
Rev. 1. In Nippur.
2. Via Lu-Ninšubur, the scribe,
3. and Nur-Suen, the šatam (auditor).
4. Month: Ezem-mah (Drehem month 10).
5. Year: "Šu-Suen, king of Ur, fashioned the great barge for Enlil and Ninlil" (= Šu-Suen 8).
Left edge 1. 3 (animals).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P211858/html, fetched 2026-12-14 with curl -k; refs/oracc_P211858.html). Edition Hermitage 3, 394 not consulted.

Glosses (ORACC): gukkal 'fat-tailed sheep', ga 'milk' (in Drehem animal texts 'ga' marks a suckling/unweaned animal; my reading, Medium [not verified in ePSD2 this session]), šuʾi 'barber', maškim 'commissioner/bailiff' (an official responsible for the transfer), udu niga 'grain-fattened sheep', zig 'to rise' (ba-zi = 'disbursed', formulae.md), ŋiri 'via', šatam 'government auditor, an administrative official'.

Line 4 is the hard line. ORACC lemmatizes 'ha-ar-szi-tum' as a divine name (DN Haršitum), 'du-ni' as du 'to go' + -a + -ani ('his going/coming'), and 'nig2 dah-hu-a' as niŋ + tahhum 'replacement' + genitive. I take 'lugal uri5{ki}-ta du-ni' as 'when the king came from Ur' (Medium) and 'nig2 dah-hu-a' as 'additional/supplementary item' (from dah/tah 'to add'); ORACC's 'replacement' is the alternative (Low either way) [not verified]. Whether Haršitum is a goddess or a person is unresolved; I keep ORACC's DN reading with '(?)' (Low).

Ninlil-zimu (ORACC PN Ninlilziŋu): the recipient of the suckling sheep. Persons with this name are attested at Drehem but I have not identified this one [not verified].

Total: 1 + 2 = 3 animals = left edge '3(disz)' ✓ (High).

Month: Ezem-mah = Drehem month 10 (CDLI Ur III month table) (High). Year: 'mu {d}szu-{d}suen lugal uri5{ki}-ma-ke4 ma2-gur8 mah {d}en-lil2 {d}nin-lil2-ra mu-ne-dim2' = Šu-Suen 8b in full (CDLI wiki year_names_shu-suen) (High). Šu-Suen 8 = MC ≈ 2028 BC (Šu-Suen 2035–2027 MC). CDLI date field Šū-Suen.08.10.20 agrees.

Place: issued 'in Nippur' (šag4 nibru{ki}); CDLI files the tablet under Puzriš-Dagan (archive attribution), as often with royal disbursements made in Nippur.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: total checked; full year name quoted; month numbered from the month table; line 4 marked Low with ORACC's alternative.


## P250692 — CUSAS 35, 465
- CDLI: https://cdli.earth/artifacts/250692 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/250692)
- One-line description: Short Old Akkadian note from Umma (CDLI genre: Legal) on the status of two men: Gala is 'the king's servant', Lugal-bad son of E'e is 'a citizen' (dumu-gi7); foreman Ur-Nagar; the guzala official 'will set (it) straight(?) and add'; '5 [months]'.
- Period: Old Akkadian (ca. 2340-2200 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Legal
- Museum no.: MS 1952/18 (Schøyen Collection, Oslo, Norway)
- Dimensions: 44.0 x 39.0 x None mm (H x W x T)
- Date (CDLI): not listed
- Publications: CUSAS 35 465 (primary)
- Images: /workspace/sumerian-tablets/batch9/P250692/P250692.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Legal Texts**
- **Confidence: Low**

### Plain English
```
A short note on two men. Gala, or perhaps one lamentation priest, is the king’s servant. Lugal-bad, son of E'e, is a citizen, a free man. The foreman is Ur-Nagar. The chair-bearer will set the matter straight, that verb uncertain, and will add him or them. Then 5 months, the word months broken.
```

### Transliteration (CDLI ATF)
```
&P250692 = CUSAS 35, 465 
#atf: lang sux 
@tablet 
@obverse 
1. 1(asz@c) gala 
2. ARAD2 lugal-kam 
3. 1(asz@c) lugal-bad3# 
4. dumu e2-e 
5. dumu-gi7-am3 
6. ugula ur-{d}nagar 
@reverse 
1. gu-za-la2 
2. im-si-sa2-e 
3. ba-dah-e 
$ blank space 
4. 5(disz@t) [iti]
```

### Tentative translation
```
Obv. 1. 1 (man): Gala (or: 1 lamentation-priest, gala),
2. he is a servant of the king;
3. 1 (man): Lugal-bad,
4. son of E'e,
5. he is a citizen (free man, dumu-gi7).
6. Foreman: Ur-Nagar.
Rev. 1. The guzala official
2. will put (it) in order (im-si-sa2-e)
3. (and) will add (him/them) (ba-dah-e).
4. 5 [months].
```

### Notes / uncertain words
Parallel source: ORACC Old Akkadian lemmatization (oracc.museum.upenn.edu/epsd2/admin/oakk/P250692/html, fetched 2026-12-14 with curl -k; refs/oracc_P250692.html). Edition CUSAS 35, 465 (Sargonic texts in the Schøyen Collection) not consulted. CDLI: Old Akkadian, Umma, genre 'Legal'; no date.

Counting: '1(asz@c)' is the curved (Sargonic) 'one' used to count persons (High that each entry is one man).

Line 1: ORACC lemmatizes 'gala' as a personal name (PN Gala). It could also be the profession gala 'lamentation priest' with no name given. Because line 3 gives a name (Lugal-bad) in the same slot, I follow ORACC's PN reading (Medium).

Line 2: 'ARAD2 lugal-kam' = arad 'servant/slave' + lugal 'king' + genitive -ak + copula -am: 'he is (a) servant of the king'. ORACC lemmatizes ARAD2 here as a PN (Arad); I read it as the noun, since 'X lugal-k-am' ('it is X of the king') is a normal predicate (Medium) [not verified].

Line 5: 'dumu-gi7-am3' = dumugir 'citizen' (ePSD2, written dumu-gir15/dumu-gi7; 185 attestations) + copula: 'he is a citizen'. The contrast 'servant of the king' vs. 'citizen (free man)' suggests the note records a status decision or declaration, which explains CDLI's 'Legal' genre (Medium for the contrast, Low for the legal context) [not verified].

Rev. 1-3: guzala (gu-za-la2) 'an official' (ePSD2; literally a chair-bearer, an office in Sargonic/Ur III administration). 'im-si-sa2-e': ORACC splits 'im' (clay) + 'si-sa2-e' (adjective sisa 'fair, correct'). I take it instead as one finite verb, i3-n-si-sa2-e 'he will put in order / set straight' (marû, -e), parallel to the next line (Low; my parse) [not verified]. 'ba-dah-e' = tah 'to add', marû ('he will add'); ORACC agrees on tah (Medium). What is added (the two men to a work group? a sum?) is not said.

Rev. 4: '5(disz@t) [iti]' — CDLI restores 'month'. '5 months' may be a period of service or a time limit (Low).

Category: Legal Texts, following CDLI's genre and the status statements; it could also be a short administrative personnel note ('Labor Records'). Confidence Low overall.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: ED/Sargonic person and tense are not always written (G-table §6), so 'will put in order / will add' is a reading; ORACC's two PN/noun choices and my departures from them are stated; no date, no totals.


## P101015 — AnOr 01, 024
- CDLI: https://cdli.earth/artifacts/101015 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/101015)
- One-line description: Ur III Puzriš-Dagan (Drehem) delivery: 4 grass-fed sheep and 1 lamb, a delivery (mu-DU) of Imid-Suen, taken in charge by Abilia; month Kisiki-Ninazu (Drehem 4), year after 'the wall of the land was built' (Šulgi 38).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: BNUS 160 (Bibliothèque Nationale et Universitaire de Strasbourg, Strasbourg, France)
- Date (CDLI): Šulgi.38.04.00 (us2 year)
- Publications: AnOr 1 24 (primary)
- Images: /workspace/sumerian-tablets/batch9/P101015/P101015.jpg, /workspace/sumerian-tablets/batch9/P101015/P101015_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Abilia took charge of a delivery from Imid-Suen of 4 grass-fed sheep and 1 lamb. The month is Kisiki-Ninazu, the fourth month at Drehem. The year is the year after the wall of the land was built, the 38th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P101015 = AnOr 01, 024 
#atf: lang sux 
@tablet 
@obverse 
1. 4(disz) udu u2 1(disz) sila4 
2. i-mi-{d}suen 
3. mu-kux(DU) 
4. a2-bi2-li2-a  i3-dab5 
@reverse 
1. iti ki-siki-{d}nin-a-zu 
2. mu us2-sa bad3 ma-da ba-du3
```

### Tentative translation
```
Obv. 1. 4 grass-fed sheep (udu u2), 1 lamb:
2. Imid-Suen,
3. delivery (mu-DU);
4. Abilia took charge of (them).
Rev. 1. Month: Kisiki-Ninazu (Drehem month 4).
2. Year after "the wall of the land was built" (= Šulgi 38).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P101015/html, fetched 2026-12-14 with curl -k; refs/oracc_P101015.html). Edition AnOr 1, 24 not consulted.

Glosses (ORACC): udu 'sheep', u2 'grass' (udu u2 = grass-fed, as opposed to udu niga 'grain-fed'), sila4 'lamb' (sila4, not sila3 — checked), mu-DU 'delivery', dab 'to take, hold' (i3-dab5 'took in charge', formulae.md). Formula 'N animals PN mu-DU PN2 i3-dab5' is the standard Drehem receipt (formulae.md) (High).

'a2-bi2-li2-a': ORACC lemmatizes Apili (Abili) + -a. The -a may be the ergative /-e/ written after a vowel-final name or part of the name (Abilia/Abilija); I write 'Abilia' (Medium). Imid-Suen is an Akkadian name.

The double space in 'a2-bi2-li2-a  i3-dab5' is in CDLI's ATF and is kept verbatim.

Year: 'mu us2-sa bad3 ma-da ba-du3' = Šulgi 38 (CDLI wiki year_names_shulgi: '38. mu us2-sa bad3 ma-da ba-du3') (High). Note that Šulgi 39a is 'mu us2-sa bad3 ma-da ba-du3 mu us2-sa-bi', so a dropped 'mu us2-sa-bi' cannot be ruled out in principle, but the tablet gives the Š38 wording and CDLI dates it Š38 (High). MC ≈ 2055 BC (Šulgi 2092–2045 MC). This is early for a Drehem tablet (Puzriš-Dagan was built in Š39 according to the year name 'e2 puzur4-da-gan ba-du3'); such pre-foundation texts are known [not verified for this archive].

Month: Kisiki-Ninazu = month 4 in the Drehem calendar before Šu-Suen 3 (CDLI Ur III month table; batch 8 P479369 note) (High).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: sila4 vs sila3 checked; year name checked and the Š38/Š39a ambiguity noted; month numbered from the table.


## P115799 — MVN 09, 156
- CDLI: https://cdli.earth/artifacts/115799 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/115799)
- One-line description: Broken undated Ur III Girsu register of waterway/field stretches ('sides', a2) between named canal points, each 'taken over' (i3-dab5) by a named man: Ur-Nanše son of Namhani, Lugula son of E-kiag, Lugal-mubazige, and others.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: EAH 00170 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): --.--.00.00
- Publications: MVN 9 156 (primary)
- Images: /workspace/sumerian-tablets/batch9/P115799/P115799.jpg, /workspace/sumerian-tablets/batch9/P115799/P115799_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Accounts & Inventories**
- **Confidence: Low-Medium**

### Plain English
```
This undated register, much of it broken, lists stretches of canal or field side that named men took over. From the mouth of the canal to Enki-zišagal, the Girsu side was taken by Ur-Nanše son of Namhani. The side of Alšana is broken. The side of the marsh Ambar-a-uri was taken by Lugula son of E-kiag. From the tail of the canal toward the head of a canal whose name is uncertain, the side of the field Ambar-tur is broken. From the mouth of the canal to the sea or lagoon, that same field’s side was taken by Lugal-mubazige. The side of the field E'e is broken off.
```

### Transliteration (CDLI ATF)
```
&P115799 = MVN 09, 156 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. ka i7-da-ta 
2. a2# {d}en-ki-zi-sza3-gal2-sze3 
3. a2# gir2-su{ki}-bi 
4. ur#-{d}nansze dumu nam-ha-ni i3-dab5 
5. a2# al-sza-na-bi 
6. lu2#-gi-na x-[x] 
7. x e2 x [x] 
$ rest broken 
@column 2 
$ 1 line blank 
1. a2 ambar-a-uri3-bi 
2. lu2-gu-la dumu e2-ki-ag2 i3-dab5 
3. i7 kun-ta 
4. i7 sag {gesz}erin!-du8-<a>-sze3 
5. a2 a-sza3 ambar-tur-bi x [...] 
$ rest broken 
@reverse 
@column 1 
$ beginning broken 
1'. ka i7-da#-[ta] 
2'. a-ab-ba-sze3 
3'. a2 a-sza3 ambar-tur-bi 
4'. lugal#-mu-ba-zi-ge i3-dab5 
5'. a2 a-sza3 e-e2-bi 
@column 2 
$ beginning broken 
$ blank space
```

### Tentative translation
```
Obv. col. i
1. From the mouth of the canal
2. to the side (a2) of (the canal/place) Enki-zišagal:
3. the side (belonging to) Girsu there;
4. Ur-Nanše, son of Namhani, took (it) over.
5. The side of Alšana there:
6. Lugina(?), x-[x];
7. x house x [x]
(rest broken)
col. ii
(1 line blank)
1. The side of the marsh Ambar-a-uri there:
2. Lugula, son of E-kiag, took (it) over.
3. From the tail (lower end) of the canal
4. to the head of the canal Erin-du'a(?):
5. the side of the field Ambar-tur there, x [...]
(rest broken)
Rev. col. i (beginning broken)
1'. From the mouth of the canal
2'. to the sea (lagoon, a-ab-ba):
3'. the side of the field Ambar-tur there;
4'. Lugal-mubazige took (it) over.
5'. The side of the field E'e there ...
col. ii (beginning broken; blank space)
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P115799/html, fetched 2026-12-14 with curl -k; refs/oracc_P115799.html). Edition MVN 9, 156 not consulted. CDLI gives no date.

Glosses (ORACC): kag (ka) 'mouth', id2 'canal' (ka i7-da-ta = 'from the mouth of the canal', with genitive -ak + ablative -ta per ORACC), kun 'tail' (lower end), a-ab-ba 'sea', ambar 'reed-bed, marsh', a-šag4 'field', dab 'to take' (i3-dab5 'took over / took charge', formulae.md).

'a2': ORACC lemmatizes every a2 as 'arm'. In this topographic setting I translate 'side' (bank or stretch), a well-known extended sense of a2, but the exact meaning (a bank section to be maintained? fishing or reed-cutting rights? a work assignment?) is not certain (Low) [not verified]. '-bi' ('its/there') follows each place.

Readings: 'gir2-su{ki}-bi' is lemmatized by ORACC as a settlement name 'Girsubi'; I take it as Girsu + -bi. Enki-zišagal (ORACC treats {d}en-ki-zi-sza3-gal2 as a PN; here it follows -sze3 'to', so it is more likely a place or canal named after a person or the god) (Low). Al-ša-na(-bi) is a PN in ORACC; I take it as a place 'Alšana' because it stands in the same slot as the other places (Low).

col. ii 4: CDLI reads 'i7 sag {gesz}erin!-du8-<a>-sze3' with an emended sign and an added -a; ORACC lemmatizes the same word as 'Gal.du8' (a different reading of the signs). I give 'Erin-du'a(?)' after CDLI, flagged (Low).

The structure ('from point A to point B: the side of X; PN took it over') suggests a register assigning stretches of canals and fields to individuals; nothing on the surviving tablet says what was to be done with them.

Category: a register of assignments, filed under Accounts & Inventories; if the assignments are work duties (canal maintenance), Labor Records would fit better (Low for the category).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: ATF kept verbatim including CDLI's emendation; ORACC disagreements (PN vs place; Gal-du8 vs Erin-du'a) stated; no numbers or date.


## P210587 — BPOA 06, 0821
- CDLI: https://cdli.earth/artifacts/210587 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/210587)
- One-line description: Ur III Umma sealed note of daily flour issues on four days (days 21-24): 25, 22 and 30 sila of barley grits (dabin) and 1 barig 2 sila of flour (zi3); sealed document of the governor; month Dal (Umma 5), year 'Šu-Suen is king' (Šu-Suen 1); seal of Ayakala, governor of Umma, servant of Šu-Suen.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 14565 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): Šū-Suen.01.05.21, Šū-Suen.01.05.24
- Publications: BPOA 6 821 (primary)
- Images: /workspace/sumerian-tablets/batch9/P210587/P210587.jpg, /workspace/sumerian-tablets/batch9/P210587/P210587_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
On days 21 to 24 the governor’s sealed account issued flour: 25 sila of barley grits, then 22 sila of barley grits, then 62 sila of flour, then 30 sila of barley grits. The month is Dal, the fifth month at Umma. The year is the one in which Šu-Suen is king, his 1st year. The seal names Ayakala, governor of Umma, servant of Šu-Suen, king of Ur and of the four quarters.
```

### Transliteration (CDLI ATF)
```
&P210587 = BPOA 6, 0821
#atf: lang sux
@tablet
@obverse
1. 2(ban2) 5(disz) sila3 dabin
2. u4 2(u) 1(disz)-kam
3. 2(ban2) 2(disz) sila3 dabin
4. u4 2(u) 2(disz)-kam
5. 1(barig) 2(disz) sila3 zi3
6. u4 2(u) 3(disz)-kam
@reverse
1. 3(ban2) dabin
2. u4 2(u) 4(disz)-kam
3. kiszib3 ensi2
4. iti dal
5. mu {d}szu-{d}suen lugal
@seal 1
@column 1
1. {d}szu-{d}suen
2. lugal kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
@column 2
1. a-a-kal-la
2. ensi2
3. umma{ki}
4. ARAD2-zu
```

### Tentative translation
```
Obv. 1. 2 ban 5 sila (= 25 sila) of barley grits (dabin),
2. 21st day;
3. 2 ban 2 sila (= 22 sila) of barley grits,
4. 22nd day;
5. 1 barig 2 sila (= 62 sila) of flour (zi3),
6. 23rd day;
Rev. 1. 3 ban (= 30 sila) of barley grits,
2. 24th day.
3. Sealed document of the governor (ensi2).
4. Month: Dal (Umma month 5).
5. Year: "Šu-Suen (is) king" (= Šu-Suen 1).
Seal, col. i: Šu-Suen, mighty king, king of Ur, king of the four quarters;
col. ii: Ayakala, governor of Umma, (is) your servant.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P210587/html, fetched 2026-12-14 with curl -k; refs/oracc_P210587.html). Edition BPOA 6, 821 not consulted.

Glosses (ORACC): dabin 'semolina, barley grits', zid2 (zi3) 'flour', kišib 'cylinder seal' (kiszib3 PN = 'sealed document of PN', formulae.md), ensik 'governor', anubda 'quarter (of the universe)' (an-ub-da limmu2-ba 'the four quarters'), arad 'servant' (ARAD2-zu 'your servant').

Arithmetic (Ur III capacity, ban2 = 10 sila, barig = 60 sila): 25 + 22 + 62 + 30 = 139 sila (2 barig 1 ban 9 sila) in all; the tablet gives no total (High).

The seal is the royal-presentation type: the governor Ayakala of Umma as 'servant' of the king Šu-Suen. Because the tablet itself says 'kišib ensi2', the governor's seal authorizes the issue (High). The recipient is not named; daily issues like this often fed travellers or households (messenger-type), but that is not stated (Low).

Year: 'mu {d}szu-{d}suen lugal' = Šu-Suen 1 (year-names.md; CDLI wiki year_names_shu-suen, 1b 'mu {d}šu-{d}suen lugal-am3', here without -am3). It must not be confused with Šu-Suen 2a 'mu us2-sa {d}šu-{d}suen lugal' (no us2-sa here) (High). MC ≈ 2035 BC. Month Dal = Umma month 5 (CDLI month table). CDLI's date field (Šū-Suen.01.05.21 and .24) agrees with the days on the tablet (High).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: all quantities converted in native units and summed; year name distinguished from ŠS 2a; seal read with ORACC lemmas.


## P117136 — MVN 13, 364
- CDLI: https://cdli.earth/artifacts/117136 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/117136)
- One-line description: Ur III Umma labour account for clearing weeds: camel-thorn (dih) and acacia (kišig) cut and ellaĝ-plants uprooted, rated in sar per worker-day; 180 days of hired men (6 sila wage) and 353 days of ox-drivers; foreman Ipa'e; year 'Simanum was destroyed' (Šu-Suen 3); seal of En-kas, scribe, son of Ur-Ištaran.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: FLP 0502 (Free Library of Philadelphia, Philadelphia, Pennsylvania, USA)
- Date (CDLI): Šū-Suen.03.00.00
- Publications: MVN 13 364 (primary)
- Images: /workspace/sumerian-tablets/batch9/P117136/P117136.jpg, /workspace/sumerian-tablets/batch9/P117136/P117136_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Labor Records**
- **Confidence: High (numbers) / Medium (plant names)**

### Plain English
```
Weeds were cleared under the foreman Ipa'e. Hired men, paid 6 sila each, cut 1,350 sar of camel-thorn at 15 sar a day, 90 days, and 1,080 sar of acacia at 12 sar a day, another 90 days. Ox-drivers cut 1,710 sar of camel-thorn at 12 sar a day, 142 and a half days, cut 1,400 sar of acacia at 10 sar a day, 140 days, and uprooted 1,410 sar of ellag plant, perhaps of the street, at 20 sar a day, 70 and a half days. The plant names are less secure than the numbers. The year is the one in which Simanum was destroyed, the 3rd year of King Šu-Suen. The seal names En-kas, scribe, son of Ur-Ištaran.
```

### Transliteration (CDLI ATF)
```
&P117136 = MVN 13, 364 
#atf: lang sux 
@tablet 
@obverse 
1. 2(gesz'u) 2(gesz2) 3(u) sar {gesz}dih3 ku5-ra2 1(u) 5(disz) sar-ta 
2. a2-bi u4 1(gesz2) 3(u) 
3. 1(gesz'u) 8(gesz2) sar {u2}kiszi17 ku5-ra2 1(u) 2(disz) sar-ta 
4. a2-bi u4 1(gesz2) 3(u) 
5. a2 lu2 hun-ga2 6(disz) sila3-ta 
@reverse 
1. 2(gesz'u) 8(gesz2) 3(u)! sar 
2. {gesz}dih3 ku5-ra2 1(u) 2(disz) sar-ta 
3. a2-bi u4 <1(gesz2)> 1(gesz2) 2(u) 2(disz) 1/2(disz) 
4. 2(gesz'u) 3(gesz2) 2(u) sar {u2}kiszi17 
5. ku5-ra2 1(u) sar-ta 
6. a2-bi u4 2(gesz2) 2(u) 
7. 2(gesz'u) 3(gesz2) 3(u) sar {u2}ellag2 sila3 
8. bu3-ra 2(u) sar-ta 
9. a2-bi u4 1(gesz2) 1(u) 1/2(disz) 
10. a2 sza3-gu4-ka 
11. ugula i7-pa-e3 
@left 
1. mu si-ma-num2{ki} ba-hul 
@seal 1 
1. en-kas4 
2. dub-sar 
3. dumu ur-{d}isztaran
```

### Tentative translation
```
Obv. 1. 1,350 sar of camel-thorn (dih) cut, at 15 sar each (per worker-day):
2. its labour: 90 days;
3. 1,080 sar of acacia (kišig) cut, at 12 sar each:
4. its labour: 90 days;
5. labour of hired men, 6 sila each (as wage).
Rev. 1. 1,710 sar
2. of camel-thorn cut, at 12 sar each:
3. its labour: 142½ days;
4. 1,400 sar of acacia
5. cut, at 10 sar each:
6. its labour: 140 days;
7. 1,410 sar of ellaĝ-plant (of the) street(?) (u2-ellag2 sila3)
8. uprooted, at 20 sar each:
9. its labour: 70½ days;
10. labour of the ox-drivers.
11. Foreman: Ipa'e.
Left edge 1. Year: "Simanum was destroyed" (= Šu-Suen 3).
Seal: En-kas, scribe, son of Ur-Ištaran.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P117136/html, fetched 2026-12-14 with curl -k; refs/oracc_P117136.html). Edition MVN 13, 364 not consulted.

Formula: 'N sar X ku5-ra2 M sar-ta / a2-bi u4 K' = N sar of X cut at M sar per worker-day, its labour K days (formulae.md, Ur III field work, P106691; metrology.md labour rates: area work in sar per worker-day). 'a2 lu2 hun-ga2 6(disz) sila3-ta' = wage of hired men, 6 sila (of barley) each per day (formulae.md) (High).

Arithmetic (sar of area; 1(gesz'u) = 600, 1(gesz2) = 60; all checked):
- 2(gesz'u) 2(gesz2) 3(u) = 1,350 sar ÷ 15 = 90 = 1(gesz2) 3(u) days ✓
- 1(gesz'u) 8(gesz2) = 1,080 sar ÷ 12 = 90 days ✓
- 2(gesz'u) 8(gesz2) 3(u)! = 1,710 sar ÷ 12 = 142½ days. The tablet writes 1(gesz2) 2(u) 2(disz) ½ = 82½; CDLI restores a missing '<1(gesz2)>' to give 142½ ✓. The arithmetic confirms CDLI's emendation (and the '3(u)!' correction) (High).
- 2(gesz'u) 3(gesz2) 2(u) = 1,400 sar ÷ 10 = 140 = 2(gesz2) 2(u) days ✓
- 2(gesz'u) 3(gesz2) 3(u) = 1,410 sar ÷ 20 = 70½ = 1(gesz2) 1(u) ½ days ✓
- Sections: hired men 90 + 90 = 180 worker-days; ox-drivers 142½ + 140 + 70½ = 353 worker-days; 533 in all (my totals; not on the tablet). At 6 sila the hired men's wages would be 1,080 sila = 3 gur 3 barig (my calculation, not on the tablet).

Glosses (ePSD2): dih 'a weed with thorns; camel thorn' (274x); kišig 'a thorny bush, acacia' (750x; here written {u2}kiszi17); ellaŋ 'a grass?' (only 2 attestations in ePSD2, Ur III, written {u2}ellaŋ2) — so 'ellaĝ-plant' is left untranslated (Low for the plant). 'sila3' after it: ORACC lemmatizes it as the capacity unit, which makes no sense before 'bu3-ra'. I tentatively read sila 'street', i.e. ellaĝ growing in the street/path, or it may be part of the plant name (Low) [not verified]. bu3-ra = bur 'to tear out, uproot' (ORACC 'to cut') (Medium). ku5-ra2 = kud 'to cut' (High). ša3-gud 'ox-driver' (ORACC) (High). 'ugula i7-pa-e3': ORACC takes I7-pa-e3 as a PN (foreman Ipa'e) (Medium).

Year: 'mu si-ma-num2{ki} ba-hul' is a short form of Šu-Suen 3b 'mu {d}šu-{d}suen lugal uri5{ki}-ma-ke4 si-ma-num2{ki} mu-hul' (CDLI wiki year_names_shu-suen). Šu-Suen 4a adds 'us2-sa', which is absent here, so Šu-Suen 3 (MC ≈ 2033 BC) (High). CDLI dates the tablet Šū-Suen.03 (no month on the tablet).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: every area/rate/day product recomputed with correct place values (gesz'u = 600, gesz2 = 60); CDLI's emendation supported by the arithmetic; uncertain plant names left untranslated and ORACC's 'sila unit' rejected with reason.


## P100487 — Aleppo 155
- CDLI: https://cdli.earth/artifacts/100487 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/100487)
- One-line description: Ur III Umma receipt: 80 (wooden) earth-baskets from Ur-silaluh, sealed document of Adumu; month Še-sag-ku (Umma 1), year 'the house of Puzriš-Dagan was built' (Šulgi 39); seal of Adumu, scribe, son of Lu-[ga].
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NMSA 4188 (National Museum of Syria, Aleppo, Syria)
- Date (CDLI): Šulgi.39.01.00
- Publications: Aleppo 155 (primary)
- Images: /workspace/sumerian-tablets/batch9/P100487/P100487.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261220)
- **Category: Receipts & Transactions**
- **Confidence: Medium-High**

### Plain English
```
Adumu’s sealed document records 80 wooden earth-baskets from Ur-silaluh. The month is Še-sag-ku, the first month at Umma. The year is the one in which the house of Puzriš-Dagan was built, the 39th year of King Šulgi. The seal names Adumu, scribe, son of Lu-ga, the end of the father’s name broken.
```

### Transliteration (CDLI ATF)
```
&P100487 = Aleppo 155 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 2(u) {gesz}dusu 
2. ki ur-sila-luh-ta 
3. kiszib3 a-du-mu 
4. iti sze-sag11-ku5 
@reverse 
$ blank space 
# seal impression 
1. mu e2 puzur4-da-gan ba-du3 
@seal 1 
1. a-du-mu 
2. dub-sar 
3. dumu lu2-[ga]
```

### Tentative translation
```
Obv. 1. 80 (wooden) baskets ({gesz}dusu),
2. from Ur-silaluh;
3. sealed document of Adumu.
4. Month: Še-sag-ku (Umma month 1).
Rev. (blank space; seal impression)
1. Year: "the house of Puzriš-Dagan was built" (= Šulgi 39).
Seal: Adumu, scribe, son of Lu-[ga].
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P100487/html, fetched 2026-12-14 with curl -k; refs/oracc_P100487.html). Edition Aleppo 155 not consulted.

Number: 1(gesz2) 2(u) = 60 + 20 = 80 (geš2 = 60, not 1(aš)) (High).

'{gesz}dusu' — **Scholarly disagreement (lemma):** ORACC lemmatizes this word as ilila 'lever' (reading {ŋeš}il2). CDLI reads the same sign IL2 as dusu. ePSD2 dupsik 'a basket (for carrying earth and bricks)' (337x) lists the writings 'dupsikₓ(IL₂)' and 'gi dupsik du-su', i.e. the IL2 sign used for the earth-basket (Akkadian tupšikku), with dusu as a gloss (refs/epsd2_dusu.html). A receipt for 80 identical wooden items from one supplier fits baskets better than levers, so I follow CDLI and ePSD2 dupsik: 'basket (for earth)' (Medium). ORACC's 'lever' is noted as the alternative.

'kiszib3 a-du-mu' = 'sealed document of Adumu' (formulae.md). ORACC normalizes the name as 'Araŋu' (= ARAD2-mu), which does not match CDLI's a-du-mu; I keep CDLI's reading Adumu (the seal confirms a-du-mu as written) (Medium). The seal's 'lu2-[ga]' is CDLI's restoration.

Year: 'mu e2 puzur4-da-gan ba-du3' is a short form of Šulgi 39b ('Šulgi ... built the temple of Puzriš-Dagan / the temple of Šulgi', CDLI wiki year_names_shulgi). Šulgi 40 adds 'us2-sa', absent here, so Šulgi 39 (MC ≈ 2054 BC) (High). Month Še-sag-ku = Umma month 1 (CDLI month table). CDLI date Šulgi.39.01 agrees.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: place value checked; ORACC/CDLI disagreement on the main noun stated with evidence and our choice; short year name checked against Š40.


## P247727 — RIME 1.14.15.01, ex. 09
- CDLI: https://cdli.earth/artifacts/247727 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/247727)
- One-line description: ED IIIb stone(?) vessel fragment from Nippur, end of a votive inscription of Lugal-kisalsi, king of Uruk and Ur: '[for] (his) life, to Enlil, his master, he dedicated (it)' (exemplar 9 of RIME 1.14.15.01).
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Official or display
- Museum no.: CBS 09644 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Date (CDLI): Lugalkisalsi.00.00.00
- Publications: RIME 1 14.15.01, ex. 09 (primary); BE 1/2 086b (history); FAOS 5/2 Lugalkisalsi 1 (history)
- Images: /workspace/sumerian-tablets/batch10/P247727/P247727.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: History & Royal Inscriptions**
- **Confidence: High (for the four preserved lines); the lost beginning is supplied only from the composite**

### Plain English
```
Only the end of this dedication survives. The lost beginning, known from the longer text and not from this fragment, names Enlil and Lugal-kisalsi, king of Uruk and Ur. What this piece itself says is: for his life, to Enlil, his master, he dedicated it.
```

### Transliteration (CDLI ATF)
```
&P247727 = RIME 1.14.15.01, ex. 09
#atf: lang sux
@object vessel 
@surface a 
$ beginning broken 
1'. nam#-ti#-[la-sze3] 
>>Q001374 011 
2'. {d}en-lil2 
>>Q001374 012 
3'. lugal-ni 
>>Q001374 013 
4'. a mu-na-ru
>>Q001374 014
```

### Tentative translation
```
(beginning broken; on the composite the lost lines 1-10 name Enlil, king of all lands, and Lugal-kisalsi, king of Uruk and Ur, son of Lugal-kiŋenešdudu)
1'. For [his] life (nam-ti-[la-še3]),
2'. to Enlil,
3'. his master (lugal-ni),
4'. he dedicated (it) (a mu-na-ru).
```

### Notes / uncertain words
Parallel source: **ETCSRI composite Q001374, 'Lugal-KISAL-si 1' (RIME 1.14.15.01)** (oracc.museum.upenn.edu/etcsri/Q001374/html, fetched 2026-12-14 with curl -k; refs/etcsri_Q001374.html). This is an ETCSRI (royal-inscription corpus) parallel, not ETCSL. CDLI's ATF links the four preserved lines to composite lines 11-14 (>>Q001374 011-014), and the wording matches the composite exactly. The composite's text, as given by ETCSRI: 'To Enlil, the king of all lands, his master, Lugal-kisale-si, king of Unug, king of Urim, firstborn child of Lugal-kiŋene-dudu, king of Unug, king of Urim, dedicated this (vessel) for his well-being.' My translation covers only what this fragment preserves; the bracketed summary of the lost part comes from the composite, not from this object. RIME 1 (Frayne 2008), BE 1/2 86b and FAOS 5/2 were not consulted.

Glosses: nam-ti(l) 'life' + -la (phonetic complement) + -še3 terminative 'for' (restored by CDLI: nam#-ti#-[la-sze3]); lugal-ni 'his master' (lugal 'king, owner, master' + -ani 'his'); a—ru 'to dedicate' (compound verb, lit. 'to impose a vow/water'; ETCSRI 'dedicated'). mu-na-ru: mu- (ventive/finite prefix, grammar.md G2), -n-a- 3rd sg. dative (referring to Enlil), ru 'dedicate'; ḫamṭu, past (High).

Grammar note (methodology D): in ED texts the agent marking is often not written. The subject 'he' (Lugal-kisalsi) is in the lost part, so the English 'he' is supplied from the composite.

Ruler and date: Lugal-kisalsi (also read Lugal-kisale-si; ETCSRI 'Lugal-KISAL-si'), king of Uruk and Ur, ED IIIb (CDLI period 'ca. 2500-2340 BC'). CDLI's date field 'Lugalkisalsi.00.00.00' gives no regnal year. No MC absolute date is offered here because the reference library gives none for him [not verified].

Object: CDLI type and genre: 'Official or display', comment 'witness votive inscription'. The vessel material was not checked [not verified]. CDLI numbers this object ex. 9 of RIME 1.14.15.01, so the inscription survives on several objects; their findspots were not checked [not verified].

Category: royal votive inscription, so 'History & Royal Inscriptions' (Religion & Mythology would be the alternative, since it is a dedication to Enlil).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: line-by-line comparison with the ETCSRI composite; restoration in line 1' is CDLI's; no claim made about the lost lines beyond what the composite says.


## P112432 — Kyoto 27
- CDLI: https://cdli.earth/artifacts/112432 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/112432)
- One-line description: Ur III Puzriš-Dagan(?) expenditure of barley-valued provisions (fine sweet-wort beer, ghee, cheese, three kinds of flour) for the siskur offering of the god Šakkan, divided among four men at 1 ban 5 sila each; Ur-emah commissioner; year 'the Amorite wall was built' (Šu-Suen 4).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: KUJ — (Kyoto University, Kyoto, Japan)
- Date (CDLI): Šū-Suen.04.00.00
- Publications: Kyoto Kyoto 27 (primary)
- Images: /workspace/sumerian-tablets/batch10/P112432/P112432.jpg, /workspace/sumerian-tablets/batch10/P112432/P112432_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Accounts & Inventories**
- **Confidence: Medium (lines clear; the total does not reconcile with the items)**

### Plain English
```
Barley-valued provisions for the offering of the god Šakkan were divided among four men at 1 ban 5 sila each: Lu-Šulgira, Ur-emah, Lu-duga, and Lu-dingira. The items are good sweet-wort beer, ghee, cheese, and three kinds of flour, each priced in barley. The written total of 10 does not match the items. Ur-emah was the commissioner. The year is the one in which the Amorite wall was built, the 4th year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P112432 = Kyoto 27 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) sze kasz dida saga 
2. 1(ban2) 2(disz) sila3 sze i3-nun 
3. 2(disz) sila3 sze ga-UD@g 
4. 8(disz) sila3 sze zi3 sig15 
5. 3(disz) sila3 sze zi3 esza 
6. 6(disz) sila3 sze zi3-gu 
$ blank space 
7. szunigin 1(u) sze 
8. sza3-bi-ta 
9. 1(ban2) 5(disz) sila3 lu2-{d}szul-gi-ra 
10. 1(ban2) 5(disz) sila3 ur-e2-mah 
11. 1(ban2) 5(disz) sila3 lu2-du10-ga 
@reverse 
1. 1(ban2) 5(disz) sila3 lu2-dingir-ra 
$ blank space 
2. szunigin 1(u) sze 
3. zi-ga-am3 
4. siskur2 {d}szakkan2 
5. ur-e2-mah maszkim 
$ blank space 
6. mu bad3 mar-tu ba-du3
```

### Tentative translation
```
Obv. 1. 3 (units not written) of barley: good-quality sweet-wort beer (kaš dida saga);
2. 1 ban 2 sila of barley: ghee (i3-nun);
3. 2 sila of barley: cheese (ga-UD@g = ga'ar);
4. 8 sila of barley: zi-sig flour (zi3 sig15);
5. 3 sila of barley: fine eša flour;
6. 6 sila of barley: zi-gu flour.
(blank space)
7. Total: 10(?) (1(u)) barley.
8. From it:
9. 1 ban 5 sila: to Lu-Šulgira;
10. 1 ban 5 sila: Ur-emah;
11. 1 ban 5 sila: Lu-duga;
Rev. 1. 1 ban 5 sila: Lu-dingira.
(blank space)
2. Total: 10(?) (1(u)) barley.
3. It is an expenditure (zi-ga-am3),
4. (for) the siskur offering of Šakkan;
5. Ur-emah was the commissioner (maškim).
(blank space)
6. Year: "the Amorite wall was built" (= Šu-Suen 4).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P112432/html, fetched 2026-12-14 with curl -k; refs/oracc_P112432.html); its text agrees with CDLI's ATF. Edition Kyoto 27 not consulted. Provenience per CDLI: Puzriš-Dagan; the tablet itself names no place.

Each line gives an amount of barley (še) followed by the commodity, so the items appear to be valued in, or made from, barley (Medium; this barley-equivalent reading follows the layout, not a stated rule) [not verified]. Glosses (ORACC/ePSD2): dida 'sweet wort, an ingredient for beer making' (ePSD2 dida [WORT], refs/epsd2_dida.html); sag10 'good quality'; i3-nun 'ghee, clarified butter'; ga-UD@g = ga'ar 'cheese' (ORACC reads ga-muruₓ/muru13; lexicon.md warns against 'milk' for this word); zi3-sig15, zi3 eša, zi3-gu = three kinds of flour (ORACC: 'a type of flour', 'a fine flour', 'a type of flour'; I keep the Sumerian names rather than guess English equivalents). siskur2 'prayer, blessing; offering ritual'; Šakkan, god of the steppe and its herds (deity identification [not verified] in the reference library).

**Arithmetic problem.** The four allocations are 4 × 1 ban 5 sila = 4 × 15 = 60 sila = 1 barig (Ur III ban2 = 10 sila, barig = 60 sila; metrology.md). The items, if line 1's '3(diš)' means 3 sila, add up to 3 + 12 + 2 + 8 + 3 + 6 = 34 sila. Both totals are written '1(u) še', which as a plain number is 10 and matches neither 34 nor 60. If line 1 meant 3 ban2 (30 sila), the items would give 61 sila, still not 60. ORACC has the same readings. So either a number is misread in the CDLI/ORACC transliteration (e.g. the total), or a unit is not written. The line art (P112432_l.jpg) was looked at, but I could not settle it. I translate '10(?)' and leave this open (Arithmetic: High; explanation: unknown) [not verified].

Line 9 'lu2-{d}szul-gi-ra': ORACC parses the -ra as a dative ('to Lu-Šulgi'); the other three names have no case ending. The name could also be Lu-Šulgira as a whole (genitive -ak inside the name: 'man of Šulgi'). Both are possible (Low-Medium).

Year: 'mu bad3 mar-tu ba-du3' is a short form of Šu-Suen 4b ('Šu-Suen ... built the Amorite wall Muriq-Tidnim'; CDLI wiki year_names_shu-suen). With us2-sa it would be ŠS 5 (year-names.md, P211784). Šu-Suen 4 (MC ≈ 2032 BC). CDLI date field Šū-Suen.04 agrees. No month is given. mar-tu: Attinger reads ĝar₇-du₂ (lexicon.md, sign-readings.md); the meaning 'Amorite' is not affected.

Category: a list of issued provisions, so 'Accounts & Inventories'; 'Religion & Mythology' is possible since the goods are for an offering, but the text is administrative.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: place values and units checked; totals recomputed and the mismatch flagged rather than resolved; year short form checked against ŠS 5.


## P107613 — CST (JRL) 101
- CDLI: https://cdli.earth/artifacts/107613 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/107613)
- One-line description: Ur III Puzriš-Dagan expenditure: 1 goat [...] for the e-uzga, Ayakalla commissioner, on day 27, booked out from Lu-dingira; month U-bi-gu (Drehem 3), year 'Kimaš and Hurti were destroyed' (Šulgi 46).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: JRL 0101 (John Rylands Library, University of Manchester, Manchester, UK)
- Date (CDLI): Šulgi.46.03.27
- Publications: CST (JRL) 101 (primary); MVN 12 p. 98 (collation)
- Images: /workspace/sumerian-tablets/batch10/P107613/P107613.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Receipts & Transactions**
- **Confidence: Medium-High (one item partly broken)**

### Plain English
```
On day 27 one goat, the rest of that line broken, for the e-uzga, with Ayakalla as commissioner, was expended from Lu-dingira. The month is U-bi-gu, the eating of the u-bi birds, the third month at Drehem. The year is the one in which Kimaš and Hurti were destroyed, the 46th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P107613 = CST 101 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) masz2 [...] 
2. e2-uz-ga 
3. a-a-kal-la maszkim 
4. iti u4 2(u) 7(disz) ba-zal 
5. zi-ga 
@reverse 
1. ki lu2-dingir-ra-ta 
2. iti u5-bi2-gu7 
3. mu ki-masz{ki} u3 hu-ur5-ti ba-hul
```

### Tentative translation
```
Obv. 1. 1 goat (maš2) [...],
2. (for) the e-uzga;
3. Ayakalla was the commissioner (maškim).
4. When 27 days of the month had passed,
5. expended (zi-ga)
Rev. 1. from Lu-dingira.
2. Month: U-bi-gu ('eating of the u-bi birds'; Puzriš-Dagan month 3).
3. Year: "Kimaš and Hurti were destroyed" (= Šulgi 46).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P107613/html, fetched 2026-12-14 with curl -k; refs/oracc_P107613.html). Edition CST 101 and the collation in MVN 12 p. 98 not consulted.

Obv. 1: the break after maš2 probably held a qualifier (e.g. a feeding grade or colour), which I do not restore. maš2 'goat' (ORACC); the number 1(diš) is clear.

e2-uz-ga: a building at the Drehem court, often a cultic kitchen (lexicon.md; ORACC eʾuzga 'a building'). Animals 'for the e-uzga' are a common Drehem expenditure type (Medium).

'iti u4 2(u) 7(diš) ba-zal' = 'the month, day 27 having passed', i.e. on the 27th day (formulae.md 'iti u4 N ba-zal'; ORACC zal 'to pass time') (High). zi-ga 'expenditure' + 'ki PN-ta' 'from PN' = booked out of Lu-dingira's account (High).

Names: Ayakalla (ORACC Ayakala) as commissioner at Drehem is not necessarily the Umma governor of the same name (P144651 in this batch) (Medium). Lu-dingira (ORACC Ludiŋirak).

Month: u5-bi2-gu7 = Puzriš-Dagan month 3 (CDLI Ur III month table, all Drehem columns; in the Ur calendar it is month 4). CDLI date Šulgi.46.03.27 agrees (High).

Year: 'mu ki-masz{ki} u3 hu-ur5-ti ba-hul' is a short form of Šulgi 46 ('Kimaš, Hurti and their land were destroyed in one day', year-names.md, P100517). Šulgi 48 adds Harši; Šulgi 47 adds us2-sa. Šulgi 46 (MC ≈ 2047 BC) (High).

Category: a one-item booking out of an official's account, so 'Receipts & Transactions'.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: month and year checked against the month table and year-names.md (Š46 vs Š47/48); break left unrestored.


## P144651 — SAT 3, 1451
- CDLI: https://cdli.earth/artifacts/144651 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/144651)
- One-line description: Ur III Umma daily record of semolina (dabin) received for days 10-20 of month E-iti-6 (Umma 8) from Šara-kam, under the governor's seal; seal of Ayakalla, governor of Umma, servant of Šu-Suen; year after Simanum was destroyed (Šu-Suen 4).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 11722 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): Šū-Suen.04.08.10, Šū-Suen.04.08.20
- Publications: SAT 3 1451 (primary)
- Images: /workspace/sumerian-tablets/batch10/P144651/P144651.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Accounts & Inventories**
- **Confidence: Medium-High**

### Plain English
```
Semolina was received from Šara-kam under the governor’s seal for days 10 through 20 of month E-iti-6, the eighth month at Umma: 4 ban 1 sila, 1 ban 2 sila, 2 ban 6 sila, 3 ban 4 sila, 2 ban 6 sila, 1 barig 8 sila, 5 ban 5 sila, 5 ban 2 sila, 3 ban 8 sila, 5 ban 1 sila, and 4 ban 1 sila. The year is the year after Simanum was destroyed, the 4th year of King Šu-Suen. The seal names Ayakalla, governor of Umma, servant of Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P144651 = SAT 3, 1451
#atf: lang sux
@tablet
@obverse
1. 4(ban2) 1(disz) sila3 dabin
2. u4 1(u)-kam
3. 1(ban2) 2(disz) sila3 u4 1(u) 1(disz)-kam
4. 2(ban2) 6(disz) sila3 u4 1(u) 2(disz)-kam
5. 3(ban2) 4(disz) sila3 dabin
6. u4 1(u) 3(disz)-kam
7. 2(ban2) 6(disz) sila3 u4 1(u) 4(disz)-kam
@reverse
1. 1(barig) 8(disz) sila3 u4 1(u) 5(disz)-kam
2. 5(ban2) 5(disz) sila3 u4 1(u) 6(disz)-kam
3. 5(ban2) 2(disz) sila3 u4 1(u) 7(disz)-kam
4. 3(ban2) 8(disz) sila3 u4 1(u) 8(disz)-kam
5. 5(ban2) 1(disz) sila3 u4 1(u) 9(disz)-kam
6. 4(ban2) 1(disz) sila3 u4 2(u)-kam
7. ki {d}szara2-kam-ta
8. kiszib3 ensi2-ka
9. iti e2-iti-6(disz)
10. mu us2-sa si-ma-num2{ki} ba-hul
@seal 1
@column 1
1. {d}szu-{d}suen
2. lugal kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
@column 2
1. a-a-kal-la
2. ensi2
3. umma{ki}
4. ARAD2-zu
```

### Tentative translation
```
Obv. 1. 4 ban 1 sila of semolina (dabin):
2. day 10;
3. 1 ban 2 sila: day 11;
4. 2 ban 6 sila: day 12;
5. 3 ban 4 sila of semolina:
6. day 13;
7. 2 ban 6 sila: day 14;
Rev. 1. 1 barig 8 sila: day 15;
2. 5 ban 5 sila: day 16;
3. 5 ban 2 sila: day 17;
4. 3 ban 8 sila: day 18;
5. 5 ban 1 sila: day 19;
6. 4 ban 1 sila: day 20;
7. from Šara-kam;
8. sealed document of the governor (ensi2-ka).
9. Month: E-iti-6 (Umma month 8).
10. Year after "Simanum was destroyed" (= Šu-Suen 4).
Seal (col. i): Šu-Suen, strong king, king of Ur, king of the four quarters;
(col. ii): Ayakalla, governor of Umma, (is) your servant.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P144651/html, fetched 2026-12-14 with curl -k; refs/oracc_P144651.html). Edition SAT 3, 1451 not consulted.

dabin 'semolina, barley grits' (ePSD2 dabin [SEMOLINA], 5,432x; refs/epsd2_dabin.html) (High). The record gives no purpose (e.g. for bread or for animals), so none is supplied.

Arithmetic (Ur III Umma capacity, ban2 = 10 sila, barig = 60 sila; metrology.md): 41 + 12 + 26 + 34 + 26 + 68 + 55 + 52 + 38 + 51 + 41 = 444 sila = 7 barig 2 ban 4 sila (= 1 gur 2 barig 2 ban 4 sila, with the 300-sila royal gur). The tablet gives **no total**; this sum is mine. 'u4 X-kam' 'day X'; the eleven days 10-20 are consecutive and complete (High).

'ki {d}šara2-kam-ta' 'from Šara-kam' (PN; ORACC Šarakam). 'kišib3 ensi2-ka' = 'sealed document of the governor' (genitive -ak written -ka; ORACC ensik,ak). The impression is the governor's own seal, an Ur III servant seal (ARAD2-zu "your servant") naming the king (High).

Seal: Ayakalla, governor (ensi2) of Umma under Šu-Suen. an-ub-da limmu2-ba 'the four quarters (of the world)' (ORACC anubda) (High).

Month: e2-iti-6 = Umma month 8 (CDLI Ur III month table, all Umma columns). Year: 'mu us2-sa si-ma-num2{ki} ba-hul' = Šu-Suen 4 (short of 4a; year-names.md, P390871). Šu-Suen 4 (MC ≈ 2032 BC). CDLI date field Šū-Suen.04.08.10 and .20 agrees (High).

Category: a running daily account of one commodity, so 'Accounts & Inventories' (it could also be read as a receipt; 'Receipts & Transactions' is the alternative).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: all eleven amounts converted and summed (no total on tablet to check against); month and year checked against the month table and year-names.md.


## P200036 — Akkadica 140, 073-098 04
- CDLI: https://cdli.earth/artifacts/200036 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/200036)
- One-line description: Ur III Umma labour account for the field Du-kusig: four field tasks (an unnamed task at 15 sar/day, cutting thorn-bush at 20 sar/day, hoeing at 2 and 3 sar/day) with the workdays for each; overseer Lu-Šara, sealed by Lugal-hegal; year Šu-Suen 6 (great stele).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: LMA 3402.4 (Logan Museum, Beloit College, Beloit, Wisconson, USA)
- Date (CDLI): Šū-Suen.06.00.00
- Publications: Akkadica 140, p.73-98 no. 4 (primary)
- Images: /workspace/sumerian-tablets/batch10/P200036/P200036.jpg, /workspace/sumerian-tablets/batch10/P200036/P200036_d.jpg, /workspace/sumerian-tablets/batch10/P200036/P200036_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Labor Records**
- **Confidence: Medium-High (numbers and rates all check; the first task's noun is missing in CDLI's ATF)**

### Plain English
```
On the field Du-kusig four tasks are counted, and the numbers check. An unnamed task of 1,005 sar at 15 sar a day is 67 workdays. Cutting thorn-bush, 1,500 sar at 20 sar a day, is 75 workdays. Hoeing 304 sar at 2 sar a day is 152 workdays, and hoeing 210 sar at 3 sar a day is 70 workdays. The overseer was Lu-Šara, and Lugal-hegal sealed the tablet. The year is the one in which King Šu-Suen built the great stele for Enlil and Ninlil, his 6th year. The seal names Lugal-hegal, scribe, son of Ur-nigar.
```

### Transliteration (CDLI ATF)
```
&P200036 = Akkadica 140, 073-098 04 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz'u) 6(gesz2) 4(u) 5(disz) sar 1(u) 5(disz) sar-ta 
2. a2-bi u4 1(gesz2) 7(disz) 
3. 2(gesz'u) 5(gesz2) sar {u2}kiszi17 ku5-a 2(u) sar-ta 
4. a2-bi u4 1(gesz2) 1(u) 5(disz) 
5. 5(gesz2) 4(disz) sar al 2(disz) sar-ta 
6. a2-bi u4 2(gesz2) 3(u) 2(disz) 
@reverse 
1. 3(gesz2) 3(u) sar al 3(disz) sar-ta 
2. a2-bi u4 1(gesz2) 1(u) 
3. a-sza3 du6-ku3-sig17 
4. ugula lu2-{d}szara2 
5. kiszib3 lugal-he2-gal2 
$ blank space 
# seal impression 
6. mu {d}szu-{d}suen lugal-e na-ru2-a-mah {d}en-lil2 {d}nin-lil2 mu-ne-du3 
@seal 1 
1. lugal-he2-gal2 
2. dub-sar 
3. dumu ur-nigar{gar}
```

### Tentative translation
```
Obv. 1. 1,005 sar (of field), at 15 sar (per worker-day) each:
2. its labour: 67 workdays.
3. 1,500 sar, thorn-bush (kišig) cut, at 20 sar each:
4. its labour: 75 workdays.
5. 304 sar, hoed (al), at 2 sar each:
6. its labour: 152 workdays.
Rev. 1. 210 sar, hoed (al), at 3 sar each:
2. its labour: 70 workdays.
3. Field: Du-kusig.
4. Overseer (ugula): Lu-Šara.
5. Sealed document of Lugal-hegal.
(blank space; seal impression)
6. Year: "Šu-Suen the king built the great stele for Enlil and Ninlil" (= Šu-Suen 6).
Seal: Lugal-hegal, scribe, son of Ur-nigar.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P200036/html, fetched 2026-12-14 with curl -k; refs/oracc_P200036.html). Edition: Akkadica 140, pp. 73-98, no. 4 (not consulted). The tablet is from the antiquities market (ORACC header: 'Ebay WWW20011212 (Auction, photo)', LMA 03402.04), so provenience Umma is CDLI's attribution.

**Scholarly disagreement (transliteration).** ORACC's text differs from CDLI's in three places: (1) obv. 1 ORACC has '1005 <sar> numun₂ 15 sar-ta', i.e. a task noun numun₂ ('alfalfa grass' in ORACC's gloss; in field work 'grass/weeds', i.e. weeding) where CDLI has only 'sar'; (2) obv. 3 ORACC reads '{u₂}kul' ('a plant, weed') where CDLI reads '{u2}kiszi17' ('thorny bush, acacia', lexicon.md; ePSD2 kišig); (3) ORACC adds -kam after the day numbers and gives no reverse. I follow CDLI's ATF (methodology B: keep CDLI verbatim) and translate the line-1 task as unnamed; the ORACC alternatives are noted. The photos (P200036.jpg, _d, _l) were not collated to decide (Medium) [not verified].

Numbers (sexagesimal place values; gešʾu = 600, geš2 = 60; metrology.md) and labour rates, recomputed:
- 1(gešʾu) 6(geš2) 4(u) 5(diš) = 600 + 360 + 45 = 1,005 sar; ÷ 15 = 67 = 1(geš2) 7(diš) ✓.
- 2(gešʾu) 5(geš2) = 1,200 + 300 = 1,500 sar; ÷ 20 = 75 = 1(geš2) 1(u) 5(diš) ✓.
- 5(geš2) 4(diš) = 304 sar; ÷ 2 = 152 = 2(geš2) 3(u) 2(diš) ✓.
- 3(geš2) 3(u) = 210 sar; ÷ 3 = 70 = 1(geš2) 1(u) ✓.
Total 364 workdays (not written on the tablet). 'X sar-ta' = 'X sar each (per worker per day)'; a2-bi u4 N 'its labour: N days' (ORACC a2 'wage; labour') (High). sar here is the area unit (1 sar ≈ 36 m², a reader's aid; metrology.md), and hoeing rates of 2-10 sar per worker-day are typical at Umma and Girsu (metrology.md).

al = 'hoe; to hoe' (ORACC al 'hoe, pickax'). The two hoeing lines at different rates (2 and 3 sar/day) presumably reflect different ground or depth; the tablet does not say (Medium).

a-ša3 du6-ku3-sig17 'field Du-kusig ("gold mound")' — field name kept in Sumerian. ugula 'overseer' (of the work team). kiszib3 lugal-he2-gal2 'sealed document of Lugal-hegal' (formulae.md), matching the seal.

Year: 'mu {d}szu-{d}suen lugal-e na-ru2-a-mah {d}en-lil2 {d}nin-lil2 mu-ne-du3' = Šu-Suen 6 (the great stele; year-names.md, P124671, which writes lugal and -ra; here lugal-e, without -ra). Šu-Suen 6 (MC ≈ 2030 BC). CDLI date field Šū-Suen.06 agrees (High). No month.

Category: a labour account (area × rate = workdays), so 'Labor Records'.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: all four area ÷ rate products verified; ORACC/CDLI transliteration differences stated with our choice; year checked against year-names.md.


## P102925 — AUCT 1, 079
- CDLI: https://cdli.earth/artifacts/102925 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/102925)
- One-line description: Ur III Puzriš-Dagan transfer: 4 grass-fed oxen for the regular offerings (sa-dug) of Ea-niša, from Intaea; Rimi-ili took charge; month Ezem-An (Drehem 10), year Šu-Suen 1.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: AUAM 73.0700 (Siegfried H. Horn Museum, Institute of Archaeology, Andrews University, Berrien Springs, Michigan, USA)
- Date (CDLI): Šū-Suen.01.10.00
- Publications: AUCT 1 79 (primary)
- Images: /workspace/sumerian-tablets/batch10/P102925/P102925.jpg, /workspace/sumerian-tablets/batch10/P102925/P102925_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Receipts & Transactions**
- **Confidence: Medium-High**

### Plain English
```
Rimi-ili took charge of 4 grass-fed oxen for the regular offerings of Ea-niša, from Intaea. The month is Ezem-An, the tenth month at Drehem. The year is the one in which Šu-Suen became king, his 1st year.
```

### Transliteration (CDLI ATF)
```
&P102925 = AUCT 1, 079 
#atf: lang sux 
@tablet 
@obverse 
1. 4(disz) gu4 u2 
2. sa2-du11 e2-a-ni-sza-sze3 
3. ki in-ta-e3-a-ta 
@reverse 
1. ri-mi-dingir i3-dab5 
2. iti ezem-an-na 
3. mu {d}szu-{d}suen lugal
```

### Tentative translation
```
Obv. 1. 4 grass-fed oxen (gu4 u2),
2. for the regular offerings (sa2-du11) of/for Ea-niša,
3. from Intaea;
Rev. 1. Rimi-ili took charge (i3-dab5).
2. Month: Ezem-An(a) (Puzriš-Dagan month 10).
3. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P102925/html, fetched 2026-12-14 with curl -k; refs/oracc_P102925.html). Edition AUCT 1, 79 not consulted.

gu4 u2 'grass(-fed) oxen' (ORACC gud 'ox' + u 'grass'), as opposed to barley-fattened (niga) animals (Medium-High). sa2-du11 'regular (temple) offerings' (ORACC sadug) (High).

'sa2-du11 e2-a-ni-sza-sze3': ORACC lemmatizes Ea-niša as a personal name with the terminative -še3 'for'. Ea-niša is known as a wife of Šulgi who held an estate at Drehem [identification not verified in the reference library]. Taken literally: 'for the regular offerings of Ea-niša' (or: 'for Ea-niša (as) regular offerings'). The genitive is not written; the English 'of/for' leaves both open (Medium).

'ki in-ta-e3-a-ta' 'from Intaea' (ORACC PN Intaʾeʾa, with ablative -ta); 'Rimi-ili i3-dab5' 'Rimi-ili took charge' (formulae.md: 'PN i3-dab5' 'PN took charge of it'; ORACC dab 'seize, take, hold') (High). This is the standard Drehem transfer between two officials.

Month: ezem-an-na = Puzriš-Dagan month 10 (CDLI Ur III month table, all Drehem columns; month 11 at Ur). CDLI date Šū-Suen.01.10 agrees (High).

Year: 'mu {d}szu-{d}suen lugal' = Šu-Suen 1 (year-names.md, P130388; CDLI wiki). Šu-Suen 1 (MC ≈ 2035 BC) (High).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: month and year checked; ORACC parse of Ea-niša used as a hint, the queen identification marked as not verified.


## P290823 — BPOA 07, 2027
- CDLI: https://cdli.earth/artifacts/290823 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/290823)
- One-line description: Ur III Umma receipt for a dead ram, from Urru, sealed document of Lu-kalla; month Dal (Umma 5), year Šu-Suen 1; seal of Lu-kalla, scribe, son of Ur-e'e, kuš-official.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 03107 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 38.0 x 35.0 x 15.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.01.05.00
- Publications: CBCY 3 p. 135, NBC 03107 (citation); BPOA 7 2027 (primary)
- Images: /workspace/sumerian-tablets/batch10/P290823/P290823.jpg, /workspace/sumerian-tablets/batch10/P290823/P290823_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Lu-kalla’s sealed document records one dead ram from Urru. The month is Dal, the fifth month at Umma. The year is the one in which Šu-Suen became king, his 1st year. The seal names Lu-kalla, scribe, son of Ur-e'e, a kuš official.
```

### Transliteration (CDLI ATF)
```
&P290823 = BPOA 7, 2027 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu-nita2 ba-usz2 
2. ki ur-ru-ta 
3. kiszib3 lu2-kal-la 
@reverse 
1. iti dal 
2. mu {d}szu-{d}suen lugal 
@seal 1 
1. lu2-kal-la 
2. dub-sar 
3. dumu ur-e11-e szusz3
```

### Tentative translation
```
Obv. 1. 1 ram, dead (ba-uš2),
2. from Urru;
3. sealed document of Lu-kalla.
Rev. 1. Month: Dal (Umma month 5).
2. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
Seal: Lu-kalla, scribe, son of Ur-e'e, kuš-official (šuš3).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P290823/html, fetched 2026-12-14 with curl -k; refs/oracc_P290823.html). Edition BPOA 7, 2027 and the citation in CBCY 3 p. 135 not consulted.

udu-nita2 'ram' (ORACC udunita); ba-uš2 'died, dead' (ORACC uš 'to die', middle ba-) (High). Dead animals were delivered to the administration (for their hides and carcasses); this tablet does not say why the ram was handed over (Medium for the background).

'ki ur-ru-ta' 'from Urru' (ORACC PN Ur.ru); 'kiszib3 lu2-kal-la' 'sealed document of Lu-kalla' (formulae.md), matching the seal (High).

Seal: 'szusz3' read kuš₇ by ORACC ('a high official'; lexicon.md, P100405), title of the seal owner's father Ur-e'e. Its exact office is not specified, so I leave it as 'kuš-official' (Medium).

Month: dal = Umma month 5 (CDLI Ur III month table, all Umma columns). Year: 'mu {d}szu-{d}suen lugal' = Šu-Suen 1 (year-names.md; CDLI wiki). Šu-Suen 1 (MC ≈ 2035 BC). CDLI date Šū-Suen.01.05 agrees (High).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: month and year checked; seal title glossed from lexicon.md/ORACC.


## P134217 — TLB 03, 076
- CDLI: https://cdli.earth/artifacts/134217 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/134217)
- One-line description: Ur III Girsu herding account of the herdsman [Ir?]-rib: 190 sheep and goats delivered (mu-DU), with 2 rams and lamb(s) expended, 41 dead (ri-ri-ga) and a broken arrears entry; total 130 standing; year 'Amar-Suen destroyed Urbilum' (Amar-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: LB 0607 (de Liagre Böhl Collection, Netherlands Institute for the Near East, Leiden, The Netherlands)
- Date (CDLI): Amar-Suen.02.00.00
- Publications: TLB 3 76 (primary); OrAnt 15, p.329-332 p. 330 (collation)
- Images: /workspace/sumerian-tablets/batch10/P134217/P134217.jpg, /workspace/sumerian-tablets/batch10/P134217/P134217_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Accounts & Inventories**
- **Confidence: Medium (the main entries are clear; the arrears are broken and the account balances only on a reconstruction)**

### Plain English
```
The herdsman, perhaps Ir-rib, in Girsu delivered 190 sheep and goats: 77 ewes, 75 rams, 16 female lambs, 17 male lambs, and 5 lead goats. Two rams and lambs were expended. Forty-one animals were collected dead: 14 ewes, 21 rams, and 6 lambs. The arrears lines are broken, and the account balances only if those broken lines are reconstructed. The total standing is 130. The year is the one in which King Amar-Suen destroyed Urbilum, his 2nd year.
```

### Transliteration (CDLI ATF)
```
&P134217 = TLB 03, 076 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 1(u) 7(disz) u8# 
2. 1(gesz2) 1(u) 5(disz) udu-nita2 
3. 1(u) 6(disz) kir11 
4. 1(u) 7(disz) sila4-nita2 
5. 5(disz) masz2 sag 
$ blank space 
6. mu-kux(DU) 
7. 2(disz) udu-nita2 
8. sila4 
9. zi-ga 
10. 1(u) 4(disz) u8 2(u) 1(disz) udu-nita2 
11. 6(disz) sila4 
12. ri#-ri-ga 
@reverse 
1. [...] u8 udu-nita2 
2. [...] sila4 
3. [la2]-ia3-am3 
$ blank space 
4. szunigin 2(gesz2) 1(u) gub-ba 
5. szunigin zi-ga 
6. szunigin ri-ri-ga 
7. szunigin la2-ia3 
$ blank space 
8. x-ri-ib na-gada 
# Ozaki ARAD2# 
9. sza3 gir2-su{ki} 
10. mu {d}amar-{d}suen lugal ur-bi2-lum{ki} mu-hul
```

### Tentative translation
```
Obv. 1. 77 ewes,
2. 75 rams,
3. 16 female lambs,
4. 17 male lambs,
5. 5 lead goats (maš2-sag),
(blank space)
6. delivery (mu-DU);
7. 2 rams,
8. (and) lamb(s),
9. expended (zi-ga);
10. 14 ewes, 21 rams,
11. 6 lambs,
12. collected (= dead animals, ri-ri-ga);
Rev. 1. [...] ewes, rams,
2. [...] lambs,
3. it is arrears (la2-ia3-am3).
(blank space)
4. Total: 130 standing (gub-ba);
5. total expended;
6. total collected (dead);
7. total arrears.
(blank space)
8. [Ir?]-rib, herdsman (na-gada);
9. in Girsu.
10. Year: "Amar-Suen the king destroyed Urbilum" (= Amar-Suen 2).
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P134217/html, fetched 2026-12-14 with curl -k; refs/oracc_P134217.html); its text agrees with CDLI. Edition TLB 3, 76 and Ozaki's collation (OrAnt 15, p. 330) not consulted; CDLI records Ozaki's reading of the first sign of rev. 8 as ARAD2.

Numbers (geš2 = 60): 1(geš2) 1(u) 7(diš) = 77; 1(geš2) 1(u) 5(diš) = 75; 2(geš2) 1(u) = 130 (High). Glosses (ORACC): u8 'ewe', udu-nita2 'ram', kir11 'female lamb', sila4-nita2 'male lamb', maš2-sag 'leader (goat)' (I render 'lead goats'), mu-DU 'delivery', zi-ga 'expenditure', ri-ri-ga (ORACC de₅-de₅-ga, 'collected') = animals 'picked up' dead, la2-ia3 'arrears' (lexicon.md; formulae.md 'la2-ia3-am3' 'it is a deficit', P136173), gub-ba 'standing, on hand', na-gada 'herdsman'.

Account structure and arithmetic (Medium; reconstruction):
- Delivered: 77 + 75 + 16 + 17 + 5 = **190** head.
- Expended: 2 rams + 'sila4' with no number. If an unwritten 1 is meant, 3 head; otherwise 2 plus an unknown number.
- Dead: 14 + 21 + 6 = **41**.
- Arrears: numbers broken.
- Standing: **130**.
If standing + expended + dead + arrears = delivered, then the arrears were 190 − 130 − 41 − 3 = **16** (or 17 if only the 2 rams were expended). The four totals on the reverse have no numbers except the first (the scribe left them out, or they are not written). The tablet does not state this balance. The figure 16/17 is my calculation, not a reading [not verified].

Herdsman's name: CDLI reads 'x-ri-ib'; Ozaki (per CDLI) reads the first sign as ARAD2. ARAD2 can be read ir11, which would give Ir-rib (an Akkadian name, 'he replaced') [reading not verified]. I write '[Ir?]-rib'.

'sza3 gir2-su{ki}' 'in Girsu' (place of the account). Year: 'mu {d}amar-{d}suen lugal ur-bi2-lum{ki} mu-hul' = Amar-Suen 2 (year-names.md lists the form with lugal-e, P136015). Amar-Suen 2 (MC ≈ 2043 BC). CDLI date field Amar-Suen.02 agrees (High). No month.

Category: a herd balance account, so 'Accounts & Inventories'.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: place values checked; sub-totals computed; the balance (arrears 16/17) given as a reconstruction only; the herdsman's name left uncertain.


## P209694 — Ontario 2, 281
- CDLI: https://cdli.earth/artifacts/209694 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/209694)
- One-line description: Ur III Umma receipt: 54 royal gur of barley (as/for) zi-gu flour, from [Arad?], received by Lu-Ninšubur; year after Kimaš was destroyed (Šulgi 47); seal of Lu-dingira, scribe, son of A-anduru.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: ROM 925.062.459 (Royal Ontario Museum of Archaeology, Toronto, Ontario, Canada)
- Date (CDLI): Šulgi.47.00.00 (us2 year)
- Publications: Ontario 2 281 (primary)
- Images: /workspace/sumerian-tablets/batch10/P209694/P209694.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Receipts & Transactions**
- **Confidence: Medium-High (one name restored)**

### Plain English
```
Lu-Ninšubur received 54 royal gur of barley for zi-gu flour from a person whose name is restored, perhaps Arad. The year is the year after Kimaš was destroyed, the 47th year of King Šulgi. The seal names Lu-dingira, scribe, son of A-anduru.
```

### Transliteration (CDLI ATF)
```
&P209694 = Ontario 2, 281 
#atf: lang sux 
@tablet 
@obverse 
1. 5(u) 4(asz) sze zi3-gu gur lugal 
2. ki [ARAD2?]-ta 
3. lu2-{d}nin-szubur-ke4 
4. szu ba-ti 
@reverse 
1. mu us2-sa ki-masz{ki} ba-hul 
@seal 1 
1. lu2-dingir-ra 
2. dub-sar 
3. dumu a2-an-du-ru
```

### Tentative translation
```
Obv. 1. 54 gur (royal measure) of barley: zi-gu flour (še zi3-gu),
2. from [Arad?],
3. Lu-Ninšubur
4. received (šu ba-ti).
Rev. 1. Year after "Kimaš was destroyed" (= Šulgi 47).
Seal: Lu-dingira, scribe, son of A-anduru.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P209694/html, fetched 2026-12-14 with curl -k; refs/oracc_P209694.html). Edition Ontario 2, 281 not consulted.

Number: '5(u) 4(aš) ... gur' is in the gur counting system: 5(u) = 50 gur, 4(aš) = 4 gur, so 54 gur (High). gur lugal 'royal gur' = 300 sila (metrology.md; ≈ 300 l, reader's aid), so 54 gur ≈ 16,200 sila.

'še zi3-gu': ORACC lemmatizes še 'barley' + zidgu 'a type of flour'. The construction (barley followed by a product name, as in P112432 in this batch) may mean 'barley (for making) zi-gu flour' or 'zi-gu flour, (counted as) barley'. I keep the literal 'barley: zi-gu flour' (Medium) [not verified].

'ki [ARAD2?]-ta' 'from [Arad?]': the name is restored by CDLI with a query; ORACC lemmatizes it as the PN Arad (Low for the name). 'lu2-{d}nin-szubur-ke4 szu ba-ti' 'Lu-Ninšubur received' (ergative -e; ORACC teŋ 'to be near' in šu—teŋ 'to receive') (High).

The seal belongs to Lu-dingira, not to the receiver Lu-Ninšubur. Why a different person's seal is rolled on the receipt is not stated (perhaps he acted for the receiver) [not verified].

Year: 'mu us2-sa ki-masz{ki} ba-hul' = Šulgi 47 (47a; year-names.md). Šulgi 48 would add 'mu us2-sa-a-bi' (year-names.md, P390102). Šulgi 47 (MC ≈ 2046 BC). CDLI date field 'Šulgi.47.00.00 (us2 year)' agrees (High). No month.

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: number read in the gur system; year short form checked against Š48; restored name marked.


## P104436 — AUCT 3, 216
- CDLI: https://cdli.earth/artifacts/104436 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/104436)
- One-line description: Ur III Puzriš-Dagan record of 3 lambs delivered for the king on day 7 by Dada the governor, Eštar-alšu and Aradmu; Intaea took charge, via Nur-Suen the scribe; month Ezem-An (Drehem 10), year 'the Amorite wall was built' (Šu-Suen 4); seal of Nur-Suen.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: AUAM 73.1356 (Siegfried H. Horn Museum, Institute of Archaeology, Andrews University, Berrien Springs, Michigan, USA)
- Date (CDLI): Šū-Suen.04.11.07
- Publications: AUCT 3 216 (primary)
- Images: /workspace/sumerian-tablets/batch10/P104436/P104436.jpg, /workspace/sumerian-tablets/batch10/P104436/P104436_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 20261221)
- **Category: Receipts & Transactions**
- **Confidence: Medium-High (month number disputed)**

### Plain English
```
On day 7 Intaea took charge of 3 lambs delivered for the king by Dada the governor, Eštar-alšu, and Aradmu, via the scribe Nur-Suen. The month is Ezem-An, counted as the tenth month at Drehem, though that month number is disputed. The year is the one in which the Amorite wall was built, the 4th year of King Šu-Suen. The edge totals 3 sheep. The seal names Nur-Suen, scribe, son of Iddin-Erra.
```

### Transliteration (CDLI ATF)
```
&P104436 = AUCT 3, 216 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) sila4 da-da ensi2 
2. 1(disz) sila4 esz18-dar-al-szu 
3. 1(disz) sila4 ARAD2-mu 
4. u4 7(disz)-kam 
5. mu-kux(DU) lugal 
6. in-ta-e3-a 
@reverse 
1. i3-dab5 
2. giri3 nu-ur2-{d}suen dub-sar 
3. iti ezem-an-na 
4. mu bad3 mar-tu ba-du3 
@left 
1. 3(disz) udu 
@seal 1 
1. nu-ur2-{d}suen 
2. dub-sar 
3. dumu i-di3-er3-ra
```

### Tentative translation
```
Obv. 1. 1 lamb: Dada, the governor (ensi2);
2. 1 lamb: Eštar-alšu;
3. 1 lamb: Aradmu;
4. day 7;
5. delivery (for) the king (mu-DU lugal);
6. Intaea
Rev. 1. took charge (i3-dab5);
2. via Nur-Suen, the scribe.
3. Month: Ezem-An(a) (Puzriš-Dagan month 10; see note).
4. Year: "the Amorite wall was built" (= Šu-Suen 4).
Left edge 1. (Total:) 3 sheep (udu).
Seal: Nur-Suen, scribe, son of Iddin-Erra.
```

### Notes / uncertain words
Parallel source: ORACC Ur III lemmatization (epsd2/admin/ur3/P104436/html, fetched 2026-12-14 with curl -k; refs/oracc_P104436.html). Edition AUCT 3, 216 not consulted.

sila4 'lamb' (ORACC; not sila3 'litre', methodology B) (High). mu-kux(DU) lugal 'delivery (for) the king' (ORACC mu.DU 'delivery') (High). Each line names the person who brought the lamb. Dada is called ensi2 'governor', but his city is not named; the identity of this Dada is not checked [not verified]. Eštar-alšu (CDLI eš18-dar-al-šu) and Aradmu (ARAD2-mu, ORACC Aradŋu) are delivered-by names (High for the readings).

'in-ta-e3-a i3-dab5' 'Intaea took charge' (formulae.md 'PN i3-dab5'; the same official as in P102925 of this batch). 'giri3 PN' 'via PN, under the authority of PN' (ORACC ŋiri) (High). The left-edge '3 udu' is the total (1 + 1 + 1 = 3 ✓), using udu 'sheep' as a cover term for the lambs.

**Scholarly disagreement (month number).** CDLI's date field is Šū-Suen.04.11.07, making Ezem-An month 11. The CDLI Ur III month table (../batch7/refs/ur3months.html) gives ezem-an-na as month 10 in every Puzriš-Dagan column, up to and including its 'Drehem ŠS3' column, and as month 11 only at Ur, Garšana and Irisagrig. P102925 (Šu-Suen 1) in this batch has CDLI date month 10 for the same month name. Our choice: month 10, following the month table; CDLI's 11 may follow the Ur calendar or a calendar change after ŠS 3 that the table does not show [not verified]. Day 7 is clear.

Year: 'mu bad3 mar-tu ba-du3' = short form of Šu-Suen 4b (the Amorite wall; with us2-sa it would be ŠS 5; year-names.md). Šu-Suen 4 (MC ≈ 2032 BC). CDLI date field year 4 agrees (High).

### Revised after review (2026-12-14)
Not yet reviewed by Cuneiform Scholar. Self-check against methodology.md A–H: sila4 vs sila3 checked; edge total checked; month number disagreement with CDLI stated with evidence; year short form checked against ŠS 5.

## P222958 — RIME 1.15.add038.01, ex. 01
- CDLI: https://cdli.earth/artifacts/222958 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/222958)
- One-line description: Fragment of an Early Dynastic alabaster mace head inscribed for the god Bilgames (Gilgameš), "for the king of the young men"; the rest is broken.
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: not listed
- Genre: Official or display (royal/votive)
- Object: mace (head), alabaster (ETCSRI catalogue Q004811: "stone: alabaster")
- Museum no.: MRAH O.0709 (Musées royaux d'Art et d'Histoire, Brussels, Belgium)
- Dimensions: 31.0 x 50.0 mm (H x W; thickness not listed)
- Date (CDLI): --.00.00.00 (no date)
- Publications: RA 010 (pp. 101-102) 101sq. no. 2 (history); RIME 1 15.add038.01, ex. 01 (primary); RIAA (1925) 015 (history)
- Images: /workspace/sumerian-tablets/batch12/P222958/P222958.jpg, /workspace/sumerian-tablets/batch12/P222958/P222958_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: royal/votive draw from batch5/royal_pool2.json (seed 20261221)
- **Category: Royal & Votive Inscriptions**
- **Confidence: Medium** (lines 1-2 readable; line 3 and the rest broken)

### Plain English
```
This broken mace head is inscribed for the god Bilgames, also called Gilgameš, king of the young men. After that the name, if there was one, is broken away.
```

### Transliteration (CDLI ATF)
```
&P222958 = RIME 1.15.add38.01, ex. 01 
#atf: lang sux  
@object mace 
@surface a 
1. {d}bilx(|GISZ.(NExPAP)|)?-ga-mes 
2.  lugal gurusz!(KAL)-sze3-ne-ra 
3. [x] x [...] 
$ rest broken
```

### Tentative translation
```
1. For the divine Bilgames (Gilgameš),
2. king of the young men (lugal ĝuruš-ene-ra):
3. [PN? ...] ... [...]
(rest broken)
```

### Notes / uncertain words
**Parallel source.** ETCSRI lists this object as the composite RIME 1.15.add38.01 (Q004811; ETCSRI catalogue, from oracc.museum.upenn.edu/json/etcsri.zip, saved refs/etcsri_json/). The catalogue gives it as "Early Dynastic", ruler "unattributed", provenience "unknown", mace head, alabaster, Musées royaux d'Art et d'Histoire, and cdli_id_numbers "P222958". The composite text itself is not in the ETCSRI corpus export, and the ETCSRI HTML page for Q004811 returned "non-existent" on 2026-12-21, so no ETCSRI transliteration or translation could be compared. RIME 1 (Frayne 2008) was not consulted. The CDLI "lineart" image is the old hand copy, captioned "Fragment de massue; albâtre ... cf. Rev. d'Assyr. X 10".

**Line 1.** The divine name is written with the old sign combination ĝeš.(NE×PAP), which CDLI marks bilx with a query. In ED script this is the usual writing of Bilgames before the later {d}GIŠ.BIL₂/BIL₃-ga-mes spellings (my general knowledge; [not verified] against a sign list this session). The name is read **Bilgames** in Sumerian; the later Akkadian form is Gilgāmeš. **Scholarly disagreement:** an older proposal read the first element as pabilga (as in the kinship term pa-bil₃-ga) and the name as Pabilgames; Rubio (JCS 64, 2012, 3-16, "Reading Sumerian Names, II: Gilgameš") argues that this is not supported by epigraphic or phonological evidence (both positions as summarized in Wikipedia, "Gilgamesh", fetched 2026-12-21, refs/wp_gilgamesh.txt; the article itself not read). We follow Bilgames. The meaning of the name is also debated ("the ancestor/kinsman is a hero/young man"); this does not affect the translation.

**Line 2.** lugal ĝuruš-ene-ra: ĝuruš "young man, able-bodied man", plural -ene, dative -ra. "King of the young men" is a known divine epithet of Bilgames (general knowledge [not verified] against a reference work this session). The grammar is the standard dedicatory dative: "for DN, (who is) ...". CDLI marks gurusz!(KAL): the scribe wrote KAL where ĝuruš is expected.

**Line 3.** Only traces remain ("[x] x [...]"). In dedications of this type the next lines usually name the dedicator and the verb "dedicated" (a mu-na-ru), but nothing of that survives here, so no restoration is offered.

**Date.** No date formula. CDLI dates it only by period (ED IIIb, ca. 2500-2340 BC). No absolute date is given.

**Numbers / metrology.** None.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ETCSRI catalogue entry found (Q004811), ETCSRI text not available online. B: ATF kept verbatim, including CDLI's bilx? and gurusz!(KAL). C: name reading Bilgames vs Pabilgames noted as a disagreement. D: dative -ra recognized as the dedicatory dative. E: no date formula. F: no numbers. G: royal inscriptions — RIME not consulted, marked. H: unverified points marked. Change from first draft: none beyond adding the ETCSRI catalogue details.


## P461015 — RIME 3/2.01.02.013, ex. add05
- CDLI: https://cdli.earth/artifacts/461015 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/461015)
- One-line description: Foundation tablet of Šulgi recording that he built the E-munus-gilsa, the temple of the goddess Nin-MAR.KI, at Girsu.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: not listed
- Genre: Official or display (royal/votive)
- Museum no.: FLP unn26 (Free Library of Philadelphia, Philadelphia, Pennsylvania, USA)
- Date (CDLI): Šulgi.00.00.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch12/P461015/P461015.jpg  (_l = lineart, _d = detail photo)
- Selected by: royal/votive draw from batch5/royal_pool2.json (seed 20261221)
- **Category: Royal & Votive Inscriptions**
- **Confidence: High**

### Plain English
```
Šulgi, the mighty man, king of Ur and of Sumer and Akkad, built the E-munus-gilsa for Nin-MAR.KI, his lady. That temple name may mean House of the Treasured Woman. The temple was hers in Girsu.
```

### Transliteration (CDLI ATF)
```
&P461015 = RIME 3/2.01.02.13, ex. add05 
#atf: lang sux 
@tablet 
@obverse  
1. {d}nin-mar{ki} 
2. nin-a-ni 
3. {d}szul-gi 
4. nita kal-ga 
5. lugal uri5{ki}-ma 
6. lugal ki-en-gi ki-uri-ke4 
@reverse 
1. e2 munus gil-sa 
2. gir2-su{ki}-ka-ni 
3. mu-na-du3
$ blank space 
```

### Tentative translation
```
Obv. 1. For Nin-MAR.KI,
2. his lady,
3. Šulgi,
4. the mighty man,
5. king of Ur,
6. king of Sumer and Akkad,
Rev. 1. the E-munus-gilsa ("House of the Treasured Woman"?),
2. her (temple) in Girsu,
3. built for her.
```

### Notes / uncertain words
**Parallel source.** ETCSRI Šulgi 13 (Q000967, RIME 3/2.01.02.013 composite; refs/etcsri_txt/Q000967.txt, extracted from the ORACC JSON export). The ETCSRI catalogue lists P461015 among the CDLI IDs of this inscription and gives the exemplars as canephors (basket-bearer foundation figurines) and foundation tablets. The ETCSRI composite reads: 1. {d}nin-mar-ki; 2. nin-a-ni; 3. {d}šul-gi; 4. nita kalag-ga; 5. lugal urim₅{ki}-ma; 6. lugal ki-en-gi ki-uri-ke₄; 7. e₂-munus-gil-sa; 8. ĝir₂-su{ki}-ka-ni; 9. mu-na-du₃. This exemplar matches the composite word for word; only the line numbering differs (CDLI splits obverse and reverse).

**Lemmas (ETCSRI).** Ninmarkik (DN); nin 'lady'; Šulgir (RN); nita 'male' + kalag 'strong'; lugal 'king'; Urim, Kiengir, Akkad; Emunusgilsak (TN); Ŋirsu (SN); du 'build' (mu-na-du₃ 'he built for her').

**Line 1.** The goddess's name is written {d}nin-mar{ki}. Its reading is uncertain: it is conventionally written Nin-MAR.KI because the value of MAR here is not settled (Mar or another reading). We keep the conventional Nin-MAR.KI [reading not verified against a sign list this session].

**Rev. 1-2.** e₂ munus gil-sa is the temple name E₂-munus-gil-sa, which ETCSRI treats as one temple name (Emunusgilsak). gil-sa means "treasure, jewel" in other contexts [not verified in ePSD2 this session: the glossary search for 'gilsag' returned nothing]. The rendering "House of the Treasured Woman" is a literal gloss only and is not certain. Rev. 2 ĝir₂-su{ki}-ka-ni = Girsu + genitive -ak + -ani 'her': "her (temple) of Girsu", i.e. the temple she has in Girsu.

**Grammar.** Obv. 6 ki-uri-ke₄: the ergative -e on the genitive -ak marks the whole subject chain (Šulgi ... king of Sumer and Akkad) as the agent of mu-na-du₃ (methodology D; grammar.md). mu-na-du₃ = mu- (ventive) + -na- (3rd person dative 'for her') + n- (agent) + du₃.

**Related inscriptions.** ETCSRI Šulgi 14 (Q001656, RIME 3/2.01.02.014) is a Nin-MAR.KI inscription of Šulgi that also ends with e₂-munus-gil-sa-ka-ni mu-na-du₃, but it calls her "beautiful woman, first-born daughter of Nanše" instead of "his lady". ETCSRI Q001760 (Šulgi 2032) is a dedication to Nin-MAR.KI "lady of the E-munus-gilsa" by Ur-Ninĝirsu. These are different inscriptions, not variants of this one.

**Date.** No year name on the tablet. CDLI dates it only to Šulgi's reign (Šulgi.00.00.00). Šulgi reigned 2092-2045 BC (MC; Sallaberger & Schrakamp 2015). Which year of his reign the building belongs to is [not verified].

**Numbers / metrology.** None.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ETCSRI composite Q000967 found and compared. B: ATF kept verbatim; the exemplar matches the composite. C: nin-a-ni and the temple name checked against ETCSRI lemmas; reading of MAR in the goddess's name left open. D: ergative -ke₄ explained. E: no year name; reign dates in MC. F: no numbers. G: no disagreement found beyond the conventional reading Nin-MAR.KI. H: unverified points marked.


## P232240 — RIME 3/1.01.06.04, ex. 423
- CDLI: https://cdli.earth/artifacts/232240 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/232240)
- One-line description: Clay cone of Ur-Bau (Ur-Baba), ruler of Lagaš, recording that he built the Eninnu, the temple of Ninĝirsu at Girsu, and restored it.
- Period: Lagash II (ca. 2200-2100 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Official or display (royal/votive)
- Object: cone
- Museum no.: CBS 09124 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Date (CDLI): Ur-Baba.00.00.00
- Publications: RIME 3/1 01.06.04, ex. 423 (primary); FAOS 9/1 p. 145, Urbaba 7 O [1991] (history)
- Images: /workspace/sumerian-tablets/batch12/P232240/P232240.jpg  (_l = lineart, _d = detail photo)
- Selected by: royal/votive draw from batch5/royal_pool2.json (seed 20261221)
- **Category: Royal & Votive Inscriptions**
- **Confidence: High**

### Plain English
```
For Ninĝirsu, the mighty hero of Enlil, Ur-Bau, ruler of Lagaš and child born of Nin-agal, made what is fitting shine for him. He built Ninĝirsu’s Eninnu of the White Anzu, and restored it for him.
```

### Transliteration (CDLI ATF)
```
&P232240 = RIME 3/1.01.06.04, ex. 423 
#atf: lang sux 
# reconstruction 
@object cone 
@surface a 
@column 1 
1. {d}nin-gir2-su 
2. ur-sag kal-ga 
3. {d}en-lil2-la2-ra 
4. ur-{d}ba-ba6 
5. ensi2 
6. lagasz{ki} 
7. dumu tu-da 
8. {d}nin-a2-gal-ka-ke4 
9. nig2-du7-e pa mu-na-e3 
@column 2 
1. e2-ninnu anzu2{muszen}-babbar2-ra-ni 
2. mu-na-du3 
3. ki-be2 mu-na-gi4 
```

### Tentative translation
```
Col. i 1. For Ninĝirsu,
2. the mighty hero
3. of Enlil,
4. Ur-Bau,
5. ruler (ensi₂)
6. of Lagaš,
7. child born
8. of Nin-agal,
9. made what is fitting resplendent for him;
Col. ii 1. his Eninnu-(of-)the-White-Anzu
2. he built for him,
3. (and) restored it for him.
```

### Notes / uncertain words
**Parallel source.** ETCSRI Ur-Bau 04 (Q000884; RIME 3/1.01.06.04 composite; refs/etcsri_txt/Q000884.txt). The ETCSRI metadata lists P232240 among its witnesses (cdli:P232240). The composite reads: 1. {d}nin-ŋir₂-su; 2. ur-saŋ kalag-ga; 3. {d}en-lil₂-la₂-ra; 4. ur-{d}ba-u₂; 5. ensi₂; 6. lagaš{ki}; 7. dumu tud-da; 8. {d}nin-a₂-gal-ka-ke₄; 9. niŋ₂-ul-e pa mu-na-e₃; 10. e₂-ninnu-anzud₂{mušen}-babbar₂-ra-ni; 11. mu-na-du₃; 12. ki-be₂ mu-na-gi₄. CDLI's note "# reconstruction" probably means that the ATF was made from the published edition or a reconstruction rather than freshly read from the photo [not verified]. The photo was not collated.

**Ruler's name.** CDLI/RIME write ur-{d}ba-ba6 (Ur-Baba); ETCSRI writes ur-{d}ba-u₂ (Ur-Bau). This is a spelling convention for the same divine name (Baba/Bau), not a different person. We use "Ur-Bau" as in ETCSRI's designation and give CDLI's "Ur-Baba" as the alternative.

**Scholarly disagreement, col. i 9.** CDLI reads **nig₂-du₇-e** pa mu-na-e₃, "made what is fitting/perfect resplendent"; ETCSRI reads **niŋ₂-ul-e** pa mu-na-e₃, with ul "distant (in time)" — a phrase often rendered "made everlasting things manifest/resplendent". The signs DU₇ and UL can be confused, and we cannot decide from the photo here [not collated]. The sense is the same either way: the ruler "made (things) resplendent" for the god, a stock phrase before the building statement. We keep CDLI's reading in the transliteration (methodology B: no silent corrections) and translate "made what is fitting resplendent", noting ETCSRI's "everlasting".

**Col. i 8.** {d}nin-a₂-gal-ka-ke₄ = Nin-agal + genitive -ak + ergative -e. Nin-agal is presented as the ruler's (divine) mother: "child born of Nin-agal". The ergative marks Ur-Bau as the agent.

**Col. ii 1.** e₂-ninnu anzu₂{muszen}-babbar₂-ra-ni = "his Eninnu of the white Anzu(-bird)", the name of Ninĝirsu's temple at Girsu; -ani 'his' refers to Ninĝirsu.

**Col. ii 3.** ki-be₂ mu-na-gi₄ = literally "he returned it to its place for him", i.e. restored it.

**Numbering note.** FAOS 9/1 (Steible 1991) numbers this inscription "Urbaba 7", while RIME 3/1 numbers it 1.01.06.04. This is a numbering difference between editions, not a disagreement about the text.

**Date.** No year name. The ruler is Ur-Bau of Lagaš II (CDLI: Ur-Baba.00.00.00). Lagaš II is ca. 2200-2100 BC (CDLI period label); no absolute date is offered.

**Numbers / metrology.** None.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ETCSRI composite Q000884 compared, witness confirmed. B: ATF kept verbatim. C: nig₂-du₇-e (CDLI) vs niŋ₂-ul-e (ETCSRI) flagged as a disagreement; Ur-Baba/Ur-Bau noted as spelling convention. D: ergative -ke₄ explained. E: no date formula. F: no numbers. G: FAOS vs RIME numbering noted. H: "# reconstruction" and the collation marked [not verified].


## P329366 — CDLI Literary 000482, ex. 039 (Lipit-Eštar B, l. 42)
- CDLI: https://cdli.earth/artifacts/329366 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/329366)
- One-line description: Round school tablet (lentil) with one line of the praise poem Lipit-Eštar B written on the obverse and repeated on the reverse: "Lipit-Eštar, you are its constant attendant".
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Literary (CDLI: "CUSAS 42: Lipit-Eštar B l. 42 | ETCSL 2.05.05.02 Lipit-Ishtar B ('Tetrad no. 1') (witness) Round tablet, excerpt of Lipit-Esztar B.")
- Museum no.: CUNES 47-11-005 (Cornell University)
- Date (CDLI): none
- Publications: CUSAS 42 624 (primary); Gadotti, Alhena, & Kleinerman, Alexandra, forthcoming (history)
- Images: /workspace/sumerian-tablets/batch12/P329366/P329366.jpg, /workspace/sumerian-tablets/batch12/P329366/P329366_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: literary draw from batch5/lit_pool.json (seed 20261222)
- **Category: Literary**
- Parallel source: ETCSL composition 2.5.5.2, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.2.5.5.2

- **Confidence: High**

### Plain English
```
Both sides of this round school tablet carry the same line. Lipit-Eštar, you are its constant attendant. The reverse is partly broken but repeats the same line.
```

### Transliteration (CDLI ATF)
```
&P329366 = CDLI Literary 000482, ex. 39 
#atf: lang sux 
@tablet 
@obverse 
1-2. {d}li-pi2-it-esz18-dar sag#-us2-bi za-e-me-en 
>>Q000482 042 
@reverse 
1-2. {d#}li-pi2#-[it-esz18-dar] sag-us2-bi za#-e#-[me-en] 
>>Q000482 042 
```

### Tentative translation
```
Obv. 1-2. Lipit-Eštar, you are its constant attendant. (= Lipit-Eštar B, line 42)
Rev. 1-2. [Lipit-Eštar], you are its [constant attendant]. (the same line, repeated)
```

### Notes / uncertain words
**Parallel source.** ETCSL 2.5.5.2, "A praise poem of Lipit-Eštar (Lipit-Eštar B)" (copy saved in ../batch4/refs/etcsl_c.2.5.5.2.txt and etcsl_t.2.5.5.2.txt; the ETCSL site itself did not respond on 2026-12-21). ETCSL lines 41-42: "40. {d}li-pi₂-it-eš₄-tar₂ lugal i₃-si-in{ki}-na lugal ki-en-gi ki-uri-me-en 41. nibru{ki}-še₃ dub sar-re-me-en 42. e₂-kur-re e₂ {d}en-lil₂-la₂-še₃ {d}li-pi₂-it-eš₄-tar₂ saĝ us₂-bi za-e-me-en". ETCSL translation 40-50: "Lipit-Eštar, king of Isin, king of Sumer and Akkad, you are the tablet writer of Nibru; Lipit-Eštar, you are the constant attendant of the E-kur, Enlil's house." CDLI's line reference ">>Q000482 042" agrees.

**Lemmas.** ORACC epsd2/literary lemmatization of this tablet (refs/oracc_epsd2_literary_P329366.html, fetched 2026-12-21): Lipiteštar (RN); saŋus '(to be) constant, regular' (saŋ-us₂-bi); zaʾe 'you' + copula -men (za-e-me-en).

**The missing context.** The line on its own does not say what "its" refers to. In the poem, line 42 continues line 41-42 "e₂-kur-re e₂ {d}en-lil₂-la₂-še₃", "for the E-kur, the house of Enlil", so the full sentence is "Lipit-Eštar, you are the constant attendant of the E-kur, Enlil's house" (ETCSL). saĝ-us₂ is literally "one who stands (us₂) at the head (saĝ)", i.e. a constant attendant. On a lentil, a teacher wrote a line and the pupil copied it on the other side; the reverse here is the pupil's copy or the teacher's model [which side is which not verified].

**Spelling.** CDLI writes esz18-dar where ETCSL writes eš₄-tar₂; these are different transliteration conventions for the same sign sequence in the goddess's name.

**Date.** No date. Old Babylonian school text, ca. 1900-1600 BC (CDLI). Lipit-Eštar of Isin ruled in the early 20th century BC (MC) [exact reign dates not checked this session].

**Numbers / metrology.** None.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record, ATF and genre comment obtained; ETCSL composite and translation compared; line number 42 confirmed. B: ATF kept verbatim. C: lemmas checked against ORACC epsd2/literary. D: copula -me-en 'you are' recognized. E: no date. F: no numbers. G: no disagreement found; the missing context of "its" supplied from ETCSL and marked as context, not as text on the tablet. H: teacher/pupil sides not verified.


## P247867 — CDLI Literary 000347, ex. 073 (Dumuzid's Dream, ll. 59-82)
- CDLI: https://cdli.earth/artifacts/247867 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/247867)
- One-line description: Old Babylonian literary tablet with Dumuzid's Dream, lines 59-82: Ĝeštin-ana interprets Dumuzid's dream as his capture and death, and Dumuzid sends her up onto a mound to watch for the demons.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Literary (CDLI: "ETCSL 1.04.03 Dumuzi's Dream (witness)")
- Museum no.: CMAA 022-C0002L
- Date (CDLI): none
- Publications: ZA 096 (pp. 1-30) 4-5 (history)
- Images: /workspace/sumerian-tablets/batch12/P247867/P247867.jpg  (_l = lineart, _d = detail photo)
- Selected by: literary draw from batch5/lit_pool.json (seed 20261222)
- **Category: Literary**
- Parallel source: ETCSL composition 1.4.3, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.1.4.3

- **Confidence: Medium** (lines 59-72 clear; lines 73-82 damaged and partly uncertain; reverse not transliterated by CDLI)

### Plain English
```
This tablet preserves part of Dumuzid’s Dream. The sister explains the dream: the demons set fire to it, an owl-lady, perhaps, takes a lamb from the sheepfold, and an evil man will hit his cheek. A falcon takes a sparrow from the reed fence, and the big demon comes down on him from the sheepfold. The churns and cups lie overturned, no milk is poured, Dumuzid is not alive, and the sheepfold is haunted. His hands will be in handcuffs and his arms in fetters. The billy-goats drag their dark beards in the dust, her hair whirls in the sky like a hurricane, the rams scratch the ground, and her fingers scratch her cheeks like a boxwood needle. Then Dumuzid speaks. He tells his sister to go up onto the mound, and perhaps not to go up like an ordinary person, that line uncertain. She is to lacerate her heart and liver, perhaps, and her garment and crotch, then look out from the mound. The last lines are broken: an evil figure who perhaps overturns the mood of people, a barge on the river, wood for the hand and for the neck, and the fate of Dumuzid. No one knows how to undo the wood of the neck. The other side holds another composition that is not transliterated.
```

### Transliteration (CDLI ATF)
```
&P247867 = CDLI Literary 000347, ex. 073 
#atf: lang sux 
@tablet 
$ (requires corrections) 
@obverse 
1. gal5-la2-e izi bi2-ra-ra-am3 
>>Q000347 059 
2. {d}nin-ninna2{muszen}-ta-e ga2 udu-ka sila4 szu ba-ni-ib-ti 
>>Q000347 060 
3. lu2 hul-gal2-e te-zu ma-ra-an-sag3-ge 
>>Q000347 061 
4. sur2-du3{muszen}-e gi dub-ba-an-ka buru5 szu ba-ni-ib-ti 
>>Q000347 062 
5. gal5-la2 gal-e ga2 udu-ta am3-mu-e-re-e11-e11 
>>Q000347 063 
6. {dug}szakir3 i3-dur2-dur2 ga nu-un-de2 an-za-am i3-dur2-dur2 {d}dumu-zi nu-un-ti amasz lil2-la2 am3-du3 
>>Q000347 064 
7. szu-zu szu-du3-a ba-e-dab5 a2-zu a2-la2-e ba-e-la2 
>>Q000347 065 
8. masz2-ud5-da-zu sun4 za-gin3-bi sahar-ra ma-ra-an-gid2-e 
>>Q000347 066 
9. siki-gu10 mar-uru5-gin7 an-na ma-ra-ni10-ni10-e 
>>Q000347 067 
10. udu-utua2-zu a2 gur-gur-ra-bi ki ma-ra-ab-hur-hur-re 
>>Q000347 068 
11. szu-si-gu10 {gesz}bulug taskarin-gin7 te ma-ra-ab-hur-hur-re 
>>Q000347 069 
12. inim-bi ka-ka-na um-ma-da-ga2-ga2 
>>Q000347 070 
13. nin9 du6-da e11-bi2 nin9 du6-da e11#-bi2# 
>>Q000347 071 
14. nin9 du6-da e11-da-zu-ne# 
>>Q000347 072 
15. du6-da lu2-ulu3-gin7 nam-zu-e e3#-da#?-nam#? 
>>Q000347 073 
16.a. sza3-zu bar-zu u3#-mu-e-x-hur? 
>>Q000347 074 
16.b. tug2#-zu# hasz4#-zu# x x x 
>>Q000347 075 
17.a. nin9# du6-da e3-da 
>>Q000347 076 
17.b. nin9# du6-da e3#-da-x-zu#-ne 
>>Q000347 077 
17.c. du6-da igi il2-la#-ab2? 
>>Q000347 078 
18. am3#-ma?-an-gig lipisz bala nam-lu2-ulu3-ke4-ne 
>>Q000347 079 
19. {gesz#}ma2#-gur8 i7-da# am3-ma-an-x x x 
>>Q000347 080 
20. [gesz] szu#-ka x ti#-sze3 nam {d}dumu-zi-da x 
>>Q000347 081 
21. [gesz] gu2#-ka ba-an-pa3 bur2-bur2-bi lu2 nu-zu 
>>Q000347 082 
$ blank space 
@reverse 
$ (another composition, to be done) 
```

### Tentative translation
```
Obv. 1.  (59) ... the demons set fire to it (lit. "strike fire on it").
2.  (60) The owl-lady (?) takes a lamb from the sheepfold.
3.  (61) The evil man will hit your cheek for you.
4.  (62) The falcon takes a sparrow from the reed fence.
5.  (63) The big demon comes down on you from the sheepfold.
6.  (64) The churns lie (overturned), no milk is poured; the drinking cups lie (overturned); Dumuzid is not alive; the sheepfold is made into a haunted place.
7.  (65) Your hands will be seized in handcuffs, your arms bound in fetters.
8.  (66) Your billy-goats will drag their lapis-blue beards in the dust for you.
9.  (67) My hair will whirl about in the sky for you like a hurricane.
10. (68) Your rams will scratch the ground for you with their bent legs.
11. (69) My fingers will scratch (my) cheeks for you like a boxwood needle.
12. (70) When she had put these words in her mouth,
13. (71) "Sister, go up onto the mound! Sister, go up onto the mound!
14. (72) Sister, when you go up onto the mound,
15. (73) on the mound, do not go up like an ordinary person (?) ...
16a.(74) when you have lacerated (?) your heart and your liver,
16b.(75) your garment, your crotch ... ... ...
17a.(76) Sister, go up onto the mound,
17b.(77) Sister, when you go up onto the mound,
17c.(78) look out from the mound!
18. (79) The evil ...?... who overturns the mood (?) of mankind
19. (80) a barge on the river ... ... ...
20. (81) [the wood] of the hand ... for ... the fate (?) of Dumuzid ...
21. (82) [the wood] of the neck has been found (?); no one knows how to undo it."
Rev. (another composition, not transliterated by CDLI)
```

### Notes / uncertain words
**Parallel source.** ETCSL 1.4.3, "Dumuzid's dream", composite text and translation (Wayback Machine copies of etcsl.orinst.ox.ac.uk/section1/c143.htm and tr143.htm, saved refs/etcsl_c143.txt and refs/etcsl_tr143.txt; the live site did not respond on 2026-12-21). CDLI's line references (>>Q000347 059-082) match the ETCSL line numbers. ORACC epsd2/literary has no entry for this tablet (the page returned "does not have the requested item"). CDLI notes "$ (requires corrections)", so the ATF may contain uncorrected readings. The newer edition of the composition (ZA 96, cited by CDLI) was not consulted.

**Speaker.** In ETCSL, lines 56-69 are Ĝeštin-ana (Dumuzid's sister) explaining the dream, and from line 70 Dumuzid answers her. Line 70 of this tablet, "when she had put these words in her mouth", agrees with that change of speaker.

**Lines 59-69 (interpretation of the dream).** ETCSL translates: "The demons will set fire to it (1 ms. has instead: will smash it). The owl (?) taking a lamb from the sheep house is the evil man who will hit you on the cheek ... The falcon catching a sparrow on the reed fence is the big demon coming down from the sheep house. That the churns were lying on their sides, no milk was poured, the drinking cups were lying on their sides, that Dumuzid was dead, and the sheepfold haunted, means your hands will be bound in handcuffs, your arms will be bound in fetters. That your male goats were dragging their dark beards in the dust for you means that my hair will whirl around in the air like a hurricane for you. That your rams were scratching the earth with their thick legs for you means that I shall lacerate my cheeks with my fingernails for you as if with a boxwood needle."

- Line 59 begins mid-sentence on this tablet; the start of the sentence (about the shepherd's stick, ETCSL 58) is not on the preserved part.
- Line 60: CDLI {d}nin-ninna₂{muszen}-ta-e; ETCSL "{d}nin-ninna₂{muszen}-ta-e". ETCSL translates "owl (?)" with a query. The bird identification is uncertain. -ta 'from'.
- Line 63: CDLI am₃-mu-e-re-e₁₁-e₁₁ 'comes down on you'; ETCSL notes a variant "am₃-[ma]-ra-ed₂" ('comes out').
- Line 64: CDLI {d}dumu-zi nu-un-ti "Dumuzid does not live", matching ETCSL "Dumuzid was dead".
- Line 67: CDLI ma-ra-ni₁₀-ni₁₀-e; ETCSL writes "ma-ra-ninni₂-e" — a transliteration convention for the same verb niĝin/ni₁₀ 'circle'.

**Lines 71-78.** ETCSL: "Sister, go up onto the mound, sister, go up onto the mound! Sister, when you go up onto the mound, do not go up onto the mound like an ordinary person, but lacerate your heart (1 ms. has instead: your hair) and your liver, lacerate your clothes and your crotch, sister, and then go up onto the mound! Sister, when you go up onto the mound, look out from onto the mound!"
- Line 73: CDLI "du6-da lu2-ulu3-gin7 nam-zu-e e3#-da#?-nam#?"; ETCSL "du₆-da lu₂-ulu₃-gin₇ nam-ed₃-da-[nam]". CDLI's nam-zu-e is unclear and the signs are queried. **Scholarly disagreement / reading issue:** if ETCSL's nam-ed₃-da-nam is right, the line is a negative command "do not go up"; CDLI's reading cannot be translated as it stands. We follow ETCSL's sense but mark the line Low. Note also that CDLI writes e11 in lines 71-72 but e3 in 73, 76, 77 — e₁₁ 'go up/down' and e₃ 'go out' are different verbs; the ETCSL composite uses ed₃ throughout. Not collated.
- Lines 74-75: damaged; ETCSL has "ša₃-za bar-za u₃-mu-[ni-hur]" and "tug₂-za haš₄-za u₃-mu-[ni hur]", with ša₃/bar in the locative -za, while CDLI has ša₃-zu bar-zu (possessive -zu).

**Lines 79-82.** ETCSL: "The evil ......, hated by men, ...... a river barge! They hold in their hands the wood to bind the hands, they are identified (?) from the wood to bind the neck -- no man knows how to undo it!"
- Line 79: CDLI "am3#-ma?-an-gig lipisz bala nam-lu2-ulu3-ke4-ne"; ETCSL "am₃-ma ? -an-gig lipiš bal nam-lu₂-ulu₃-[ke₄-ne]". Both are uncertain.
- Line 81: CDLI "[gesz] szu#-ka x ti#-sze3 nam {d}dumu-zi-da x" differs from ETCSL "ĝeš šu-ka šu am₃-mi-[in-du₈]" ("they hold in their hands the wood to bind the hands"). CDLI's line names Dumuzid. Either this manuscript differs, or the reading is wrong [not verified]. Low.
- Line 82: CDLI "[gesz] gu2#-ka ba-an-pa₃ bur₂-bur₂-bi lu₂ nu-zu" matches ETCSL "ĝeš gu₂-ka ba-an-pad₃ bur₂-[bur₂-bi lu₂ nu-zu]".

**Reverse.** CDLI says "(another composition, to be done)", so the reverse text is not available in the ATF and is not translated.

**Date.** No date. Old Babylonian, ca. 1900-1600 BC (CDLI).

**Numbers / metrology.** None.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ETCSL composite and translation compared line by line. B: ATF kept verbatim, including CDLI's queries and the "requires corrections" note. C: bird names and ni₁₀/niĝin spelling noted. D: speaker change at line 70 checked against ETCSL. E: no date. F: no numbers. G: line 73 reading disagreement between CDLI and ETCSL flagged; line 81 divergence flagged. H: damaged lines 73-81 marked Low; reverse not transliterated. Confidence Medium overall.


## P278576 — CDLI Literary 000340, ex. 008 (Inana and Šukaletuda, ll. 1-12, 67-73)
- CDLI: https://cdli.earth/artifacts/278576 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/278576)
- One-line description: Nippur literary tablet with the opening hymn to Inana of "Inana and Šukaletuda" (obverse, ll. 1-12) and, on the reverse, the raven's gardening and the origin of the date palm (ll. 67-73).
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Literary (CDLI: "ETCSL 1.03.03 Inanna and Shukalletuda (witness) Inanna and Shukalletuda")
- Museum no.: N 3551 (Penn Museum)
- Date (CDLI): none
- Publications: Inanna and Shukalletuda 093 An, pl.1 (history)
- Images: /workspace/sumerian-tablets/batch12/P278576/P278576.jpg  (_l = lineart, _d = detail photo)
- Selected by: literary draw from batch5/lit_pool.json (seed 20261222)
- **Category: Literary**
- Parallel source: ETCSL composition 1.3.3, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.1.3.3

- **Confidence: Medium** (heavily restored from the composite; the preserved signs agree with ETCSL)

### Plain English
```
The opening praises Inana. The mistress who holds all the great divine powers is fit for the throne-dais, and Inana stands in the E-ana to be admired. Much of those lines is restored. Then the young woman, holy Inana, went up into the mountains to learn what is evil and what is just, to inspect the Land, and to find out the false and the true. The text asks what one person said to another. The next two lines, about the lady among wild bulls and stags, are broken and uncertain. Later, after a break, an oddity standing up like a leek is something no one had seen. A bird like the raven does a man’s work, making a clod strike up and settle, and strike down and rise. The raven rose from the oddity and climbed a date palm with a hanging cloth, that last detail uncertain.
```

### Transliteration (CDLI ATF)
```
&P278576 = N 3551
#atf: lang sux
#link: def A = Q000340 = Inana and Shu-kale-tuda
@tablet
@obverse
1. in#-nin#-me-gal-gal-la [bara2-ge4 he2-du7]
>>A 1
2. {d#}inana-me-gal-gal-la bara2-ku3#-ge# [si-a]
>>A 2
3. {d#}inana-ke4 e2-an-na-ka u6-di-de3# [gub-ba]
>>A 3
4. u4#-ba lu2-ki-sikil kur-ra ba-e#-[a-e11]
>>A 4
5. ku3# {d}inana-ke4 kur-ra ba-[e-a-e11]
>>A 5
6. [nig2]-erim2# nig2-si-sa2 zu-zu-[de3]
>>A 6
7. [sza3]-kalam#-ma-ka igi kar2-[kar2-de3]
>>A 7
8. [lul zi] pa3#-de3-de3 kur-ra ba-[e-a-il2]
>>A 8
9. [i3-ne-sze3 lu2-u18]-ra a-na na-an#-[du11]
>>A 9
10. [lu2-u18 lu2-u18-ra] a-na na-an-dah
>>A 10
11. [nin-gu10 am-da kur-ur2-ra] x x am-da du7-x
>>A 11
12. [{d}inana dara3-masz kur-bad3-da] [...] am#-da# du7-[du7]
>>A 12
$ n lines broken
@reverse
$ n lines broken
1. [ga-rasz{sar}-gin7 nu-erim2 ba]-gub#-ba-a a-ba-a# igi# [im-mi-in-du8-a]
>>A 67
2. [igi-x i3-ur4-ur4] [x] [im-ma-ni]-mu2#-mu2 mu-gen-[na] [...]
>>A 68
3. [muszen] uga#{muszen#}-gin7# a2-lu2 kig2-[kig2-e]
>>A 69
4. [lag an-sze3] sig3#-ge#-de3 ki-sze3 tusz-u3#-[da]
>>A 70
5. [lag ki-sze3 sig3]-ge-de3 an-sze3 e3-de3-da a-ba-a# [igi im-mi-in-du8-a]
>>A 71
6. [uga{muszen}] nu#-erim2#-ta ba-ra-an#-[zi]
>>A 72
7. [{gisz}giszimmar] tug2-la2-a-sze3 an-na ba-e-x [...]
>>A 73
$ blank
```

### Tentative translation
```
Obv. 1.  (1) The mistress who, possessing all the great divine powers, [is fit for the throne-dais],
2.  (2) Inana who, possessing all the great divine powers, [is filled with] the holy throne-dais,
3.  (3) Inana, [standing] in the E-ana to be admired,
4.  (4) — at that time the young woman went up into the mountains,
5.  (5) holy Inana went up into the mountains.
6.  (6) To learn what is evil and what is just,
7.  (7) to inspect the heart of the Land,
8.  (8) to find out the false and the true, she rose up into the mountains.
9.  (9) [Now,] what did [one person] say to another?
10. (10) What did [one person] add to [another]?
11. (11) [My lady, among the wild bulls at the foot of the mountains,] ... with the wild bulls ...
12. (12) [Inana, among the stags in the high mountains,] [...] ... with the wild bulls ...
(n lines broken)
Rev. (n lines broken)
1. (67) [Like a leek, an oddity] standing up — who [had ever seen] it?
2. (68) ... gathers (?) ... it made grow ... a normal one (?) went ...
3. (69) a bird like the raven, doing the work of a man,
4. (70) making [the clod] strike upwards and settle down on the ground,
5. (71) making [the clod] strike down to the ground and rise up — who [had ever seen] it?
6. (72) [The raven] rose up from the oddity,
7. (73) and climbed up to [the date palm] with the hanging cloth (?) ...
```

### Notes / uncertain words
**Parallel source.** ETCSL 1.3.3, "Inana and Šukaletuda", composite text and translation (Wayback Machine copies of etcsl.orinst.ox.ac.uk/section1/c133.htm and tr133.htm, saved refs/etcsl_c133.txt and refs/etcsl_tr133.txt). CDLI links the tablet to "Q000340 = Inana and Shu-kale-tuda", and the line references >>A 1-12 and >>A 67-73 match ETCSL line numbers. The publication cited by CDLI, Volk's edition "Inanna und Šukaletuda" (1995), was not consulted. ORACC epsd2/literary has no entry for this tablet. Much of the text is restored in square brackets by CDLI from the composite; restorations are translated in brackets.

**Obverse, lines 1-10.** ETCSL: "The mistress who, having all the great divine powers, deserves the throne-dais; Inana, who, having all the great divine powers, occupies a holy throne-dais; Inana, who stands in E-ana as a source of wonder -- once, the young woman went up into the mountains, holy Inana went up into the mountains. To detect falsehood and justice, to inspect the Land closely, to identify the criminal against the just, she went up into the mountains. -- Now, what did one say to another? What further did one add to the other in detail?"
- lu₂-ki-sikil 'young woman' refers to Inana.
- Lines 9-10 are a refrain ("now, what did one say to another? what did one add to the other?").

**Obverse, lines 11-12.** ETCSL composite: "11. nin-ĝu₁₀ am-da kur ur₂-ra an-da ? -gub me šu am₃-du₇-du₇ 12. {d}inana taraḫ-maš [kur] bad₃-da ? an-da ? -gub me šu am₃-du₇-du₇", translated "My lady stands among wild bulls at the foot of the mountains, she possesses fully the divine powers. Inana stands among stags in the mountain tops, she possesses fully the divine powers." CDLI's traces "am-da du7-x" and "am#-da# du7-[du7]" fit "me šu am₃-du₇-du₇" only partly: CDLI reads am-da where ETCSL has am₃-. **Reading difference:** CDLI's reading on this tablet may be a variant or a misreading; not collated [not verified]. Translated with ETCSL's sense but marked Low.

**Reverse, lines 67-73.** ETCSL: "A plant growing in a plot like a leek, an oddity standing up (1 ms. has instead: sticking up) like a leek stalk -- who had ever seen such a thing before? 1 line unclear That a bird like the raven, performing the work of man, should make the counterweight blocks of the shadouf bump up and settle down; that it should make the counterweight blocks of the shadouf bump down and rise up -- who had ever seen such a thing before? Then the raven rose up from this oddity, and climbed up it -- a date palm! -- with a harness."
- nu-erim₂: ETCSL translates "an oddity". The word usually means "enemy, evil"; its sense here is unusual. We follow ETCSL's "oddity" [not verified].
- Lines 70-71: lag 'clod, lump'. ETCSL interprets the lag as the counterweight blocks of a shadouf (a water-lifting device), because the raven is doing garden work. The literal sense is "making the clod strike up and sit down / strike down and come up". We keep the literal wording and note ETCSL's interpretation.
- Line 73: ETCSL "{ĝeš}ĝišnimbar tuba x (TUG₂)-la₂-a-še₃ an-na ba-e-a-ed₃"; CDLI "[{gisz}giszimmar] tug2-la2-a-sze3". ĝišnimbar and ĝišimmar are both readings of the date-palm sign. tug₂-la₂ is unclear; ETCSL renders "with a harness". Low.

**Story context.** In the composition, Enki instructs a raven, which plants something that grows into the first date palm; later the gardener Šukaletuda finds Inana asleep and rapes her, and Inana takes revenge. Lines 67-73 belong to the raven episode [summary from ETCSL; the plot details beyond the translated lines are not re-checked].

**Date.** No date. Old Babylonian Nippur, ca. 1900-1600 BC (CDLI).

**Numbers / metrology.** None.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ETCSL composite and translation compared. B: ATF kept verbatim; restorations kept in brackets. C: nu-erim₂ 'oddity', lag, and tug₂-la₂ noted as uncertain. D: refrain lines 9-10 recognized. E: no date. F: no numbers. G: lines 11-12 CDLI "am-da" vs ETCSL "am₃-" flagged; ETCSL's shadouf interpretation of lag noted. H: low-confidence lines marked.


## P113415 — MVN 02, 116
- CDLI: https://cdli.earth/artifacts/113415 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/113415)
- One-line description: Girsu wool record: a balance (remainder) of 12 talents 15 minas 16 shekels of wool held by Dudu, month 11 of the year "Anšan was destroyed" (Šulgi 34).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: MAH 16377 (Musée d'Art et d'Histoire, Geneva, Switzerland)
- Date (CDLI): Šulgi.34.11.00
- Publications: MVN 2 116 (primary)
- Images: /workspace/sumerian-tablets/batch12/P113415/P113415.jpg, /workspace/sumerian-tablets/batch12/P113415/P113415_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 1
- **Category: Textiles; Accounts & Inventories**
- **Confidence: High**

### Plain English
```
Twelve talents, 15 minas, and 16 shekels of wool, the balance carried over for Dudu, are on hand with him. The month is Harvest, the eleventh month at Girsu. The year is the one in which Anšan was destroyed, the 34th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P113415 = MVN 02, 116 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) 2(asz) gu2 1(u) 5(disz) ma-na 1(u) 6(disz) gin2 siki 
2. si-i3-tum 
3. du-du 
4. i3-da-gal2 
@reverse 
1. iti sze-sag11-ku5 
2. mu an-sza-an{ki} ba-hul 
```

### Tentative translation
```
Obv. 1. 12 talents 15 minas 16 shekels of wool (siki),
2. the balance (carried over) (si-i₃-tum)
3. of/for Dudu
4. is on hand with him (i₃-da-ĝal₂).
Rev. 1. Month: Harvest (še-saĝ₁₁-ku₅; Girsu month 11).
2. Year: "Anšan was destroyed" (= Šulgi 34).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P113415.html, fetched 2026-12-21): gun 'a unit of weight, talent'; mana 'mina'; giŋ 'shekel'; siki 'wool, fleece'; situm 'balance (of a settled account)'; Dudu (PN); ŋal 'be' (i₃-da-ĝal₂); itud 'month'; Ezemšesagkud (MN); mu 'year'; Anšan (SN); hulu 'bad' (ba-hul 'was destroyed'). ePSD2 glossary: situm, wr. si-i₃-tum, "balance (of a settled account)" (refs/epsd_summary_situm.txt).

**Numbers and weight.** Ur III weight system (metrology.md): 60 gin₂ = 1 ma-na, 60 ma-na = 1 gu₂. Place values: 1(u) 2(aš) = 10 + 2 = 12 talents; 1(u) 5(diš) = 15 minas; 1(u) 6(diš) = 16 shekels. In shekels: 12 × 3600 = 43,200; + 15 × 60 = 900; + 16 = 44,116 shekels. Modern value ≈ 12 × 30 kg + 15 × 0.5 kg + 16 × 8.33 g ≈ 360 + 7.5 + 0.133 ≈ **367.6 kg** of wool (reader's aid only). No total is written, so there is nothing to recompute.

**Lines 2-4.** si-i₃-tum is the balance left after an account was settled, carried forward to the next account. i₃-da-ĝal₂ = "is available with (him)", the standard phrase for goods held by a person in balanced accounts. Dudu is a common Girsu name; which Dudu is meant is [not verified]. Line 3 has no case marker, so "of Dudu" vs "owed by Dudu" is not explicit; "held by Dudu" follows i₃-da-ĝal₂.

**Month.** še-saĝ₁₁-ku₅ "Harvest" is month 11 at Girsu (year-names.md, calendars: "11 at Girsu"; CDLI Ur III month table, Girsu column). CDLI's date field (…11.00) agrees.

**Year.** The tablet's wording "mu an-ša-an{ki} ba-hul" = CDLI wiki Šulgi 34c, "mu an-ša-an{ki} ba-hul", "Year: Anšan was destroyed" (../batch6/refs/wiki_year_names_shulgi.txt). The following years are 35 "mu us₂-sa an-ša-an{ki} ba-hul" and 36a "… mu us₂-sa-bi"; since this tablet has no us₂-sa, they are excluded. CDLI's date field (Šulgi.34) agrees. Šulgi 34 ≈ 2059 BC (MC; Šulgi 2092-2045 MC, Sallaberger & Schrakamp 2015).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; place values checked (12, 15, 16). C: si-i₃-tum checked in ePSD2. D: i₃-da-ĝal₂ interpreted as "on hand with him". E: year from tablet wording = Šulgi 34c, CDLI agrees; MC date given. F: weight converted in native units, ≈ 367.6 kg. G: no disagreement. H: identity of Dudu marked [not verified].


## P110388 — HSS 04, 115
- CDLI: https://cdli.earth/artifacts/110388 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/110388)
- One-line description: Silver brought into the palace at Ga'eš from Lu-Ninšubur, son of Lu-Baba: half a mina plus a quarter (shekel), minus 5 grains; month ezem-{d}Dumuzi, year "Amar-Suen destroyed Urbilum" (Amar-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello) (CDLI; the transaction is located at Ga'eš)
- Genre: Administrative (CDLI catalogue note: "SM catalogue: receipt for silver; e2.gal.la ba.an.ku4; in gaesh")
- Museum no.: SM 1899.02.301 (Harvard Museum of the Ancient Near East, Harvard University, Cambridge, Massachusetts, USA)
- Dimensions: 43.0 x 36.0 x 18.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.02.06.00
- Publications: STH 2 = HSS 4 115 (primary); RA 057 (pp. 193-200) 193 27 (history)
- Images: /workspace/sumerian-tablets/batch12/P110388/P110388.jpg, /workspace/sumerian-tablets/batch12/P110388/P110388_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 2
- **Category: Metals; Receipts & Transactions**
- **Confidence: Medium-high** (text clear; the size of the fraction igi-4-gal2 is interpreted)

### Plain English
```
Half a mina and a quarter shekel of silver, minus 5 grains, from Lu-Ninšubur son of Lu-Baba, was brought into the palace at Ga'eš. The month is the Festival of Dumuzi, month 6. The year is the one in which King Amar-Suen destroyed Urbilum, his 2nd year.
```

### Transliteration (CDLI ATF)
```
&P110388 = HSS 04, 115
#atf: lang sux
@tablet
@obverse
1. 1/2(disz) ma-na igi-4(disz)-gal2 la2 5(disz) sze ku3
2. ki lu2-{d}nin-szubur dumu lu2-{d}ba-ba6-ta
3. e2-gal-la ba-an-kux(KWU147)
@reverse
1. sza3 ga-esz{ki}
$ blank space
2. iti# ezem#-{d}dumu-zi
3. mu {d}amar-{d}suen lugal-e ur-bi2-lum{ki} mu-hul
```

### Tentative translation
```
Obv. 1. 1/2 mina (and) 1/4 (shekel) minus 5 grains of silver
2. from Lu-Ninšubur, son of Lu-Baba,
3. was brought into the palace,
Rev. 1. in Ga'eš.
2. Month: Festival of Dumuzi (ezem-{d}Dumuzi; month 6).
3. Year: "Amar-Suen, the king, destroyed Urbilum" (= Amar-Suen 2).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P110388.html, fetched 2026-12-21): mana 'mina'; igi 'eye' + n + ŋal (igi-4-gal₂); lal 'less (= minus sign)'; še 'barley' (here the grain weight); kug 'metal, silver'; ki 'place' (ki PN-ta 'from PN'); Luninšubur (PN); dumu 'child, son'; LuBaba (PN); egal 'palace' (e₂-gal-la 'in(to) the palace'); kur 'enter, be brought in' (ba-an-kurₓ); šag 'heart' (ša₃ 'in'); Gaeš (SN); itud 'month'; Ezemdumuzida (MN); Amarsuenak (RN); lugal 'king'; Urbilum (SN); hulu 'bad' (mu-hul 'destroyed').

**Amount.** Ur III weight system (metrology.md): 1 ma-na = 60 gin₂, 1 gin₂ = 180 še. 1/2(diš) ma-na = 30 shekels.
**Place-value / unit question for igi-4(diš)-gal₂.** igi-n-gal₂ means "1/n". In silver notations igi-4-gal₂ normally means 1/4 shekel, as in the batch-1 example "1(diš) gin₂ igi-4(diš)-gal₂ 1(u) 1(disz) še ku₃-babbar", where it stands between shekels and grains (/workspace/sumerian-tablets/translations.md). Here it follows the mina directly, with no shekel number, which fits the same reading: 1/2 mina + 1/4 shekel − 5 še. A reading as 1/4 mina (15 shekels) is less likely but cannot be excluded from the notation alone [not verified]. We follow 1/4 shekel.
- In grains: 30 × 180 = 5,400; + 45 = 5,445; − 5 = 5,440 še = 30 2/9 shekels.
- Modern value ≈ 5,440 × 0.046 g ≈ **250 g** of silver (reader's aid). If igi-4-gal₂ were 1/4 mina, the amount would be 45 shekels − 5 še ≈ 375 g.
- "la₂ 5(diš) še" = "minus 5 grains": the silver was weighed 5 grains short of the round amount.

**Lines 2-3.** ki PN-ta 'from PN'. e₂-gal-la ba-an-kur₉ "was brought into the palace" (kur₉ 'enter'; CDLI writes the sign as kux(KWU147), a non-standard sign code). The passive sense is contextual: the verb is intransitive "enter" with the silver as subject.

**Rev. 1.** ša₃ ga-eš{ki} "in Ga'eš". Ga'eš was the cult place of Nanna near Ur, with a palace; the tablet is catalogued under Girsu, perhaps because of its museum collection or publication [not verified].

**Month.** ezem-{d}dumu-zi "Festival of Dumuzi". The CDLI Ur III month table (../batch7/refs/ur3months.html) has a row "ezem-{d}dumu-zi" with the value 06 in the Girsu columns, which agrees with CDLI's date field (…06.00). Month 6.

**Year.** Tablet wording "mu {d}amar-{d}suen lugal-e ur-bi₂-lum{ki} mu-hul" = CDLI wiki Amar-Suen 2a, "Year: 'Amar-Suen, the king, destroyed Urbilum'" (../batch6/refs/wiki_amar-suen_year-names.txt). 3a is "mu us₂-sa {d}amar-{d}suen lugal-e ur-bi₂-lum{ki} mu-hul"; this tablet has no us₂-sa. CDLI (Amar-Suen.02) agrees. Amar-Suen 2 ≈ 2043 BC (MC; Amar-Suen 2044-2036 MC, Sallaberger & Schrakamp 2015).

**Scholarly disagreement.** None found in the sources checked; the igi-4-gal₂ unit is our interpretation (see above).

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; place values checked. C: igi-4-gal₂ read as 1/4 shekel on the basis of a parallel notation; alternative noted. D: ba-an-kur₉ rendered as passive "was brought in". E: year from tablet wording = AS 2a; CDLI agrees; MC date. F: amount computed in še; ≈ 250 g. G: unit question flagged. H: Girsu provenience vs Ga'eš location marked [not verified].


## P292088 — BPOA 07, 1792
- CDLI: https://cdli.earth/artifacts/292088 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/292088)
- One-line description: Umma record of flour (eša, dabin, zid₂-sig₁₅) issued for cultic purposes — the "place of An", the lustration of the balaĝ instrument, and the king's šu-ak — at the "festival of the third day" (?), as regular offerings from Ur-Šulpae; year "Šašrum was destroyed".
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 02810 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 47.0 x 38.0 x 20.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.06.00.00
- Publications: CBCY 3 p. 119, NBC 02810 (citation); BPOA 7 1792 (primary)
- Images: /workspace/sumerian-tablets/batch12/P292088/P292088.jpg, /workspace/sumerian-tablets/batch12/P292088/P292088_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 3
- **Category: Offerings & Cult**
- **Confidence: Medium** (quantities clear; several cult terms uncertain; year ambiguous)

### Plain English
```
Flour was issued as regular offerings from Ur-Šulpae. Three ban of eša flour and 3 ban of dabin flour went for the place of An. One ban 5 sila of each went for the washing of the balaĝ instrument, at the festival of the third day, that day uncertain. Five ban of sig flour went for the king’s šu-ak, perhaps, again at that festival. The year is the one in which Šašrum was destroyed, the 42nd year of King Šulgi or the 6th or 7th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P292088 = BPOA 7, 1792 
#atf: lang sux 
@tablet 
@obverse 
1. 3(ban2) esza 
2. 3(ban2) dabin 
3. ki an-na-sze3 
4. 1(ban2) 5(disz) sila3 esza 
5. 1(ban2) 5(disz) sila3 dabin 
6. balag a-tu5-a 
7. ezem 3(disz)-a-ba 
@reverse 
1. 5(ban2) zi3 sig15 
2. szu-ak lugal 
3. ezem 3(disz)!-a!-ba 
# a! is 5(disz) 
4. szu-a-gi-na 
5. ki ur-{d}szul-pa-e3-ta 
6. mu sza-asz-ru{ki} ba-hul 
```

### Tentative translation
```
Obv. 1. 3 ban₂ of eša-flour,
2. 3 ban₂ of dabin-flour,
3. for the ki-an-na ("place of An"),
4. 1 ban₂ 5 sila of eša-flour,
5. 1 ban₂ 5 sila of dabin-flour,
6. (for) the lustration (a-tu₅-a) of the balaĝ (drum/harp),
7. at the festival of the third (day?) (ezem 3-a-ba);
Rev. 1. 5 ban₂ of sig₁₅-flour,
2. (for) the king's šu-ak (?),
3. at the festival of the third (day?) (CDLI: the sign is written like 5),
4. regular offerings (šu-a-gi-na),
5. from Ur-Šulpae.
6. Year: "Šašrum was destroyed" (= Šulgi 42 or Amar-Suen 6/7; see notes).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P292088.html, fetched 2026-12-21): eša 'a fine flour'; dabin 'semolina, barley grits'; kiʾana 'a cultic location' (ki-an-na-še₃); sila 'a unit of capacity'; balaŋ 'an instrument, a large drum or harp'; atua 'lustration rite'; ezem 'festival'; zidsig 'a type of flour' (zid₂-sig₁₅); **Šu.ak [00//00] PN** (šu-ak); lugal 'king'; šuagina 'regular supplies'; Uršulpaeak (PN); Šašrum (SN); hulu 'bad'. ePSD2 glossary: eša "a fine flour"; dabin "semolina, barley grits"; šuagina "regular offerings; regular supplies"; atua "lustration rite"; balaŋ "an instrument, a large drum or harp; a song, lament" (refs/epsd_summary_*.txt).

**Quantities.** Ur III capacity (metrology.md): 1 ban₂ = 10 sila, 1 barig = 60 sila, 1 gur = 300 sila.
- 3(ban₂) = 30 sila; 1(ban₂) 5(diš) sila₃ = 15 sila; 5(ban₂) = 50 sila.
- Sum: 30 + 30 + 15 + 15 + 50 = 140 sila = 2 barig 2 ban₂ ≈ 140 l. No total is written on the tablet.
- By commodity: eša 30 + 15 = 45 sila; dabin 30 + 15 = 45 sila; zid₂-sig₁₅ 50 sila.

**Obv. 3.** ki an-na-še₃: ORACC takes ki-an-na as a cultic location, kiʾana. It could also be read literally "for the place of An" [not verified].

**Obv. 6.** balaĝ a-tu₅-a: "the lustration of the balaĝ". The balaĝ was a cult instrument (drum or harp) that received rituals; "lustration" (a-tu₅-a) is a washing rite (ePSD2).

**Obv. 7 / Rev. 3.** ezem 3(diš)-a-ba: CDLI notes on Rev. 3 that "a!" (the corrected sign) "is 5(diš)", i.e. the scribe wrote a 5 there, and CDLI emends it to 3 by comparison with Obv. 7. The phrase is tentatively rendered "at the festival of the third (day)"; the exact meaning of -a-ba here is [not verified]. 

**Rev. 2.** šu-ak lugal: ORACC lemmatizes šu-ak as a personal name (Šu.ak PN). That is unlikely next to "lugal": a personal name followed by "king" makes poor sense, and the line parallels the purpose phrases in Obv. 3 and 6. We read it as a term šu-ak 'hand-making'(?), perhaps a preparation or offering connected with the king [meaning not verified]. **Disagreement:** ORACC automatic lemma (PN) vs our reading as a cult term; we do not follow the automatic lemma (methodology C: automatic lemmas are hints only).

**Rev. 4.** šu-a-gi-na "regular offerings" (ePSD2), describing the whole issue.

**Year — CDLI date mismatch / ambiguity.** The tablet's wording is "mu ša-aš-ru{ki} ba-hul", "Šašrum was destroyed". CDLI dates the tablet to **Amar-Suen 6**. The CDLI wiki lists:
- Šulgi 42b: "mu lugal-e ša-aš-ru-um{ki} mu-hul", "The king destroyed Šašrum"; year-names.md records the short form "mu sza-asz-ru{ki} ba-hul" as **Šulgi 42** (P121545).
- Šulgi 43a: "mu us₂-sa ša-aš-ru-um{ki} ba-hul".
- Amar-Suen 6b: "mu {d}amar-{d}suen lugal-e ša-aš-ru-um{ki} a-ra₂ 2(diš)-kam u₃ šu-ru-ud-hu-um{ki} mu-hul", "destroyed Šašrum for the second time and Šurudhum".
- Amar-Suen 7a: "mu us₂-sa ša-aš-ru-um{ki} ba-hul", "Year after: Šašrum was destroyed".
**Scholarly disagreement / dating:** the short form without us₂-sa fits Šulgi 42 best (year-names.md), but a short form of Amar-Suen 6 (omitting "for the second time") cannot be fully excluded, and CDLI gives AS 6. We prefer Šulgi 42 on the basis of year-names.md, but mark the year as uncertain (Medium-low) without prosopography. Šulgi 42 ≈ 2051 BC MC; Amar-Suen 6 ≈ 2039 BC MC (Sallaberger & Schrakamp 2015).

**No month** is written.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record, ATF and catalogue data obtained; ORACC lemmas checked. B: ATF verbatim, including CDLI's collation note on Rev. 3. C: šu-ak treated as a term, not the PN of the automatic lemma; flagged. D: purpose phrases with -še₃ recognized. E: year ambiguity Šulgi 42 vs Amar-Suen 6/7 explained; CDLI date not followed without qualification. F: quantities summed: 140 sila. G: disagreement on date and on šu-ak flagged. H: ki-an-na, ezem 3-a-ba and šu-ak marked [not verified].


## P137631 — UET 3, 1306
- CDLI: https://cdli.earth/artifacts/137631 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/137631)
- One-line description: Damaged Ur fish record: suhur-fish and saĝ-kur fish on days 15 and 16, "fresh fish" of Suen (?), from a field, conveyed by En-Nanna-ar-ide (?); month ezem-{d}Ninazu, day 16, year after "the great wall was built" (Ibbi-Suen 7).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Ur (mod. Tell Muqayyar)
- Genre: Administrative
- Museum no.: UM 47-29-371 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Date (CDLI): Ibbi-Suen.07.06.16 (us2 year)
- Publications: UET 3 1306 (primary)
- Images: /workspace/sumerian-tablets/batch12/P137631/P137631.jpg, /workspace/sumerian-tablets/batch12/P137631/P137631_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 4
- **Category: Fish & Fishing (?)**
- **Confidence: Low** (several lines damaged; quantities lost)

### Plain English
```
This fish record is damaged. On day 15 there were suhur fish, the number broken. On day 16 there were saĝ-kur fish and fresh fish, perhaps of Suen. They came from a field whose name is broken, perhaps a field of poplars, via En-Nanna-ar-ide, that name uncertain. The month is the Festival of Ninazu, day 16. The year is the year after the great wall was built, the 7th year of King Ibbi-Suen.
```

### Transliteration (CDLI ATF)
```
&P137631 = UET 3, 1306 
#atf: lang sux 
@tablet 
@obverse 
1. [x] ku6# suhur sig 
2. u4 1(u) 5(disz)-kam 
3. [x] ku6# sag-kur2 
4. 1(disz) sag {d}suen#? ku6 duru5 
5. u4 1(u) 6(disz)-kam 
6. x lu2# 
7. a-sza3 da-x-[...] asalx(|GAB.LISZ|)-ta 
8. giri3 en-{d}nanna-ar-i3-de6 
9. iti ezem-{d}nin-a-zu u4 1(u) 6(disz)-kam 
10. mu us2-sa bad3-gal ba-du3 
```

### Tentative translation
```
1. [n] suhur-fish, ... (sig),
2. day 15;
3. [n] saĝ-kur fish,
4. 1 ... Suen (?), fresh fish (ku₆ duru₅),
5. day 16;
6. ... man (?),
7. from the field Da-... [of?] poplars (?),
8. via (under the responsibility of) En-Nanna-ar-ide (?).
9. Month: Festival of Ninazu (ezem-{d}Ninazu), day 16.
10. Year after the year: "The great wall was built" (= Ibbi-Suen 7).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P137631.html, fetched 2026-12-21): kud 'fish' (ku₆); suhur 'carp'; sig '(to be) weak' (sig); ud 'day'; saŋkur 'a fish'; saŋ 'head'; Suen (DN, queried); duru 'wet' (duru₅); lu 'person'; ašag 'field'; Da-X (PN); ŋiri 'via, by means of, under the authority of someone' (ĝiri₃); En.nanna.ar.i₃.de₆ (PN); Ezemninazuk (MN); us 'follow' (us₂-sa); bad 'wall'; gal 'big'; du 'build'. ePSD2: saŋkur, wr. saŋ-kur₂, "a fish"; suhur is part of ab-suḫur "a fish, carp"; duru₅ "(to be) wet" (refs/epsd_summary_saŋkur.txt, suhur, duru5).

**Quantities.** The numbers at the start of lines 1 and 3 are lost ("[x]"), so no total can be checked. Days: 1(u) 5(diš) = 15; 1(u) 6(diš) = 16.

**Line 1.** ku₆ suhur: suhur is a fish, often identified as a carp (ORACC 'carp'). sig after it is unclear: it could be a quality ("thin"?), part of the fish name, or something else. ORACC lemmatizes it as sig 'weak'. [not verified]

**Line 4.** "1(diš) sag {d}suen#? ku6 duru5": sag here may be a counting word for fish [not verified]. {d}suen#? is queried by CDLI. ku₆ duru₅ = "fresh fish" (duru₅ 'wet'); fish could also be dried.

**Line 7.** a-ša₃ da-x-[...] asalₓ(|GAB.LIŠ|)-ta. asalₓ is the poplar (general knowledge [not verified]); "-ta" 'from'. ORACC reads the field name as "Da-X". The field name is damaged.

**Line 8.** ĝiri₃ PN = "via PN, under the responsibility of PN", the conveying official.

**Month.** ezem-{d}nin-a-zu "Festival of Ninazu". At Ur, the CDLI date field gives month 06. In the Drehem calendar ezem-{d}Ninazu is month 5 (year-names.md); the Ur calendar follows the Drehem pattern with some shifts, so the Ur number 6 is taken from CDLI [not verified from a month table].

**Year.** Tablet wording "mu us₂-sa bad₃-gal ba-du₃" = "year after the great wall was built". CDLI wiki Ibbi-Suen: 6b "mu {d}i-bi₂-{d}suen lugal uri₂{ki}-ma-ke₄ nibru{ki} uri₂{ki}-ma-ke₄ bad₃ gal-bi mu-du₃" ("built for Nippur and Ur their great walls"); 7 "mu us₂-sa bad₃ gal nibru{ki} ba-du₃" ("Year after: The great city wall of Nippur was built"); 8 "mu us₂-sa bad₃ gal ba-du₃ us₂-sa-bi" (../batch5/refs/wiki_year_names_ibbi-suen.txt). year-names.md lists "mu bad₃-gal ba-du₃" (without us₂-sa) as Ibbi-Suen 6. With us₂-sa and without us₂-sa-bi, this tablet's form matches Ibbi-Suen 7. CDLI (Ibbi-Suen.07, us2 year) agrees. Ibbi-Suen 7 ≈ 2020 BC (MC; Ibbi-Suen 2026-2003 MC, Sallaberger & Schrakamp 2015).

**Scholarly disagreement.** None found; the damaged readings are the main uncertainty.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; days 15 and 16 checked; quantities lost. C: fish terms checked in ePSD2; sig and sag left open. D: ĝiri₃ 'via' recognized. E: year from tablet wording = IS 7; CDLI agrees; MC date. F: no total possible. G: no disagreement. H: damaged lines marked Low; month number from CDLI.


## P132030 — Tavolette 245
- CDLI: https://cdli.earth/artifacts/132030 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/132030)
- One-line description: Drehem receipt for one fattened, fine-quality fat-tailed sheep that died on day 7, from Tahiš-atal, received by Šulgi-irimu; month u₅-bi₂-gu₇, year "Huhnuri was destroyed" (Amar-Suen 7).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: MAT 358 (Museo di Antichità di Torino, Turin, Italy)
- Date (CDLI): Amar-Suen.07.03.07
- Publications: TCND 358 (history); Boson, TCS 245 (primary)
- Images: /workspace/sumerian-tablets/batch12/P132030/P132030.jpg, /workspace/sumerian-tablets/batch12/P132030/P132030_d.jpg, /workspace/sumerian-tablets/batch12/P132030/P132030_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 5
- **Category: Livestock; Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Šulgi-irimu received from Tahiš-atal one fattened fat-tailed sheep of fine quality that died on day 7. The month is u-bi-gu, the third month at Drehem. The year is the one in which Huhnuri was destroyed, the 7th year of King Amar-Suen. The edge counts 1 animal.
```

### Transliteration (CDLI ATF)
```
&P132030 = Tavolette 245 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) gukkal niga saga 
2. ba-usz2 u4 7(disz)-kam 
3. ki tah-sza-tal-ta 
4. {d}szul-gi-iri-mu 
@reverse 
1. szu ba-ti 
$ 1 line blank 
2. iti u5-bi2-gu7 
3. mu hu-uh2-nu-ri{ki} ba-hul 
@left 
1. 1(disz) 
```

### Tentative translation
```
Obv. 1. 1 fat-tailed sheep (gukkal), fattened (niga), fine quality (saga),
2. (which) died, day 7,
3. from Tahiš-atal,
4. Šulgi-irimu
Rev. 1. received.
2. Month: u₅-bi₂-gu₇ (Drehem month 3).
3. Year: "Huhnuri was destroyed" (= Amar-Suen 7).
Left edge 1. 1 (animal).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P132030.html, fetched 2026-12-21): gukkal 'fat-tailed sheep'; niga '(to be) fattened'; sag '(to be) rare, precious' (saga, sag₁₀ 'good, fine'); uš 'die' (ba-uš₂); ud 'day'; ki 'place'; Tahišatal (PN); Šulgiririŋu (PN, {d}šul-gi-iri-mu); šu 'hand' + teŋ (šu ba-ti 'received'); Ezemubiguk (MN); Huhnuri (SN); hulu 'bad'.

**Numbers.** 1(diš) = 1; day 7(diš) = 7. The left edge repeats the count "1", a tally of the animals on the tablet. No total to check.

**Line 1.** gukkal niga saga: "fat-tailed sheep, fattened, of good quality". saga (written sag₁₀) is the quality grade "good, fine".

**Line 2.** ba-uš₂ "it died / (was) dead". Dead-animal receipts of this kind belong to the Drehem administration that processed animals that died in the royal herds (cf. batch5 P123380). 

**Names.** Tahiš-atal (tah-ša-tal) is a Hurrian-type name [not verified]. Šulgi-irimu ({d}šul-gi-iri-ĝu₁₀, "Šulgi is my city") is the receiving official.

**Month.** u₅-bi₂-gu₇ is Drehem month 3 before Šu-Suen 3 (year-names.md, calendars; CDLI wiki month list "u₅-bi₂(mušen)-gu₇, 'ubi(bird) Feast'"). CDLI's date field (…03.07) agrees.

**Year.** Tablet wording "mu hu-uh₂-nu-ri{ki} ba-hul" = short form of CDLI wiki Amar-Suen 7b, "mu {d}amar-{d}suen lugal-e bi₂-tum-ra-bi₂-um{ki} i₃-ab-ru{ki} ma-da ma-da-bi u₃ hu-uh₂-nu-ri{ki} mu-hul", "Amar-Suen, the king, destroyed Bitum-rabium, Jabru, their territories and Huhnuri" (../batch6/refs/wiki_amar-suen_year-names.txt; year-names.md). 8a would be "mu us₂-sa hu-uh₂-nu-ri{ki} ba-hul"; this tablet has no us₂-sa. CDLI (Amar-Suen.07) agrees. Amar-Suen 7 ≈ 2038 BC (MC; Amar-Suen 2044-2036 MC, Sallaberger & Schrakamp 2015).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; numbers checked. C: saga 'fine quality' checked. D: ba-uš₂ and šu ba-ti interpreted. E: year = AS 7, CDLI agrees; MC date. F: single animal, left-edge tally matches. G: no disagreement. H: Hurrian origin of Tahiš-atal marked [not verified].


## P144025 — SAT 2, 0825
- CDLI: https://cdli.earth/artifacts/144025 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/144025)
- One-line description: Drehem livestock record: oxen, sheep, lambs, ewes, goats and kids (113 animals by the left-edge tally) withdrawn from Abba-saga and taken over by Inta'ea on day 19; month ezem-an-na, year En-mahgal-ana was installed as en of Nanna (Amar-Suen 4).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: YBC 08039 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Date (CDLI): Amar-Suen.04.10.19
- Publications: SAT 2 825 (primary)
- Images: /workspace/sumerian-tablets/batch12/P144025/P144025.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 6
- **Category: Livestock**
- **Confidence: Medium** (structure clear; one animal sign queried; line-item sum differs from the tally by 1)

### Plain English
```
On day 19 Inta'ea took over from Abba-saga 8 oxen, 63 sheep, 6 lambs, 2 ewes, 2 sheep of an uncertain kind, 22 male goats, 5 female goats, and 6 female kids. The edge tally is 113. The month is the Festival of An, the tenth month at Drehem. The year is the one in which En-mahgal-ana was installed as priest of Nanna, the 4th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P144025 = SAT 2, 0825 
#atf: lang sux 
@tablet 
@obverse 
1. 8(disz) gu4 
2. 1(gesz2) 3(disz) udu 
3. 6(disz) sila4 
4. 2(disz) u8 
5. 2(disz) |U8+HUL2|? 
6. 2(u) 2(disz) masz2 
7. 5(disz) ud5 
8. 6(disz) {munus}asz2-gar3 
@reverse 
1. u4 1(u) 9(disz)-kam 
2. ki ab-ba-sa6-ga-ta 
3. in-ta-e3-a 
4. i3-dab5 
5. iti ezem-an-na 
6. mu en-mah-gal-an-na en {d}nanna ba-hun 
@left 
1. 1(gesz2) 5(u) 3(disz) 
```

### Tentative translation
```
Obv. 1. 8 oxen (gu₄),
2. 63 sheep (udu),
3. 6 lambs (sila₄),
4. 2 ewes (u₈),
5. 2 ... sheep (? |U8+HUL2|?),
6. 22 male goats (maš₂),
7. 5 female goats (ud₅),
8. 6 female kids ({munus}aš₂-gar₃);
Rev. 1. day 19:
2. from Abba-saga,
3. Inta'ea
4. took over (i₃-dab₅).
5. Month: Festival of An (ezem-an-na; Drehem month 10).
6. Year: "En-mahgal-ana was installed as en-priest(ess) of Nanna" (= Amar-Suen 4).
Left edge 1. 113.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P144025.html, fetched 2026-12-21): gud 'bull, ox'; udu 'sheep'; sila 'lamb' (sila₄); u 'sheep, ewe' (u₈); for line 5 ORACC gives both u 'ewe' and gukkal 'fat-tailed sheep' for the queried sign |LAGAB×(GUD&GUD)+HUL₂|; maš 'goat'; uzud 'female goat'; ašgar 'female kid'; Abbasaga (PN); Intaʾeʾa (PN, in-ta-e₃-a); dab 'seize, take' (i₃-dab₅); Ezemanak (MN); Enmahgalanak (PN); en 'priest, priestess'; Nanna (DN); huŋ 'hire' (ba-hun 'was installed').

**Numbers.** Place values: 1(geš₂) 3(diš) = 60 + 3 = 63; 2(u) 2(diš) = 22; day 1(u) 9(diš) = 19; left edge 1(geš₂) 5(u) 3(diš) = 60 + 50 + 3 = 113.
**Sum of the lines:** 8 + 63 + 6 + 2 + 2 + 22 + 5 + 6 = 114. The left-edge tally is 113. **The sum is 1 higher than the tally.** Possible reasons: one line is misread (e.g. line 5, whose sign CDLI queries), the tally is misread, or one animal was not counted. Not collated on the photo [not verified]. The tally 113 is the scribe's own total.

**Line 5.** |U8+HUL2|? is queried. ORACC's alternatives (ewe vs fat-tailed sheep) show that the sign is uncertain. It is probably a kind of sheep or ewe, since it stands between ewes and goats.

**Rev. 2-4.** ki Abba-saga-ta 'from Abba-saga'. Abba-saga is the well-known chief official of the Drehem livestock administration under Amar-Suen [not verified this session]. Rev. 3: ORACC takes in-ta-e₃-a as a personal name, Inta'ea, the official who "took over" (i₃-dab₅). Another reading would take in-ta-e₃-a as a verb form "which came out from it/him" [not verified]; we follow ORACC's personal name, which is a known Drehem official name [not verified].

**Month.** ezem-an-na "Festival of An" is Drehem month 10 before Šu-Suen 3 (year-names.md; CDLI month table). CDLI's date field (…10.19) agrees.

**Year.** Tablet wording "mu en-mah-gal-an-na en {d}nanna ba-hun" = CDLI wiki Amar-Suen 4b, "mu en-mah-gal-an-na en-{d}nanna ba-hun-ga₂" (../batch6/refs/wiki_amar-suen_year-names.txt; year-names.md). 5a is "mu us₂-sa en-mah-gal-an-na en-{d}nanna ba-hun"; this tablet has no us₂-sa. CDLI (Amar-Suen.04) agrees. Amar-Suen 4 ≈ 2041 BC (MC; Amar-Suen 2044-2036 MC, Sallaberger & Schrakamp 2015).

**Scholarly disagreement.** None found; the count mismatch is internal to the tablet.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; place values checked (63, 22, 19, 113). C: line 5 sign alternatives noted. D: i₃-dab₅ 'took over'. E: year = AS 4b; CDLI agrees; MC date. F: sum 114 vs tally 113 flagged. G: no external disagreement. H: Inta'ea as PN and Abba-saga's office marked [not verified].


## P211751 — SANTAG 6, 366
- CDLI: https://cdli.earth/artifacts/211751 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/211751)
- One-line description: Umma bread issue: 6 sila of ordinary bread for the dais of Girĝeš, 11 sila for Nin-e'e, 4 sila for Nin-Dalagaš and 8 sila for Gula, total 29 sila of bread, for the tower (anzagar); taken over by Adu. No date.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: Erm 07972 (State Hermitage Museum, St. Petersburg, Russian Federation)
- Date (CDLI): 00.00.00.00 (no date)
- Publications: SANTAG 6 366 (primary)
- Images: /workspace/sumerian-tablets/batch12/P211751/P211751.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 7
- **Category: Offerings & Cult**
- **Confidence: Medium** (quantities and total clear; some names and terms uncertain)

### Plain English
```
Bread was issued for the tower, with no date. Six sila of ordinary bread went for the dais of Girĝeš, 11 sila for Nin-e'e, 4 sila for Nin-Dalagaš, and 8 sila for Gula. The total is 29 sila. Adu took it over.
```

### Transliteration (CDLI ATF)
```
&P211751 = SANTAG 6, 366 
#atf: lang sux 
@tablet 
@obverse 
1. 6(disz) sila3 ninda du 
2. bara2 gir13-gesz{ki} 
3. 1(ban2) 1(disz) sila3 ninda 
4. <{d}nin>-e11-e 
5. 4(disz) sila3 ninda 
6. {d}nin-{d}da-lagasz{ki} 
@reverse 
1. 8(disz) sila3 ninda 
2. {d}gu-la 
$ blank space 
3. szunigin 3(ban2) la2 1(disz) sila3 ninda 
4. an-za-gar3-sze3 
5. [a]-du i3-dab5 
```

### Tentative translation
```
Obv. 1. 6 sila of ordinary bread (ninda du),
2. (for) the dais of Girĝeš;
3. 1 ban₂ 1 sila of bread,
4. (for) <Nin>-e'e;
5. 4 sila of bread,
6. (for) Nin-Dalagaš;
Rev. 1. 8 sila of bread,
2. (for) Gula.
3. Total: 3 ban₂ minus 1 sila of bread,
4. for the tower (anzagar);
5. [A]du took over (i₃-dab₅).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P211751.html, fetched 2026-12-21): sila 'a unit of capacity'; ninda 'bread'; du 'go' (ninda du); barag 'dais, seat'; Girŋeš (SN); Nin.e₁₁.e (DN); Nindalagaš (DN); Gula (DN); šuniŋin 'total'; lal 'less'; anzagar '(fortified) tower'; A.du (PN); dab 'take' (i₃-dab₅). ePSD2: anzagar " (fortified) tower" (refs/epsd_summary_anzagar.txt).

**Quantities and total.** Ur III capacity: 1 ban₂ = 10 sila. Obv. 3: 1(ban₂) 1(diš) sila₃ = 11 sila. Sum: 6 + 11 + 4 + 8 = 29 sila. Total written: 3(ban₂) la₂ 1(diš) sila₃ = 30 − 1 = 29 sila. **The total matches.** ≈ 29 l of bread (reader's aid; bread measured by the volume of flour [not verified]).

**Obv. 1.** ninda du: du after ninda is a common bread quality, usually understood as "ordinary" bread [not verified]. ORACC lemmatizes du as the verb 'go', which is not helpful here.

**Obv. 2.** bara₂ gir₁₃-geš{ki}: bara₂ 'dais, throne-dais' of the place Girĝeš (ORACC SN). Girĝeš is a locality in the Umma province [not verified].

**Obv. 4.** CDLI restores "<{d}nin>-e₁₁-e", i.e. the divine determinative and nin are missing on the tablet. ORACC treats it as the divine name Nin.e₁₁.e.

**Obv. 6.** {d}nin-{d}da-lagaš{ki}: a divine name, "Nin-Dalagaš" (?), with the place name Lagaš inside it. Reading [not verified].

**Rev. 4.** an-za-gar₃-še₃ "for the tower". anzagar is a (fortified) tower; in Umma, towers were also places where offerings or rations were delivered [not verified].

**Rev. 5.** [a]-du: CDLI restores the first sign. ORACC reads the PN A.du.

**Date.** No month or year is written, and CDLI gives 00.00.00.00.

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim, including CDLI's restorations; place values checked. C: ninda du and the divine names noted as uncertain. D: i₃-dab₅ 'took over'. E: no date. F: total 29 sila recomputed and matches. G: no disagreement. H: unverified points marked.


## P124765 — Orient 16, 106 169
- CDLI: https://cdli.earth/artifacts/124765 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/124765)
- One-line description: Umma letter order: "Say to Lugal-zimu: let him release the son of Ur-numun-du"; sealed by the scribe Ur-Šulpae, son of Habaluge.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Letter
- Museum no.: WML 51.63.100 (World Museum Liverpool, Liverpool, UK)
- Date (CDLI): --.--.00.00 (no date)
- Publications: MCS 4 18 11 (history); Orient 16 (pp. 1-110) p. 106 169 (primary); TCS 1 156 (history)
- Images: /workspace/sumerian-tablets/batch12/P124765/P124765.jpg, /workspace/sumerian-tablets/batch12/P124765/P124765_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 8
- **Category: Letters & Orders**
- **Confidence: Medium-high** (short and clear; the sense of šu ... bar is somewhat open)

### Plain English
```
The letter says: to Lugal-zimu, say, let him release the son of Ur-numun-du. The seal names Ur-Šulpae, scribe, son of Habaluge.
```

### Transliteration (CDLI ATF)
```
&P124765 = Orient 16, 106 169 
#atf: lang sux 
@tablet 
@obverse 
1. lugal-zi-mu 
2. u3-na-a-du11 
3. dumu ur-numun-du10 
4. szu he2-sza-bar-re 
@reverse 
$ blank space 
# seal impression 
@seal 1 
1. ur-{d#}szul#-pa#-e3# 
2. dub-sar 
3. dumu ha#-ba#-lu5#-ge2#! 
```

### Tentative translation
```
Obv. 1. To Lugal-zimu
2. say:
3. the son of Ur-numun-du
4. let him release (šu he₂-ša-bar-re)!
Rev. (blank; seal impression)
Seal 1. Ur-Šulpae,
2. scribe,
3. son of Habaluge.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P124765.html, fetched 2026-12-21): Lugalziŋu (PN); dug 'speak' (u₃-na-a-dug₄); dumu 'child, son'; Ur.numun.du₁₀ (PN); šu 'hand'; Uršulpaeak (PN); dubsar 'scribe'; Habaluge (PN). ORACC does not give a lemma for the verb in line 4 in the extracted list.

**Lines 1-2.** The letter formula: PN u₃-na-a-dug₄ "say to PN", literally "when you have said to him". The sender is not named in the text; he is presumably the seal owner, Ur-Šulpae (standard practice for sealed letter orders [not verified for this tablet]).

**Line 4.** šu he₂-ša-bar-re: šu ... bar is a compound verb "to release, let go" (literally "open the hand from"?). The prefix he₂- is the precative/wish "let him", and -ša- probably represents the conjugation prefix with the locative element [analysis not verified]. The object "the son of Ur-numun-du" has no case marker. "Release" may mean release from detention or from an obligation [not verified]. The hand copy (P124765_l.jpg) shows four lines on the obverse and a sketch of the seal on the reverse, consistent with the ATF.

**Seal.** Ur-Šulpae, scribe, son of Habaluge. The copy's seal sketch is partly hatched; CDLI marks several signs as damaged (#).

**Also published as** TCS 1, 156 (Sollberger's edition of Ur III letters), not consulted.

**Date.** No date.

**Numbers / metrology.** None.

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked; hand copy looked at. B: ATF verbatim. C: šu ... bar 'release' given with qualification. D: letter formula and precative he₂- recognized. E: no date. F: no numbers. G: no disagreement. H: sender identity and the nuance of "release" marked [not verified].


## P125102 — OrSP 47-49, 212
- CDLI: https://cdli.earth/artifacts/125102 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/125102)
- One-line description: Umma labour record: 525 work-days of female workers (rated at 30 sila) carrying gi-NE reeds to the fattening sheep house; sealed by Ur-Nisaba; year after "the house of Puzriš-Dagan was built" (Šulgi 40).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: VAT 07053 (Vorderasiatisches Museum, Berlin, Germany)
- Date (CDLI): Šulgi.40.00.00 (us2 year)
- Publications: OrSP 47-49 212 (primary)
- Images: /workspace/sumerian-tablets/batch12/P125102/P125102.jpg, /workspace/sumerian-tablets/batch12/P125102/P125102_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 9
- **Category: Labor & Personnel**
- **Confidence: Medium-high** (clear; meaning of gi-NE uncertain)

### Plain English
```
Five hundred twenty-five woman-days, women of the 30-sila ration class, carried gi-NE reeds to the house of the fattened sheep. Ur-Nisaba sealed the tablet. The year is the year after the house of Puzriš-Dagan was built, the 40th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P125102 = OrSP 47-49, 212 
#atf: lang sux 
@tablet 
@obverse 
1. 8(gesz2) 4(u) 5(disz) geme2 3(ban2) u4 1(disz)-sze3 
2. gi NE ga6-ga2 
3. e2-udu-niga-sze3 
4. kiszib3 ur-{d}nisaba 
@reverse 
1. mu us2-sa e2 puzur4-{d}da-gan ba-du3 
```

### Tentative translation
```
Obv. 1. 525 female workers (geme₂), (of the) 3-ban₂ (ration class), for 1 day,
2. carrying gi-NE reeds,
3. to the house of the fattened sheep (e₂-udu-niga);
4. sealed by (kišib₃) Ur-Nisaba.
Rev. 1. Year after the year: "The house of Puzriš-Dagan was built" (= Šulgi 40).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P125102.html, fetched 2026-12-21): geme 'female worker'; ud 'day'; gi.NE 'reed used for fodder or fuel'; gaŋ 'carry' (ga₆-ĝa₂); eʾuduk 'sheephouse' + niga 'fattened' (e₂-udu-niga); kišib 'cylinder seal'; Urnisabak (PN); us 'follow' (us₂-sa); e 'house'; Puzrišdagan (SN); du 'build'.

**Numbers.** 8(geš₂) 4(u) 5(diš) = 480 + 40 + 5 = 525. 3(ban₂) = 30 sila. u₄ 1(diš)-še₃ = "for 1 day". Labour is counted in worker-days: 525 female worker-days. 525 is a large number for a single day, so it probably means 525 women for one day or an equivalent total of worker-days [not verified].

**geme₂ 3(ban₂).** Female workers are classified by their monthly grain ration; 3 ban₂ = 30 sila per month (cf. metrology.md, ration levels, Gelb 1965). Here the ration class identifies the type of worker.

**Line 2.** gi NE ga₆-ĝa₂: ga₆-ĝa₂ 'carrying' (marû participle). ORACC glosses gi.NE as "reed used for fodder or fuel". The reading of NE here (izi, ne, or bil?) is not given. If it is fodder, carrying it to the fattening sheep house fits well [not verified].

**Line 3.** e₂-udu-niga-še₃ "to the house of fattened sheep", i.e. the fattening shed.

**Line 4.** kišib₃ PN "seal of PN": the sealed receipt of the responsible official.

**Year.** Tablet wording "mu us₂-sa e₂ puzur₄-{d}da-gan ba-du₃" = CDLI wiki Šulgi 40, "mu us₂-sa e₂-|PU₃.ŠA|-iš-{d}da-gan{ki} ba-du₃-a", "Year after the year: The temple of Puzriš-Dagan was built" (../batch6/refs/wiki_year_names_shulgi.txt). Šulgi 39 is the year the temple was built; 41 is "… mu us₂-sa-a-bi" (second year after). CDLI (Šulgi.40, us2 year) agrees. Note that CDLI writes puzur₄ where the wiki uses the sign combination PU₃.ŠA; both stand for the same place name. Šulgi 40 ≈ 2053 BC (MC; Šulgi 2092-2045 MC, Sallaberger & Schrakamp 2015).

**No month** is written.

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; 525 checked. C: gi-NE gloss from ORACC; reading of NE open. D: ga₆-ĝa₂ as participle 'carrying'. E: year = Šulgi 40; CDLI agrees; MC date. F: worker-days; ration class 30 sila. G: no disagreement. H: interpretation of 525 and fodder use marked [not verified].


## P431247 — RIME 4.04.01.02, ex. add074
- CDLI: https://cdli.earth/artifacts/431247 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/431247)
- One-line description: Stamped brick/tablet inscription of Sîn-kāšid, king of Uruk and of the Amnānum, recording that he built his royal palace.
- Period: Early Old Babylonian (ca. 2000-1900 BC)
- Provenience: not listed (ETCSRI gives Uruk for the inscription as a whole)
- Genre: Official or display
- Museum no.: MMUM 1985_527 (Manchester Museum, University of Manchester, Manchester, UK)
- Date (CDLI): Sin-kashid.00.00.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch12/P431247/P431247.jpg  (_l = lineart, _d = detail photo)
- Selected by: royal/votive draw from batch5/royal_pool2.json (seed 20261223), Wave 2
- **Category: Royal & Votive Inscriptions**
- **Confidence: High** (standard formula, matches the ETCSRI composite)

### Plain English
```
Sîn-kāšid, the mighty man, king of Uruk and king of the Amnānum, built the palace of his kingship.
```

### Transliteration (CDLI ATF)
```
&P431247 = RIME 4.04.01.02, ex. add74 
#atf: lang sux 
@tablet 
@obverse 
1. {d}suen-ga-szi-id 
2. nita kal-ga 
3. lugal unu{ki}-ga 
4. lugal am-na-nu-um 
5. e2-gal 
@reverse 
1. nam-lugal-la-ka-ni 
2. mu-du3 
$ blank space
```

### Tentative translation
```
Obv. 1. Sîn-kāšid,
2. the mighty man,
3. king of Uruk,
4. king of the Amnānum,
5. the palace
Rev. 1. of his kingship
2. built.
```
(In English order: "Sîn-kāšid, the mighty man, king of Uruk, king of the Amnānum, built the palace of his kingship.")

### Notes / uncertain words
**Parallel source.** ETCSRI Sîn-kāšid 02 (Q002239, RIME 4.04.01.02 composite; refs/etcsri_txt/Q002239.txt, from the ORACC JSON export saved in Wave 1). The ETCSRI catalogue lists MMUM 1985_527 among the exemplars of this inscription, which is known from a very large number of stamped bricks and clay tablets/cones. The composite reads: 1. {d}suen-ka₃-ši-id; 2. nita kalag-ga; 3. lugal unug{ki}-ga; 4. lugal am-na-nu-um; 5. e₂-gal; 6. nam-lugal-la-ka-ni; 7. mu-du₃. This exemplar matches it word for word. CDLI's designation says "ex. add074" while the ATF header says "ex. add74": the same exemplar number written differently.

**Lemmas (ETCSRI).** Sinkašid (RN); nita 'male' + kalag 'strong'; lugal 'king'; Unug (Uruk); Amnanum (GN); egal 'palace'; namlugal 'kingship'; du 'build'. ePSD2 glossary (refs/epsd_summary_amnanum.txt): Amnanum [1] GN, 16 attestations, OB, wr. am-na-nu-um.

**Lines 1-4.** The royal titulary. "King of the Amnānum" refers to an Amorite tribe; Sîn-kāšid belonged to the Amnānum and ruled Uruk in the early Old Babylonian period [general background, not verified against a handbook this session].

**Lines 5 - rev. 2.** e₂-gal nam-lugal-la-ka-ni = e₂-gal + nam-lugal-ak + ani: "the palace of his kingship", i.e. his royal palace. mu-du₃ = mu- (ventive) + n- (agent) + du₃ 'he built'.

**Object type.** CDLI catalogues the object as a "tablet"; ETCSRI lists the inscription's exemplars as "brick, tablet". The photo (P431247.jpg) was not collated sign by sign.

**Date.** No year name. CDLI dates it only to Sîn-kāšid's reign. The early OB period is given by CDLI as ca. 2000-1900 BC; absolute dates for Sîn-kāšid depend on the chronology chosen and are [not verified] here.

**Numbers / metrology.** None.

**Scholarly disagreement.** None found for the reading. Only the spelling of the king's name differs by convention ({d}suen-ga-szi-id in CDLI ATF vs {d}suen-ka₃-ši-id in ETCSRI).

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ETCSRI composite Q002239 found, and the museum number MMUM 1985_527 confirmed in its exemplar list. B: ATF verbatim; exemplar matches the composite. C: lemmas from ETCSRI; Amnānum checked in ePSD2. D: genitive chain e₂-gal nam-lugal-la-ka-ni explained. E: no year name. F: no numbers. G: no disagreement. H: background on the Amnānum marked [not verified].

## P226845 — RIME 3/2.01.01.05, ex. 03
- CDLI: https://cdli.earth/artifacts/226845 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/226845)
- One-line description: Brick of Ur-Namma of Ur recording that he set up (planted) the "lofty garden" for the god An and built a dais in a pure place for him.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Ur (mod. Tell Muqayyar)
- Genre: Official or display
- Museum no.: BM 119275 (British Museum, London, UK); excavation no. U 03081
- Dimensions: 298.0 x 298.0 x 57.0 mm (H x W x T)
- Date (CDLI): Ur-Namma.00.00.00
- Publications: RIME 3/2 01.01.05, ex. 03 (primary); UET 1 0041b (history); CBI 015 (citation)
- Images: /workspace/sumerian-tablets/batch12/P226845/P226845.jpg, /workspace/sumerian-tablets/batch12/P226845/P226845_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: royal/votive draw from batch5/royal_pool2.json (seed 20261223), Wave 2
- **Category: Royal & Votive Inscriptions**
- **Confidence: High** (matches the ETCSRI composite; only mu-na-gub is open to interpretation)

### Plain English
```
For An, king of the gods, his master, Ur-Namma, king of Ur, set up the lofty garden for him, perhaps planted it, and built a dais in a pure place for him.
```

### Transliteration (CDLI ATF)
```
&P226845 = RIME 3/2.01.01.05, ex. 03
#atf: lang sux 
@object brick 
@surface a 
1. an lugal dingir-re-ne 
2. lugal-a-ni 
3. ur-{d}namma 
4. lugal uri5{ki}-ma-ke4 
5. {gesz}kiri6-mah 
6. mu-na#-gub 
7. bara2 ki sikil#-la# 
8. mu-na-du3#
```

### Tentative translation
```
1. For An, king of the gods,
2. his master,
3. Ur-Namma,
4. king of Ur,
5. the lofty garden (kiri₆-mah)
6. set up (planted?) for him,
7. (and) a dais (in) a pure place
8. built for him.
```

### Notes / uncertain words
**Parallel source.** ETCSRI Ur-Namma 05 (Q000937, RIME 3/2.01.01.05 composite; refs/etcsri_txt/Q000937.txt). The ETCSRI catalogue lists P226845 among the CDLI IDs of this inscription, and BM 119275 (U 03081) among its exemplars, all bricks from Ur. The composite: 1. an lugal diŋir-re-ne; 2. lugal-a-ni; 3. ur-{d}namma; 4. lugal urim₅{ki}-ma-ke₄; 5. kiri₆ mah; 6. mu-na-gub; 7. barag ki sikil-la; 8. mu-na-du₃. This exemplar matches it. Note that the composite writes kiri₆ without the {ŋeš} determinative, while CDLI's ATF has {gesz}kiri6-mah.

**Lemmas (ETCSRI).** An (DN); lugal 'king'; diŋir 'deity'; Urnammak (RN); Urim (SN); kiri 'orchard'; mah 'great'; gub 'stand' (mu-na-gub); barag 'dais'; ki 'place'; sikil 'pure'; du 'build'. ePSD2 glossary (refs/epsd_summary_kirimah.txt): kirimah 'pleasure garden, park', wr. ŋeš kiri₆-maḫ.

**Line 1.** an is written without the divine determinative here, as often in Ur-Namma's inscriptions [not verified as a general statement].

**Lines 5-6.** {gesz}kiri6-mah mu-na-gub: gub is normally intransitive 'to stand'; with the ventive and dative and a transitive sense it is used causatively, 'he made stand, set up' for him. With a garden the verb probably means 'laid out, planted' [interpretation not verified]. Frayne's RIME translation was not consulted.

**Lines 7-8.** bara2 ki sikil-la = barag + ki sikil-a: "a dais (of/in) a pure place". bara₂/barag is the dais or throne-platform of a god (ETCSRI lemma barag 'dais'). mu-na-du₃ 'he built for him'.

**Grammar.** Line 4 lugal uri5{ki}-ma-ke4: ergative -e after the genitive -ak marks Ur-Namma as the agent of both verbs (methodology D).

**Date.** No year name. Ur-Namma reigned 2110-2093 BC (MC; Sallaberger & Schrakamp 2015, via scholarship-review.md §5).

**Numbers / metrology.** None.

**Scholarly disagreement.** None found; the nuance of mu-na-gub ('set up' vs 'planted') is a matter of translation.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ETCSRI composite Q000937 found and P226845 confirmed in its CDLI ID list. B: ATF verbatim. C: kiri₆-mah checked in ePSD2 ('pleasure garden, park'). D: ergative -ke₄ and causative mu-na-gub explained. E: reign dates in MC. F: no numbers. G: no disagreement. H: 'planted' marked as interpretation.

## P278421 — N 3384
- CDLI: https://cdli.earth/artifacts/278421 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/278421)
- One-line description: Small Old Babylonian literary fragment from Nippur with five broken lines, including "... of the Great Mountain ...", "... at your glance, appearing from above ...", "... returning ..." and "... proud, of princeship ..."; composition not identified.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Literary
- Museum no.: N 3384 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Date (CDLI): not listed
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch12/P278421/P278421.jpg  (_l = lineart, _d = detail photo)
- Selected by: literary draw from batch5/lit_pool.json (seed 20261224), Wave 2
- **Category: Literary**
- **Confidence: Low** (fragmentary; composition unidentified)

### Plain English
```
Only five broken lines survive, and the composition is not identified. They mention the Great Mountain, a glance and appearing from above, returning or restoring, and being proud, of princeship. The last line is broken, and so is the back.
```

### Transliteration (CDLI ATF)
```
&P278421 = N 3384 
#atf: lang sux 
@tablet 
@obverse 
1. [...] kur gal-la [...] 
2. [...] igi# du8-za an-ta pa e3 NI [...] 
3. [...] zi-bi gi4 [...] 
4. [...] gaba-gal2 nam-nun#? x [...] 
5. [...] x x [...] 
$ rest broken 
@reverse 
$ broken 
```

### Tentative translation
```
1. [...] of/in the Great Mountain (kur gal) [...]
2. [...] at your glance (igi du₈-za) ... appearing from above (an-ta pa e₃) NI [...]
3. [...] returning/restoring it (zi-bi gi₄) [...]
4. [...] proud/pre-eminent (gaba-gal₂), of princeship (nam-nun) ... [...]
5. [...] ... [...]
(rest broken; reverse broken)
```

### Notes / uncertain words
**Parallel source.** CDLI gives no composite or ETCSL number (genre comment only "Literary; 5 lines"), and no publication. I searched the ORACC ePSD2/literary corpus (JSON export, downloaded 2026-12-21 to a temporary folder) for the distinctive phrases. "gaba-ŋal₂ nam-nun" occurs in the tigi to Nintur (Nintur A, Q000719 = ETCSL 4.26.1), line 20: "nin gaba-ŋal₂ nam-nun an ki-a", "lady, proud one of princeship in heaven and earth". But lines 1-3 of this fragment (kur gal-la, igi du₈-za an-ta pa e₃, zi-bi gi₄) do not match the surrounding lines of Nintur A, so this is **not** an identification, only a shared epithet. The composition remains unidentified [not verified].

**Line 1.** kur gal "the Great Mountain" is a common epithet of Enlil, but it can also mean "great mountain" literally [not verified which applies here].

**Line 2.** igi du₈ "to look, see"; igi du₈-za = "at your looking", with the 2nd person possessive -zu and locative -a. an-ta pa e₃ "making appear from above / rising forth from above"; pa e₃ = "to make appear, shine forth" (common in hymns). The following NI is unclear (could be the start of a verb or a phonetic complement) [not verified]. Low confidence.

**Line 3.** zi-bi gi₄: zi "life, breath" or the verb zi "to rise"; gi₄ "to return". Possibly "returning its breath/life" or part of a longer phrase. Low confidence.

**Line 4.** gaba-gal₂ "proud, pre-eminent" (literally "having a chest"); nam-nun "princeship". CDLI marks nun with #? so the reading is uncertain.

**Photo.** The photo (P278421.jpg) shows a small fragment labelled N-3384 with about five lines on one face; the other face is worn. Consistent with the ATF.

**Date.** None.

**Numbers / metrology.** None.

**Scholarly disagreement.** None found (no edition located).

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ePSD2/literary corpus searched for parallels; no identification. B: ATF verbatim. C: phrase glosses given with uncertainty. D: igi du₈-za analysed as possessive + locative. E: no date. F: no numbers. G: no disagreement. H: composition unidentified; line readings Low.

## P265622 — CDLI Literary 000582, ex. 008 (Letter from Inanaka to Nintinuga, ll. 19-22)
- CDLI: https://cdli.earth/artifacts/265622 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/265622)
- One-line description: Fragment of an Old Babylonian literary letter from Nippur: Inanaka, ill, asks the healing goddess Nintinuga to remove the asag-demon from her body so that she may walk again on the path of life and be the goddess's servant (lines 19-22).
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Literary letter and letter-prayer
- Museum no.: CBS 10405 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Date (CDLI): not listed
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch12/P265622/P265622.jpg  (_l = lineart, _d = detail photo)
- Selected by: literary draw from batch5/lit_pool.json (seed 20261224), Wave 2
- **Category: Literary**
- Parallel source: ETCSL composition 3.3.10, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.3.3.10

- **Confidence: Medium-high** (restorations follow the composite; preserved signs few but clear)

### Plain English
```
Inanaka, writing to the goddess, asks that if it is her lady’s will, the asag demon in her body be removed, that her feet step again on the path of life, and that she be the goddess’s servant. The lines are heavily restored.
```

### Transliteration (CDLI ATF)
```
&P265622 = CDLI Literary 000582, ex. 008 
#atf: lang sux 
@tablet 
@obverse 
$ beginning broken 
1'. tukum#-[bi nin-ga2 an-na-kam] 
>>Q000582 019 
2'. a2-sag3 [su-ga2 gal2-la su-ga2 he2-eb-ta-an-zi] 
>>Q000582 020 
3'. ki-in-DU# [nam-ti-la-ka] giri3#-[mu he2-bi2-ib-gub-be2] 
>>Q000582 021 
4'. u3 ge26-e [geme2-ni he2-me-en] 
>>Q000582 022 
$ rest broken 
@reverse 
$ broken 
```

### Tentative translation
```
19. If [it is the will of my lady,]
20. [may] the asag-demon [that is in my body be removed from my body,]
21. and [may it let] my feet [step on] the path [of life,]
22. and I [shall be her servant.]
```

### Notes / uncertain words
**Parallel source.** CDLI identifies the tablet as a witness of ETCSL 3.3.10, "Letter from Inannaka to Nintinuga". The ATF links each line to the composite Q000582 (lines 19-22). I consulted the ORACC ePSD2/literary edition of Q000582 (refs/oracc_Q000582.html/.txt, fetched 2026-12-21, "after ETCSL c.3.3.10"), and the ETCSL translation t.3.3.10 from a Wayback Machine copy (refs/etcsl_t.3.3.10.txt); the ETCSL site itself did not respond from this box, and no archived copy of the ETCSL composite c.3.3.10 was found.

Composite (ORACC ePSD2/literary Q000582):
- 19 tukum-bi nin-ŋa₂ an-na-kam
- 20 a₂-sag₃ su-ŋa₂ ŋal₂-la su-ŋa₂ ib₂-ta-an-zig₃ (variant 1 ms.: ḫe₂-eb-ta-an-zig₃)
- 21 ki-in-du nam-til₃-la-ka ŋiri₃-ŋu₁₀ ḫe₂-bi₂-ib-gub-be₂ (variants: ki; ḫe₂-bi₂-ib-gub-be₂-en)
- 22 u₃ ŋe₂₆-e geme₂-zu ḫe₂-me-en (variant: geme₂-ni)

ETCSL translation (t.3.3.10): "19-25. If it pleases my lady, {and the asag demon which is in my body leaves my body, and thus} ... {it (the asag demon) allows me} ... step again on the {path} ... of life with my feet. {I will then be your maidservant ...}".

**Line 19.** tukum-bi "if"; nin-ŋa₂ an-na-kam "it is of the approval of my lady", i.e. "if it pleases my lady" (ORACC lemmas tukumbi 'if', anna 'approval'). Only tukum# is preserved.

**Line 20.** a₂-sag₃ is the Asag demon, here a cause of illness (ETCSL "asag demon"). The composite's main text has ib₂-ta-an-zig₃ (indicative "it removed"), while one manuscript has the precative ḫe₂-eb-ta-an-zig₃ "may it be removed". CDLI's restoration of this exemplar uses he₂-eb-ta-an-zi, the precative variant. The translation "may ... be removed" follows that restoration; if the exemplar had the indicative, it would be "(and) the asag ... leaves my body" (ETCSL gives both). **Scholarly/textual disagreement:** the manuscripts differ between indicative and precative; which this exemplar had is not preserved.

**Line 21.** ki-in-du "path, ground" (ORACC kindu 'earth'; ETCSL "path" or "ground"); nam-til₃-la-ka "of life". ŋiri₃ ... gub "to set the foot, step". The subject may be the demon ("may it let me step") or the speaker (variant -en "may I step"); ETCSL notes both.

**Line 22.** ge₂₆-e = ŋe₂₆-e "I". CDLI restores geme₂-ni "her servant" (3rd person), the variant reading; the main text has geme₂-zu "your servant". he₂-me-en "may I be". The preserved text has only u₃ ge₂₆-e.

**Date.** None; OB Nippur school/literary copy.

**Numbers / metrology.** None.

**Scholarly disagreement.** Manuscript variants in lines 20-22 as above (ORACC critical apparatus). No disagreement about the meaning of the passage found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC ePSD2/literary composite Q000582 and ETCSL translation (Wayback) consulted. B: ATF verbatim, including CDLI's restorations in brackets. C: lemmas from ORACC. D: precative he₂- noted; variants listed. E: no date. F: no numbers. G: manuscript variants recorded. H: restorations clearly attributed to CDLI/composite.

## P341929 — NMSA 3618
- CDLI: https://cdli.earth/artifacts/341929 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/341929)
- One-line description: Umma labour record: 3 workers for 5 days (on) the field En-du₈-du; debited to the "house of the garlic" (e₂ šum₂-ma-ka?); sealed by the scribe Abba, son of Abba the šabra; month of Dumuzi; "second year after ..." (year name abbreviated).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NMSA 3618
- Date (CDLI): Šulgi.41.12.00 (us2-us2 year)
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch12/P341929/P341929.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 10, Wave 2
- **Category: Labor & Personnel**
- **Confidence: Medium** (short, but line 3 and the abbreviated year name are uncertain)

### Plain English
```
Three workers for 5 days worked the field En-du-du. The debit is on the account of a house whose name may be the house of the garlic, that reading uncertain. Abba sealed the tablet. The month is Dumuzi, the twelfth month at Umma. The year is only called the second year after, and the event is not named. The seal names Abba, scribe, son of Abba the chief administrator.
```

### Transliteration (CDLI ATF)
```
&P341929 = ANM 3618 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) gurusz u4 5(disz)-sze3 
2. a-sza3 en#-du8-du 
3. ugu2-bi e2 szum2-ma-ka 
4. kiszib3 ab-ba 
@reverse 
1. iti {d}dumu-zi 
$ seal impression 
2. mu us2-sa mu us2-sa-a-bi 
@seal 1 
1. ab-ba 
2. dub-sar 
3. dumu ab-ba 
4. szabra 
```

### Tentative translation
```
Obv. 1. 3 workers (guruš) for 5 days,
2. (on) the field En-du₈-du;
3. its debit (ugu₂-bi): on the account of the house ... (e₂ šum₂-ma-ka?) ;
4. sealed by (kišib₃) Abba.
Rev. 1. Month: Dumuzi (Umma month 12).
2. "Second year after the year ..." (mu us₂-sa mu us₂-sa-a-bi; the event is not named).
Seal 1. Abba,
2. scribe,
3. son of Abba,
4. the chief administrator (šabra).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P341929.html, fetched 2026-12-21): ŋuruš 'young adult male, able-bodied male worker'; ud 'day'; ašag 'field'; En.du₈.du (PN, used here as a field name); ugu 'first section of a balanced account, capital' (ugu₂-bi); E₂ (read as a PN by ORACC); kišib 'cylinder seal'; Abba (PN); itud 'month'; Dumuzid (MN); mu 'year'; us 'follow' (us₂-sa); dubsar 'scribe'; dumu 'son'; šabra 'chief administrator of a temple or other household'.

**Numbers.** 3 workers × 5 days = 15 worker-days. No total is written.

**Line 2.** a-ša₃ en-du₈-du: a field named after a person, En-du₈-du (ORACC treats it as a PN). CDLI marks en with #.

**Line 3.** ugu₂-bi e₂ šum₂-ma-ka. ugu₂ is the debit side of an account (formulae.md: ugu₂ PN ba-a-gar "placed on PN's debit"). ORACC reads e₂ as a personal name. The signs šum₂-ma-ka could be šum₂ 'garlic/onion' + -ma-ka, or a name; the ending -ka is a genitive/locative. Possible sense: "its debit is (charged) to the house of Šumma" or "to the garlic storehouse" [not verified]. Low confidence.

**Designation.** CDLI's designation is "NMSA 3618", but the ATF header reads "ANM 3618". Probably the same number with a different siglum [not verified].

**Year.** The tablet writes only "mu us₂-sa mu us₂-sa-a-bi", "the second year after ...", without naming the event. CDLI dates it to Šulgi 41, which is "mu us₂-sa e₂-|PU₃.ŠA|-iš-{d}da-gan{ki} ba-du₃-a mu us₂-sa-a-bi", "second year after the temple of Puzriš-Dagan was built" (../batch6/refs/wiki_year_names_shulgi.txt, 41). Other years are also named as a "second year after" an event, e.g. Šulgi 36a, 39a and 48a, so the abbreviated form is not unique. CDLI's Šulgi 41 is plausible but cannot be confirmed from the wording alone [not verified]. If Šulgi 41, ≈ 2052 BC (MC; Šulgi 2092-2045 MC).

**Month.** iti {d}dumu-zi = Umma month 12 (year-names.md, Umma calendar).

**Seal.** Abba, scribe, son of Abba the šabra.

**Scholarly disagreement.** None found; the year identification is uncertain as noted.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: ugu₂ 'debit' from ORACC; line 3 left uncertain. D: —. E: abbreviated year compared with wiki; CDLI Šulgi 41 not confirmable from the tablet. F: 15 worker-days. G: none. H: uncertainties marked.

## P104507 — AUCT 3, 294
- CDLI: https://cdli.earth/artifacts/104507 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/104507)
- One-line description: Drehem disbursement of 3 oxen and (by count) 13 sheep, lambs and goats for offerings to Enlil, Ninlil, Nintinuga, Ĝeštinana and Nungal, and for foreign visitors including Arpatal of Šimanum, his bride Kun-šimatum, and Abu-ṭāb of Mari; day 1 of month ki-siki-Ninazu, Šu-Suen 1.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: AUAM 73.1044 (Andrews University Archaeological Museum)
- Date (CDLI): Šū-Suen.01.04.01
- Publications: AUCT 3 294 (primary)
- Images: /workspace/sumerian-tablets/batch12/P104507/P104507.jpg, /workspace/sumerian-tablets/batch12/P104507/P104507_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 11, Wave 2
- **Category: Offerings & Cult**
- **Confidence: Medium-high** (clear structure; some restored signs and the left-edge total disagree with the count)

### Plain English
```
On day 1, animals were disbursed in Nippur from Zubaga, via Adda-kala. Fattened oxen went for Enlil and Ninlil at the great offering when the king entered, and one for the washing of Nintinuga as a regular offering. Sheep went for Arpatal of Šimanum and for his bride Kun-šimatum, via the courier Erra'a; for Ĝeštinana; for perhaps Puga-sur; and for Nungal, with Atu the cupbearer responsible. Me-Ištaran received fattened sheep and 3 lambs, with the rider Nūr-Utu responsible. One fattened sheep for roasting went toward the village, via the cook Ur-šu. One went for Abu-ṭāb of Mari, via the courier Ilī-bēlī, with Arad-ĝu responsible. The month is ki-siki-Ninazu, the fourth month at Drehem. The year is the one in which Šu-Suen is king, his 1st year. The left side counts 3 oxen and 3 sheep, while the entries list more sheep and lambs. The seal names Adda-kala, scribe, son of Niĝ-erim-gasuga.
```

### Transliteration (CDLI ATF)
```
&P104507 = AUCT 3, 294 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) gu4 niga 4(disz)-[kam us2] 
2. {d}en-[lil2] 
3. 1(disz) gu4 niga 4(disz)-kam [us2] 
4. {d}nin-lil2 
5. siskur2 gu-[la] 
6. lugal kux(KWU147)-[ra] 
7. 1(disz) gu4 niga a tu5-[a] {d}nin-ti2-ug5-[ga] 
8. szu-a gi-na# 
9. 1(disz) udu niga ar-pa2-tal lu2 [szi-ma-num2{ki}] 
10. 1(disz) udu niga gu4-e-us2-sa 
11. ku-un-szi-ma-tum e2-gi4#-[a] ar-pa2-tal lu2 szi-ma-num2{ki} 
12. giri3 er3-ra-a sukkal 
13. sza3 nibru{ki} 
14. 1(disz) udu niga {d}gesztin-an-na 
@reverse 
1. 1(disz) udu pu-ga-sur-ra 
2. 1(disz) udu niga {d}nun-gal 
3. a-tu sagi maszkim 
4. 1(disz) udu niga 4(disz)-kam us2 
5. 2(disz) udu niga gu4-e-us2-sa 
6. 3(disz) sila4 me-{d}isztaran 
7. nu-ur2-{d}utu ra2-gaba maszkim 
8. 1(disz) udu niga KA-NE-sze3 
9. sza3 e2-duru5-sze3 
10. giri3 ur-szu muhaldim 
11. 1(disz) udu niga a-bu-du10 lu2 ma-ri2{ki} 
12. giri3 i3-li2-be-li2 sukkal# 
13. ARAD2-mu maszkim 
14. iti u4 1(disz) ba-[zal] 
15. ki zu-ba-ga-ta ba#-[zi] 
16. giri3 ad-da-kal-[la] 
17. iti ki-siki-{d}nin-[a-zu] 
18. mu {d}szu-{d}suen [lugal] 
@left 
1. 3(disz) gu4 3(disz) udu 
@seal 1 
1. ad-da-kal-la 
2. dub-sar 
3. dumu nig2-erim2-ga-sug-ga 
```

### Tentative translation
```
Obv. 1. 1 fattened ox, 4th [quality (us₂)],
2. (for) En[lil];
3. 1 fattened ox, 4th quality,
4. (for) Ninlil:
5. the great offering (siskur₂ gu-la)
6. (when) the king entered (lugal kur₉-ra).
7. 1 fattened ox, (for) the lustration (a-tu₅-a) of Nintinuga;
8. regular offering (šu-a-gi-na).
9. 1 fattened sheep (for) Arpatal, the man of [Šimanum];
10. 1 fattened sheep, next-to-ox quality (gu₄-e-us₂-sa),
11. (for) Kun-šimatum, bride (e₂-gi₄-a) of Arpatal, the man of Šimanum;
12. via Erra'a, the courier (sukkal);
13. in Nippur.
14. 1 fattened sheep (for) Ĝeštinana.
Rev. 1. 1 sheep (for) Puga-sur(?);
2. 1 fattened sheep (for) Nungal;
3. Atu, the cupbearer, responsible official (maškim).
4. 1 fattened sheep, 4th quality,
5. 2 fattened sheep, next-to-ox quality,
6. 3 lambs (for) Me-Ištaran;
7. Nūr-Utu, the rider (ra₂-gaba), responsible official.
8. 1 fattened sheep for roasting (KA-NE-še₃),
9. for (going to?) the village (ša₃ e₂-duru₅-še₃);
10. via Ur-šu, the cook.
11. 1 fattened sheep (for) Abu-ṭāb, the man of Mari;
12. via Ilī-bēlī, the courier;
13. Arad-ĝu₁₀, responsible official.
14. When 1 day of the month had passed (day 1),
15. disbursed from Zubaga;
16. via Adda-kala.
17. Month: ki-siki-Ninazu (Drehem month 4).
18. Year: "Šu-Suen [is king]" (= Šu-Suen 1).
Left 1. 3 oxen, 3 sheep.
Seal 1. Adda-kala,
2. scribe,
3. son of Niĝ-erim-gasuga.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P104507.html, fetched 2026-12-21): gud 'ox'; niga 'fattened'; us 'of lesser quality' (us₂); Enlil, Ninlil; siškur 'prayer, blessing' (siskur₂); gal 'big'; lugal 'king'; kur 'to enter' (kurₓ(LIL)-ra); atua 'lustration rite'; Nintinuga; šuagina 'regular supplies'; udu 'sheep'; Arpatal (PN); Šimanum (SN); gudeʾusa 'drover, ox-driver' (gud-e-us₂-sa); Kunšimatum (PN); egia 'bride'; Erra (PN); sukkal 'secretary'; Nibru; Ŋeštinanak; Pu.ga.sur (PN); Nungal; atu 'doorkeeper?' (a-tu); šagia 'cup-bearer'; maškim 'administrator, bailiff'; sila 'lamb'; Simatištaran (PN; CDLI writes me-{d}isztaran); NurŠamaš (PN); ragaba 'rider, messenger'; kaʾizi 'roasted meat' (KA-NE); eduru 'village'; muhaldim 'cook'; Abuṭab (PN); Mari; Ilibeli (PN); Aradŋu (PN); zal 'to pass'; Zubaga (PN); zig 'to rise' (ba-zi 'disbursed'); Addakala (PN); Kisikininazuk (MN); Šusuen; dubsar; Niŋerimgaruga (PN; CDLI writes nig2-erim2-ga-**sug**-ga — the ORACC reading differs slightly).

**Animal grades.** niga "fattened"; "4(diš)-kam us₂" = "fourth (grade), of lesser quality", i.e. a lower quality class of fattened animals; gu₄-e-us₂-sa "following the ox", a grade next to oxen (ORACC takes gud-e-us₂-sa as 'drover', which does not fit an animal grade here; I follow the usual understanding of animal grades [not verified against a study]).

**Obv. 5-6.** siskur₂ gu-la lugal kur₉-ra "the great offering (at) the king's entering", probably the king's arrival/entry into Nippur [not verified].

**Obv. 7-8.** a-tu₅-a "lustration rite" (ePSD2 atua 'lustration rite'); šu-a-gi-na "regular offerings" (ePSD2 šuagina).

**Obv. 9-13.** Arpatal, "man of Šimanum", and Kun-šimatum, his "bride" (e₂-gi₄-a), receive sheep. Šimanum was a northern polity later destroyed by Šu-Suen (year name ŠS 3). A woman named Kunšīmatum is known as a daughter-in-law of Šulgi, married into Šimanum [not verified this session]; whether this is the same person is [not verified].

**Rev. 1.** pu-ga-sur-ra: ORACC takes it as a personal name. It might be a place or rite [not verified].

**Rev. 8.** KA-NE-še₃: ORACC kaʾizi 'roasted meat', "for roasting".

**Numbers and totals.** Oxen: obv. 1, 3, 7 = 3 oxen. Sheep etc.: obv. 9, 10, 14 = 3; rev. 1, 2 = 2; rev. 4, 5 (2), 6 (3 lambs), 8, 11 = 8; total 13 sheep/lambs. The left edge reads "3(diš) gu₄ 3(diš) udu": the oxen match, but the sheep total does not (3 vs 13). The hand copy (P104507_l.jpg) shows the left edge at the bottom with what looks like 3 oxen and a number of sheep wedges that I could not read with certainty. Either the edge total counts only part of the animals, or the copy/ATF reading of the edge is incomplete. **Flag for collation** [not verified].

**Date.** Rev. 14: iti u₄ 1(diš) ba-zal "1 day of the month passed", i.e. day 1. Month ki-siki-{d}nin-a-zu = Drehem month 4 (before ŠS 3; year-names.md). Year "mu {d}szu-{d}suen [lugal]" = Šu-Suen 1 (1b "mu {d}šu-{d}suen lugal-am₃", ../batch6/refs/wiki_year_names_shu-suen.txt; year-names.md). CDLI (Šū-Suen.01.04.01) agrees. Šu-Suen 1 ≈ 2035 BC (MC).

**Scholarly disagreement.** ORACC's lemma gudeʾusa 'drover' for gu₄-e-us₂-sa vs the animal-grade reading (see above).

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked; hand copy looked at. B: ATF verbatim including restorations. C: animal grades and KA-NE discussed. D: —. E: year = ŠS 1; CDLI agrees; MC. F: oxen and sheep recounted; left-edge sheep total disagrees (3 vs 13) and is flagged. G: ORACC drover lemma vs grade. H: Kun-šimatum identification marked [not verified].

## P211500 — Hermitage 3, 353
- CDLI: https://cdli.earth/artifacts/211500 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/211500)
- One-line description: Drehem disbursement of 1 ox and 5 sheep to Ur-Ningublaga, the musician, via the courier Ku-Nanna, from deliveries, on day 23 of month ki-siki-Ninazu, Amar-Suen 9.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: Erm 07612 (State Hermitage Museum, St. Petersburg)
- Date (CDLI): Amar-Suen.09.04.23
- Publications: Hermitage 3 353 (primary)
- Images: /workspace/sumerian-tablets/batch12/P211500/P211500.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 12, Wave 2
- **Category: Livestock; Receipts & Transactions**
- **Confidence: High**

### Plain English
```
On day 23, 1 ox and 5 sheep for Ur-Ningublaga the musician were disbursed from Abba-saga, from the deliveries, via the courier Ku-Nanna, with Arad-ĝu responsible, and via the scribe Nanna-maba. The month is ki-siki-Ninazu, the fourth month at Drehem. The year is the one in which the priest of Nanna of Karzida was installed, the 9th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P211500 = Hermitage 3, 353 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) gu4 
2. 5(disz) udu 
3. ur-{d}nin-gubalag nar 
4. giri3 ku3-{d}nanna sukkal 
5. ARAD2-mu maszkim 
6. sza3 mu-kux(DU)-ra-ta 
@reverse 
1. u4 2(u) 3(disz)-kam 
2. ki ab-ba-sa6-ga-ta ba-zi 
3. giri3 {d}nanna-ma-ba dub-sar 
4. iti ki-siki-{d}nin-a-zu 
5. mu en {d}nanna kar-zi-da ba-hun 
@left 
1. 1(disz) gu4 5(disz) udu 
 
```

### Tentative translation
```
Obv. 1. 1 ox,
2. 5 sheep,
3. (for) Ur-Ningublaga, the musician (nar);
4. via Ku-Nanna, the courier;
5. Arad-ĝu₁₀, responsible official (maškim);
6. from within the deliveries (ša₃ mu-kux-ra-ta).
Rev. 1. Day 23,
2. disbursed from Abba-saga;
3. via Nanna-maba, the scribe.
4. Month: ki-siki-Ninazu (Drehem month 4).
5. Year: "The en-priest(ess) of Nanna of Karzida was installed" (= Amar-Suen 9).
Left 1. 1 ox, 5 sheep.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P211500.html, fetched 2026-12-21): gud 'ox'; udu 'sheep'; UrNingublagak (PN); nar 'musician'; ŋiri 'via'; KugNanna (PN); sukkal 'secretary, civil servant'; Aradŋu (PN); maškim 'administrator, bailiff'; šag 'heart'; mu.DU 'delivery'; ud 'day'; Abbasaga (PN); zig 'to rise' (ba-zi); Nannamaba (PN); dubsar 'scribe'; Kisikininazuk (MN); en 'priest, priestess'; Nanna; Karzida; huŋ 'to hire' (ba-hun 'was installed').

**Line 6.** ša₃ mu-kux(DU)-ra-ta "from among the deliveries": the animals came out of incoming deliveries (formulae.md mu-kux 'delivery').

**Numbers.** Left edge total 1 ox, 5 sheep = obv. 1-2. ✔

**Date.** Rev. 1 u₄ 2(u) 3(diš)-kam = day 23. Month ki-siki-Ninazu = Drehem month 4 (year-names.md). Year "mu en {d}nanna kar-zi-da ba-hun" = Amar-Suen 9 (9c: "... en-{d}nanna ga-eš/kar-zi-da ... a-ra₂ 3-kam ba-hun", installed for the third time; year-names.md). CDLI (Amar-Suen.09.04.23) agrees. Amar-Suen 9 ≈ 2036 BC (MC).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: nar 'musician', mu-kux 'delivery'. D: —. E: year = AS 9, CDLI agrees, MC. F: left-edge total matches. G: none. H: —.

## P106055 — BIN 03, 249
- CDLI: https://cdli.earth/artifacts/106055 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/106055)
- One-line description: Sealed receipt for 2 gur 2 barig (720 sila) of barley as fodder for sheep (going) to Ur, from Puzur-Šulgi; sealed by Lu-Ningirsu, scribe; month ezem-Ana, year "the land of Zabšali was destroyed".
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: NBC 02258 (Yale Babylonian Collection)
- Date (CDLI): Šū-Suen.07.11.00
- Publications: BIN 3 249 (primary); CBCY 3 095, NBC 02258 (citation)
- Images: /workspace/sumerian-tablets/batch12/P106055/P106055.jpg, /workspace/sumerian-tablets/batch12/P106055/P106055_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 13, Wave 2
- **Category: Cereals & Foodstuffs; Livestock**
- **Confidence: Medium** (line 2 has uncertain signs)

### Plain English
```
Lu-Ningirsu sealed a receipt for 2 gur 2 barig of barley, 720 sila, as fodder for sheep going to Ur, from Puzur-Šulgi. A short phrase on that line is unclear. The month is ezem-Ana, the festival of heaven. The year is the one in which the land of Zabšali was destroyed, the 7th year of King Šu-Suen. The seal names Lu-Ningirsu, scribe, son of Ur-saga, shepherd of fattened oxen.
```

### Transliteration (CDLI ATF)
```
&P106055 = BIN 03, 249 
#atf: lang sux 
@tablet 
@obverse 
1. 2(asz) 2(barig) sze gur 
2. sza3-gal udu uri5{ki}-sze3 e bi? ra? 
3. ki puzur4-{d}szul-gi-ta 
4. kiszib3 lu2-{d}nin-gir2-su 
@reverse 
1. iti ezem-an-na 
2. mu ma-da za-ab-sza-li{ki} ba-hul 
@seal 1 
1. lu2-{d}nin-gir2-su 
2. dub-sar 
3. [dumu] ur-sa6-ga 
4. sipa gu4 [niga]
```

### Tentative translation
```
Obv. 1. 2 gur 2 barig of barley,
2. fodder (ša₃-gal) of sheep, to Ur ... (e bi? ra?, unclear);
3. from Puzur-Šulgi;
4. sealed by Lu-Ningirsu.
Rev. 1. Month: ezem-Ana ("festival of heaven").
2. Year: "The land of Zabšali was destroyed" (= Šu-Suen 7).
Seal 1. Lu-Ningirsu,
2. scribe,
3. [son of] Ur-saga,
4. shepherd of [fattened] oxen.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P106055.html, fetched 2026-12-21): še 'barley'; gur; šaggal 'food, fodder'; udu 'sheep'; Urim '1'; Puzuršulgi (PN); kišib 'cylinder seal'; LuNinŋirsukak (PN); Ezemanak (MN); mada 'land'; Zabšali; hulu 'bad' (ba-hul); dubsar; Ursaga (PN); sipad 'shepherd'; gud 'ox'; niga 'fattened'. ORACC does not lemmatize the end of line 2 in the extracted list.

**Numbers.** 2(aš) 2(barig) = 2 × 300 + 2 × 60 = 720 sila ≈ 720 l (metrology.md; Ur III gur = 300 sila).

**Line 2.** ša₃-gal udu "fodder for sheep"; uri₅{ki}-še₃ "to Ur". The last signs "e bi? ra?" are marked uncertain by CDLI; perhaps a verbal form or a place term. Not translated. Low confidence.

**Date.** Month ezem-an-na = Drehem month 11 after the calendar reform (from ŠS 4 on; year-names.md: ezem-mah = 10 after ŠS 4, so ezem-an-na = 11). CDLI gives month 11, which agrees. Year "mu ma-da za-ab-sza-li{ki} ba-hul" = Šu-Suen 7 (7b "... ma-da za-ab-ša-li{ki} mu-hul", here in the passive ba-hul form; year-names.md). CDLI agrees. Šu-Suen 7 ≈ 2029 BC (MC).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: ša₃-gal 'fodder'. D: —. E: month number checked against the post-ŠS 4 Drehem calendar; year = ŠS 7; MC. F: 720 sila. G: none. H: end of line 2 left untranslated.

## P221173 — DP 523
- CDLI: https://cdli.earth/artifacts/221173 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/221173)
- One-line description: Early Dynastic Girsu record: 7 gur-saĝĝal of barley, fodder for oxen, (for?) the plow, issued to Ur-Enki, the plowman, by En-iggal, the overseer, from the "house of the kisal", for the field U-du-ku; month gu₄-rá-bi₂-mu₂-a; year 1 (of Urukagina as king, per CDLI).
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: AO 13730 (Musée du Louvre, Paris)
- Date (CDLI): Urukagina_l.01.00.00
- Publications: DP 523 (primary)
- Images: /workspace/sumerian-tablets/batch12/P221173/P221173.jpg, /workspace/sumerian-tablets/batch12/P221173/P221173_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 14, Wave 2
- **Category: Cereals & Foodstuffs; Agriculture**
- **Confidence: Medium** (ED verbal forms and tugₓ si-ga open)

### Plain English
```
Seven gur-saĝĝal of barley, fodder for oxen and perhaps for the plow, were issued to Ur-Enki the plowman by En-iggal the overseer, from the house of the kisal, for the field U-du-ku. The month is gu-ra-bi-mu. The barley was taken away. It is year 1.
```

### Transliteration (CDLI ATF)
```
&P221173 = DP 523 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 7(asz@c) sze gur saggal 
2. sze gu4 gu7 tugx(LAK483) si-ga 
3. ur-{d}en-ki 
4. sag-apin-ra 
@column 2 
1. iti gu4-ra2-bi2-mu2-a 
2. en-ig-gal 
3. nu-banda3 
4. e2 ki-sal4-la-ta 
@reverse 
@column 1 
1. e-na-ta-gar 
2. GAN2 u3-du10-ku4 
4. ba-de6 1(|ASZxDISZ@t|) 
```

### Tentative translation
```
Obv. i 1. 7 gur-saĝĝal of barley,
2. barley for feeding oxen, (for?) the plow (?) (tugₓ si-ga),
3. (for) Ur-Enki,
4. the plowman (sag-apin);
ii 1. month gu₄-rá-bi₂-mu₂-a;
2. En-iggal,
3. the overseer (nu-banda₃),
4. from the house of the kisal (e₂ ki-sal₄-la-ta)
Rev. i 1. issued it to him (e-na-ta-ĝar);
2. (for?) the field U₃-du₁₀-ku₄.
4. It was taken away (ba-de₆). Year 1.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ed3b (refs/oracc_P221173.html, fetched 2026-12-21): še 'barley'; gur; saŋ 'head' + ŋal; gud 'ox'; gu 'to eat'; tugₓ(LAK483)-si-ga = tugsaga 'a plow'; Urenkik (PN); saŋapinak 'plowman'; Gudrabimumu (MN); Eniggal (PN); nubanda 'overseer, captain'; e 'house'; Ki.sal₄.la; ŋar 'to put, place'; ašag 'field'; U₃.du₁₀.ku₄; de 'to carry'.

**Numbers / metrology.** ED Lagaš system: gur-saĝĝal = 4 barig = 144 sila (metrology.md). 7 gur-saĝĝal = 1,008 sila ≈ 1,008 l. No total to check.

**Line 2.** sze gu₄ gu₇ "barley (for) oxen to eat", i.e. ox fodder. tugₓ(LAK483) si-ga: ORACC lemmatizes tugsaga 'a plow'. If so, "(barley for) the plow", i.e. for the plow team [not verified]. The reading of LAK483 as tugₓ is CDLI's.

**Obv. i 3-4.** ur-{d}en-ki sag-apin-ra: dative -ra, "to Ur-Enki, the plowman".

**Rev. 1.** e-na-ta-ĝar: ED prefix chain e- + na- (dative 'to him') + ta- (ablative 'from there') + ĝar 'placed': "he (En-iggal) set it aside from (the store) for him" = issued it to him. ED person marking is limited (methodology D).

**Rev. 2.** GAN₂ u₃-du₁₀-ku₄: field name (ORACC U₃.du₁₀.ku₄).

**Rev. 4.** ba-de₆ "it was carried off/taken". The year number 1 is written with the ASZxDIŠ-type numeral used for regnal years in ED Lagaš. CDLI dates it to Urukagina's first year as king (Urukagina_l.01). En-iggal the overseer is known from the archives of Lugalanda and Urukagina [not verified here].

**Month.** iti gu₄-ra₂-bi₂-mu₂-a: in the Ur III Girsu calendar gu₄-ra₂-bi₂-mu₂-mu₂ is month 2 (../batch7/refs/ur3months.html); for ED Lagaš the month number is [not verified].

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC ED IIIb lemmas checked. B: ATF verbatim; note the ATF skips line number 3 on the reverse. C: tugsaga 'a plow' from ORACC, sense open. D: ED prefix chain explained. E: year 1 per CDLI. F: ED gur-saĝĝal 144 sila; 1,008 sila. G: none. H: uncertainties marked.

## P101577 — AnOr 07, 282
- CDLI: https://cdli.earth/artifacts/101577 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/101577)
- One-line description: Umma survey (kab₂-du₁₁-ga) of date palms and their date yields, orchard by orchard and gardener by gardener, in Gu-edina and Mušbiana; partly broken; year after "Urbilum was destroyed" (Šulgi 46).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: MM 0068 (Montserrat Museum?)
- Date (CDLI): Šulgi.45.00.00, Šulgi.46.00.00 (us2 year)
- Publications: AnOr 7 282 (primary); OrAnt 22 p. 106 (collation); MVN 18 282 (history); AuOr. Suppl. 11 282 (history)
- Images: /workspace/sumerian-tablets/batch12/P101577/P101577.jpg, /workspace/sumerian-tablets/batch12/P101577/P101577_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 15, Wave 2
- **Category: Agriculture (orchards)**
- **Confidence: Medium** (format clear; tablet broken in several places)

### Plain English
```
This is a partly broken survey of date palms and their dates in Gu-edina and Mušbiana. The great orchard had 137 mixed trees, 33 of them unproductive, and 9 gur 2 barig 4 sila of dates. The orchard of Lugal-niĝ-lagare, perhaps the canal inspector, had 36 trees and 2 barig of dates. One later block totals 323 trees and 14 gur 1 barig 2 ban 8 sila, marked the first time, and 11 trees with 1 barig 5 ban, the second time, under Nabasa. Lu, the rest of the name broken, has 157 trees and 6 gur 4 ban of dates, with the sila broken. Ur-Šulpae has 355 trees and 26 gur 4 barig 3 ban 7 sila. Further entries are broken. The year is the year after Urbilum was destroyed, the 46th year of King Šulgi, the start of that year line restored.
```

### Transliteration (CDLI ATF)
```
&P101577 = AnOr 07, 282 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
$ beginning broken 
1'. 3(u) 5(disz) gesz 4(disz) sila3 
2'. 3(disz) gesz 3(disz) sila3 
3'. 3(u) 3(disz) gesz sza3-su3 
$ blank space 
4'. szunigin 2(gesz2) 1(u) 7(disz) gesz hi-a 
5'. zu2-lum-bi 9(asz) 2(barig) 4(disz) sila3 gur 
6'. {gesz}kiri6-gu-la 
7'. 2(u) 4(disz) gesz 5(disz) sila3 
8'. 1(u) 2(disz) gesz sza3-su3 
$ blank space 
9'. szunigin 3(u) 6(disz) gesz hi-a 
10'. zu2-lum-bi 2(barig) 
11'. {gesz}kiri6 lugal-nig2-lagar-e 
12'. sag-ku5 
13'. 3(disz) gesz 2(ban2) 
14'. 1(u) gesz 1(ban2) 
15'. 2(u) 2(disz) gesz 5(disz) sila3 
@column 2 
$ beginning broken 
1'. [...] 
2'. 4(u) la2 1(disz) gesz# [...] 
3'. 3(u) 6(disz) gesz [...] 
4'. 3(u) 1(disz) gesz [...] 
5'. 4(u) 5(disz) gesz [...] 
6'. 1(gesz2) 1(u) 5(disz) gesz sza3-su3# 
7'. szunigin 5(gesz2) 2(u) 3(disz) gesz hi-a 
8'. zu2-lum-bi 1(u) 4(asz) 1(barig) 2(ban2) 8(disz) sila3 gur 
9'. a-ra2 1(disz)-kam 
10'. 1(disz) gesz 3(ban2) 
11'. 1(disz) gesz 2(ban2) 
12'. 3(disz) gesz 1(ban2) 
13'. 6(disz) gesz 5(disz) sila3 
14'. szunigin 1(u) 1(disz) gesz hi-a 
15'. zu2-lum-bi 1(barig) 5(ban2) 
16'. a-ra2 2(disz)-kam 
17'. na-ba-sa6 
18'. 4(disz) gesz 1(barig) 
@reverse 
@column 1 
1. 3(disz) gesz 5(ban2) 
2. 3(disz) gesz 4(ban2) 
3. 6(disz) gesz 3(ban2) 
4. 2(u) la2 1(disz) gesz 2(ban2) 
5. 6(disz) gesz 2(ban2) 5(disz) sila3 
6. 2(u) 2(disz) gesz 1(ban2) 5(disz) sila3 
7. 2(u) la2 1(disz) gesz 1(ban2) 
8. 1(u) la2 1(disz) gesz 3(disz) sila3 
9. 1(u) 5(disz) gesz 5(disz) sila3 
10. 5(u) 1(disz) gesz sza3-su3 
$ blank space 
11. szunigin 2(gesz2) 3(u) 7(disz) gesz hi-a 
12. zu2-lum-bi 6(asz) 4(ban2) [x] sila3 gur 
13. lu2-{d}[...] 
14. 4(disz) [gesz ...] 
15. 2(disz) gesz# [...] 
16. 2(disz) gesz# [...] 
17. 1(u) 1(disz) gesz# [...] 
$ rest broken 
@column 2 
1. 3(u) 5(disz) gesz 1(barig) 
2. 1(u) 5(disz) gesz 5(ban2) 
3. 3(u) 6(disz) gesz 4(ban2) 
4. 1(gesz2) 1(u) la2 1(disz) gesz 3(ban2) 
5. 4(u) 5(disz) gesz 2(ban2) 
6. 1(u) 5(disz) gesz 1(ban2) 5(disz) sila3 
7. 3(u) la2 1(disz) gesz 1(ban2) 
8. 1(u) 3(disz) gesz 5(disz) sila3 
9. 6(disz) gesz 2(ban2) 5(disz) sila3 
10. 3(u) la2 1(disz) gesz 3(disz) sila3 
11. 1(gesz2) 3(disz) gesz sza3-su3 
$ blank space 
12. szunigin 5(gesz2) 5(u) 5(disz) gesz hi-a 
13. zu2-lum-bi 2(u) 6(asz) 4(barig) 3(ban2) 7(disz) sila3 gur 
14. ur-{d}szul-pa-e3 
15. 1(disz) gesz 1(barig) 
16. 3(disz) gesz 4(ban2) 
17. 1(u) 6(disz) gesz 3(ban2) 
18. 1(u) la2 1(disz) gesz 2(ban2) 
19. [x] gesz 1(ban2) 5(disz) sila3 
$ rest broken 
@left 
1. [kab2-du11]-ga sza3 gu2-edin-na u3 musz-bi-an-na 
2. [mu us2-sa? ur]-bi2#-lum{ki} ba-hul 
 
```

### Tentative translation
```
Obv. i (beginning broken)
1'. 35 trees (at) 4 sila (each),
2'. 3 trees (at) 3 sila,
3'. 33 trees, unproductive (ša₃-su₃);
4'. total: 137 trees, mixed (hi-a);
5'. their dates: 9 gur 2 barig 4 sila.
6'. The "great orchard" (kiri₆-gu-la).
7'. 24 trees (at) 5 sila,
8'. 12 trees, unproductive;
9'. total: 36 trees, mixed;
10'. their dates: 2 barig.
11'. The orchard of Lugal-niĝ-lagare,
12'. the canal inspector (saĝ-ku₅) (?).
13'. 3 trees (at) 2 ban₂,
14'. 10 trees (at) 1 ban₂,
15'. 22 trees (at) 5 sila,
ii (beginning broken)
2'. 39 trees [...]
3'. 36 trees [...]
4'. 31 trees [...]
5'. 45 trees [...]
6'. 75 trees, unproductive;
7'. total: 323 trees, mixed;
8'. their dates: 14 gur 1 barig 2 ban₂ 8 sila.
9'. First time (a-ra₂ 1-kam).
10'. 1 tree (at) 3 ban₂,
11'. 1 tree (at) 2 ban₂,
12'. 3 trees (at) 1 ban₂,
13'. 6 trees (at) 5 sila;
14'. total: 11 trees, mixed;
15'. their dates: 1 barig 5 ban₂.
16'. Second time.
17'. Nabasa.
18'. 4 trees (at) 1 barig,
Rev. i 1. 3 trees (at) 5 ban₂,
2. 3 trees (at) 4 ban₂,
3. 6 trees (at) 3 ban₂,
4. 19 trees (at) 2 ban₂,
5. 6 trees (at) 2 ban₂ 5 sila,
6. 22 trees (at) 1 ban₂ 5 sila,
7. 19 trees (at) 1 ban₂,
8. 9 trees (at) 3 sila,
9. 15 trees (at) 5 sila,
10. 51 trees, unproductive;
11. total: 157 trees, mixed;
12. their dates: 6 gur 4 ban₂ [x] sila.
13. Lu-[...]
14.-17. (broken entries) ...
Rev. ii 1. 35 trees (at) 1 barig,
2. 15 trees (at) 5 ban₂,
3. 36 trees (at) 4 ban₂,
4. 69 trees (at) 3 ban₂,
5. 45 trees (at) 2 ban₂,
6. 15 trees (at) 1 ban₂ 5 sila,
7. 29 trees (at) 1 ban₂,
8. 13 trees (at) 5 sila,
9. 6 trees (at) 2 ban₂ 5 sila,
10. 29 trees (at) 3 sila,
11. 63 trees, unproductive;
12. total: 355 trees, mixed;
13. their dates: 26 gur 4 barig 3 ban₂ 7 sila.
14. Ur-Šulpae.
15. 1 tree (at) 1 barig,
16. 3 trees (at) 4 ban₂,
17. 16 trees (at) 3 ban₂,
18. 9 trees (at) 2 ban₂,
19. [x] trees (at) 1 ban₂ 5 sila, ...
Left 1. [Inspection (kab₂-du₁₁)-]ga, in Gu-edina and Mušbiana.
2. [Year after (?) "Ur]bilum was destroyed".
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P101577.html, fetched 2026-12-21): ŋeš 'tree'; sila; šagsug 'unproductive (said of date-palms)' (ša₃-su₃); šuniŋin 'total'; hi 'to mix' (hi-a 'mixed'); zulum 'fruit of the date-palm, dried date'; Kiri₆.gu.la; kiri 'orchard'; Lugalniŋlagare (PN); Saŋkud (ORACC takes sag-ku₅ as a name); ara 'times'; Nabasag (PN). ePSD2 šagsug: "empty; unproductive (said of date-palms)" (refs/epsd_summary_szagsug.txt).

**Format.** Each entry gives a number of date palms and the yield per tree (e.g. "35 trees (at) 4 sila"), followed by the unproductive trees, a total of trees, and the total of dates (zu₂-lum-bi). This is the standard Umma date-palm survey [general, not verified against a study this session].

**Arithmetic (Ur III: 1 gur = 300 sila, 1 barig = 60 sila, 1 ban₂ = 10 sila), checked by script:**
- kiri₆ of Lugal-niĝ-lagare (obv. i 7'-10'): trees 24 + 12 = 36 ✔; dates 24 × 5 = 120 sila = 2 barig ✔.
- obv. i 1'-5' (first section, beginning broken): visible 35 + 3 + 33 = 71 trees, total 137, so about 66 trees were in the lost lines. Dates of the visible lines: 35 × 4 + 3 × 3 = 149 sila; stated total 9 gur 2 barig 4 sila = 2,824 sila. Cannot be fully checked.
- obv. ii (a-ra₂ 1-kam section): preserved tree counts 39 + 36 + 31 + 45 + 75 = 226; stated total 323, so the lost first lines held 97 trees. Stated dates 14 gur 1 barig 2 ban₂ 8 sila = 4,288 sila. Cannot be fully checked.
- a-ra₂ 2-kam (obv. ii 10'-15'): trees 1 + 1 + 3 + 6 = 11 ✔; dates 30 + 20 + 30 + 30 = 110 sila = 1 barig 5 ban₂ ✔.
- rev. i (section ending with Lu-[...]): trees 4 + 3 + 3 + 6 + 19 + 6 + 22 + 19 + 9 + 15 + 51 = 157 ✔. Dates: 4×60 + 3×50 + 3×40 + 6×30 + 19×20 + 6×25 + 22×15 + 19×10 + 9×3 + 15×5 = 1,842 sila = 6 gur 4 ban₂ 2 sila. The ATF has "6(asz) 4(ban2) [x] sila3": the broken sila figure is probably 2 [restoration not verified].
- rev. ii (Ur-Šulpae): trees 35 + 15 + 36 + 69 + 45 + 15 + 29 + 13 + 6 + 29 + 63 = 355 = 5(geš₂) 5(u) 5 ✔. Dates: 35×60 + 15×50 + 36×40 + 69×30 + 45×20 + 15×15 + 29×10 + 13×5 + 6×25 + 29×3 = 8,077 sila = 26 gur 4 barig 3 ban₂ 7 sila ✔.
No scribal error found in the checkable sections.

**Obv. i 12'.** sag-ku₅: ORACC takes it as a personal name (Saŋkud). It is also a title, "canal inspector" [not verified which applies here].

**Left edge.** "[kab₂-du₁₁]-ga ša₃ gu₂-edin-na u₃ muš-bi-an-na": kab₂-du₁₁-ga "checked, inspection" (ePSD2 kabduga 'checked'); Gu-edina and Mušbiana are districts of the Umma province [not verified].

**Year.** Left edge 2: "[mu us₂-sa? ur]-bi₂-lum{ki} ba-hul". CDLI gives two dates, Šulgi 45 and Šulgi 46 (us2 year). Wiki Šulgi 46a is "mu us₂-sa ur-bi₂-lum{ki} ba-hul", "year after Urbilum was destroyed" (../batch6/refs/wiki_year_names_shulgi.txt), because Šulgi 45b records the defeat of Urbilum with Simurrum, Lullubum and Karhar. So if the restoration [mu us₂-sa] is right, the year is **Šulgi 46** ≈ 2047 BC (MC). CDLI's alternative Šulgi 45 would fit a year name without us₂-sa [not verified].

**Scholarly disagreement.** None found beyond the year alternatives in the CDLI date field.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; place values checked (la₂ forms: 4(u) la₂ 1 = 39, 2(u) la₂ 1 = 19, 1(u) la₂ 1 = 9, 1(geš₂) 1(u) la₂ 1 = 69). C: ša₃-su₃ 'unproductive' checked in ePSD2. D: —. E: year probably Šulgi 46; MC. F: four sections recomputed; two exact tree and date totals; broken sila figure in rev. i 12 estimated as 2. G: none. H: broken sections not checkable.

## P143541 — SAT 2, 0341
- CDLI: https://cdli.earth/artifacts/143541 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/143541)
- One-line description: Umma record of plucked (bar-su-ga) sheep and goats taken over by Ur-gigir, the shepherd (267 head), and by Manba (169 head); year "the en-priestess of Nanna was chosen by omen" (Šulgi 43).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 12973 (Yale Babylonian Collection)
- Date (CDLI): Šulgi.43.00.00
- Publications: SAT 2 341 (primary)
- Images: /workspace/sumerian-tablets/batch12/P143541/P143541.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 16, Wave 2
- **Category: Livestock; Textiles**
- **Confidence: Medium-high**

### Plain English
```
Ur-gigir the shepherd took charge of plucked animals: 110 ewes, 129 rams, 10 female lambs, and 18 male lambs. Manba took charge of 60 ewes, 95 rams, 4 female lambs, and 10 male lambs. The year is the one in which the priestess of Nanna was chosen by omen, the 43rd year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P143541 = SAT 2, 0341 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 5(u) u8 bar-su-ga 
2. 2(gesz2) 9(disz) udu-nita2 bar-su-ga 
3. 1(u) kir11 bar-su-ga 
4. 1(u) 8(disz) sila4-nita2 bar-su-ga 
5. ur-{gesz}<gigir> sipa i3-dab5 
@reverse 
1. 1(gesz2) u8 bar-su-ga 
2. 1(gesz2) 3(u) 5(disz) udu-nita2 bar-su-ga 
3. 4(disz) kir11 bar-su-ga 
4. 1(u) sila4-nita2 bar-su-ga 
5. ma-an-ba i3-dab5 
6. mu en {d}nanna masz2-e i3-pa3 
```

### Tentative translation
```
Obv. 1. 110 ewes, plucked (bar-su-ga),
2. 129 rams, plucked,
3. 10 female lambs, plucked,
4. 18 male lambs, plucked:
5. Ur-gigir, the shepherd, took charge of (them).
Rev. 1. 60 ewes, plucked,
2. 95 rams, plucked,
3. 4 female lambs, plucked,
4. 10 male lambs, plucked:
5. Manba took charge of (them).
6. Year: "The en-priestess of Nanna was chosen by means of the omen" (= Šulgi 43).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P143541.html, fetched 2026-12-21): u 'ewe'; barsuga 'a designation of sheep: without fleece'; udunita 'ram'; kir 'female lamb'; sila 'lamb'; nita 'male'; Urgigirak (PN); sipad 'shepherd'; dab 'to seize, take' (i₃-dab₅); ba 'to allot' (ORACC parses ma-an-ba as a verbal form); en 'priestess'; Nanna; maš 'goat' (maš₂-e); pad 'to choose'. ePSD2 barsuga: "a designation of sheep: without fleece; plucked fleece" (refs/epsd_summary_bar-su-ga.txt).

**bar-su-ga.** Sheep whose fleece has been plucked, i.e. after shearing/plucking season. The animals are counted after plucking, perhaps so that the wool could be accounted for separately [not verified].

**Obv. 5.** ur-{gesz}<gigir>: CDLI marks gigir as omitted by the scribe; restored.

**Rev. 5.** ma-an-ba: ORACC lemmatizes it as the verb ba 'to allot' with prefixes, but here it stands before i₃-dab₅ as the subject, so it is a personal name, Manba [reading as PN not verified, but position makes it likely] (methodology C: automatic lemmas are hints only).

**Numbers.** Obv.: 110 + 129 + 10 + 18 = 267. Rev.: 60 + 95 + 4 + 10 = 169. No totals written.

**Date.** "mu en {d}nanna masz2-e i3-pa3" = Šulgi 43 (short form of 43b "mu en-ubur-zi-an-na en-{d}nanna maš-e i₃-pa₃"; year-names.md). CDLI agrees. Šulgi 43 ≈ 2050 BC (MC). Note the spelling masz2-e (vs maš-e in the wiki).

**Scholarly disagreement.** None found; ORACC's verbal parse of ma-an-ba is probably wrong here.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; place values checked. C: bar-su-ga checked in ePSD2; ma-an-ba taken as PN against ORACC. D: i₃-dab₅. E: year = Šulgi 43; MC. F: sums 267 and 169. G: none. H: purpose of counting plucked sheep marked [not verified].

## P135085 — TRU 321
- CDLI: https://cdli.earth/artifacts/135085 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/135085)
- One-line description: Drehem disbursement of 1 fattened sheep and 1 fattened billy goat for the šeš-da-gu₇ (festival) of Nanna, day 1, from Nalu, in Ur; month u₅-bi₂-gu₇, Amar-Suen 4.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: ICP 0321
- Date (CDLI): Amar-Suen.04.02.01 ?, Amar-Suen.04.03.00 ?
- Publications: TRU 321 (primary)
- Images: /workspace/sumerian-tablets/batch12/P135085/P135085.jpg, /workspace/sumerian-tablets/batch12/P135085/P135085_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 17, Wave 2
- **Category: Offerings & Cult**
- **Confidence: High** (CDLI month uncertainty resolved by the tablet's own month name)

### Plain English
```
On day 1, 1 fattened sheep and 1 fattened billy goat for the šeš-da-gu festival of Nanna were disbursed from Nalu, in Ur. The month is u-bi-gu, the third month at Drehem. The year is the one in which Enmahgalana, priestess of Nanna, was installed, the 4th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P135085 = TRU 321 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu niga 1(disz) masz2-gal niga 
2. ses-da-gu7 {d}nanna-sze3 
3. iti u4 1(disz) ba-zal 
@reverse 
1. ki na-lu5-ta 
2. ba-zi 
3. sza3 uri5{ki}-ma 
4. iti u5-bi2{muszen}-gu7 
5. mu en-mah-gal-an-na en {d}nanna ba-hun 
```

### Tentative translation
```
Obv. 1. 1 fattened sheep, 1 fattened billy goat,
2. for the šeš-da-gu₇ (festival) of Nanna;
3. when 1 day of the month had passed (day 1).
Rev. 1. From Nalu
2. disbursed;
3. in Ur.
4. Month: u₅-bi₂-gu₇ (Drehem month 3).
5. Year: "Enmahgalana, en-priestess of Nanna, was installed" (= Amar-Suen 4).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P135085.html, fetched 2026-12-21): udu 'sheep'; niga 'fattened'; mašgal 'billy goat'; Ses.da.gu₇; Nanna; zal 'to pass'; Nalu (PN); zig 'to rise' (ba-zi); Urim; Ezemubiguk (MN); Enmahgalanak; en; huŋ. CDLI genre comment: "szesz.da.gu7 Nanna".

**Line 2.** ses-da-gu₇: ePSD2 lists a month name Zahdagu (MN), "wr. zaḫₓ(ŠEŠ)-da-gu₇ ... ses-ku₃-gu₇ ... ses", 101 attestations (refs/epsd_summary_ses-da-gu7.txt). The CDLI wiki glosses the Drehem month ses-da-gu₇ as "Piglet Feast" (../batch6/refs/wiki_ur_iii_calendars.txt). Here ses-da-gu₇ {d}nanna-še₃ is not the month (the month is given on the reverse as u₅-bi₂-gu₇) but the festival of the same name held for Nanna. So the animals were issued for the šeš-da-gu₇ festival of Nanna during the following month.

**Month: CDLI date mismatch.** CDLI's date field gives month 2 or month 3, both with "?". The tablet's own month is iti u₅-bi₂{muszen}-gu₇, which is Drehem month 3 (year-names.md; month table ../batch7/refs/ur3months.html). ses-da-gu₇ (month 2) appears only as the festival in line 2, which probably explains CDLI's alternative. The tablet's month is preferred (methodology A/E): **month 3**.

**Year.** "mu en-mah-gal-an-na en {d}nanna ba-hun" = Amar-Suen 4 (4b; year-names.md). CDLI agrees. Amar-Suen 4 ≈ 2041 BC (MC).

**Numbers.** 1 + 1 = 2 animals. No total written.

**Scholarly disagreement.** None found beyond the CDLI month uncertainty.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked; CDLI month uncertainty noted. B: ATF verbatim. C: ses-da-gu₇ checked in ePSD2 and the CDLI wiki. D: —. E: month = 3 by the tablet; year = AS 4; MC. F: counts only. G: none. H: festival interpretation Medium-high.

## P123895 — OIP 121, 165
- CDLI: https://cdli.earth/artifacts/123895 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/123895)
- One-line description: Drehem receipt (partly restored) of 2 sheep, 3 billy goats, 1 goat and 4 lambs (total 10) from Abba-saga, taken over by Inta'ea; month ezem-Ana, Amar-Suen 4.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: OIM A04914 (Institute for the Study of Ancient Cultures, Chicago)
- Date (CDLI): Amar-Suen.04.10.01
- Publications: OIP 121 165 (primary)
- Images: /workspace/sumerian-tablets/batch12/P123895/P123895.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 18, Wave 2
- **Category: Livestock; Receipts & Transactions**
- **Confidence: Medium** (several lines restored)

### Plain English
```
On day 1, 2 sheep, 3 billy goats, 1 goat, and 4 lambs, 10 animals in all, came from Abba-saga, and Inta'ea took charge. Both names are restored. The month is ezem-Ana, the tenth month at Drehem, also partly restored. The year is the one in which Enmahgalana, priestess of Nanna, was installed, the 4th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P123895 = OIP 121, 165 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) udu 
2. 3(disz) masz2-gal 1(disz) masz2 
3. 4(disz) sila4 
4. u4# 1(disz@t)-kam 
5. [ki ab-ba]-sa6#-ga-[ta] 
@reverse 
1. [in-ta-e3-a] 
2. [i3-dab5] 
3. [...] 
4. [iti ezem]-an-na 
5. [mu] en-mah-gal-an-na en {d}nanna ba-hun 
@left 
1. 1(u) udu# 
 
 
```

### Tentative translation
```
Obv. 1. 2 sheep,
2. 3 billy goats, 1 goat,
3. 4 lambs,
4. day 1,
5. [from Abba]-saga;
Rev. 1. [Inta'ea]
2. [took charge of (them)].
3. [...]
4. [Month: ezem]-Ana (Drehem month 10).
5. [Year]: "Enmahgalana, en-priestess of Nanna, was installed" (= Amar-Suen 4).
Left 1. 10 sheep (and goats).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P123895.html, fetched 2026-12-21): udu 'sheep'; mašgal 'billy goat'; maš 'goat'; sila 'lamb'; ud 'day'; Abbasaga (PN); Intaʾeʾa (PN); dab 'to seize, take'; Ezemanak (MN); Enmahgalanak; en; Nanna; huŋ 'to hire'.

**Numbers.** 2 + 3 + 1 + 4 = 10 = left edge "1(u) udu". ✔ (udu as the general term for small cattle in the total.)

**Restorations.** Lines obv. 5 and rev. 1-2 and 4 are restored by CDLI in brackets; rev. 3 is lost. The restorations fit the standard Drehem formula ki PN-ta ... PN i₃-dab₅, with Abba-saga as the chief livestock official and Inta'ea as receiving official [not verified for this tablet].

**Date.** Day 1 (u₄ 1-kam). Month ezem-an-na = Drehem month 10 before ŠS 3 (year-names.md). Year = Amar-Suen 4 (4b). CDLI (Amar-Suen.04.10.01) agrees. ≈ 2041 BC (MC).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: —. D: —. E: year = AS 4; CDLI agrees; MC. F: total 10 matches left edge. G: none. H: restorations attributed to CDLI.

## P020283 — VS 25, 077
- CDLI: https://cdli.earth/artifacts/20283 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/20283)
- One-line description: Early Dynastic Girsu record of levee/dyke work measured in nindan: 100 nindan of the dyke of the field beside the forest of Ambar, done by Ur-dam, the farmer; 350 nindan at the front weir and 30 nindan at the rear weir, done by Sur; measured by En-iggal, overseer, for Bara-namtara, wife of Lugalanda, ruler of Lagaš; year 2.
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: VAT 04670 (Vorderasiatisches Museum, Berlin)
- Date (CDLI): Lugalanda.02.00.00
- Publications: VS 25 77 (primary)
- Images: /workspace/sumerian-tablets/batch12/P020283/P020283.jpg, /workspace/sumerian-tablets/batch12/P020283/P020283_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 19, Wave 2
- **Category: Labor & Personnel; Agriculture (irrigation)**
- **Confidence: Medium** (units clear; exact sense of a-igi / a-egir and surₓ open)

### Plain English
```
Ur-dam the farmer made 100 nindan of the dyke of the field beside the forest of Ambar. Sur, that name uncertain, made 350 nindan at the front water work and 30 nindan at the rear, those works uncertain. En-iggal the overseer measured the dyke for Bara-namtara, wife of Lugalanda, ruler of Lagaš. It is year 2.
```

### Transliteration (CDLI ATF)
```
&P020283 = VS 25, 077 
#version: 0.4 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 1(gesz2@c) 4(u@c) {ninda}nindax(DU) 
2. e GAN2 da tir ambar{ki}-ka# 
3. ur#-dam# 
@column 2 
1. engar 
2. e-ak 
3. 6(gesz2@c)# la2# 1(u@c)# {ninda#}nindax(DU) a-igi 
4. 3(u@c) {ninda#}nindax(DU) a-egir4 
@reverse 
1. surx(ERIM)-re2 e-ak 
2. e GAN2 da-tir-ambar{ki}-ka 
3. en-ig-gal 
@column 4 
1. nu-banda3# 
2. mu-gid2 
3. bara2-nam-tar-ra 
4. dam lugal#-an-da 
5. ensi2 
@column 5 
1. lagasz#{ki}-ka 2(|ASZxDISZ@t|) 
```

### Tentative translation
```
Obv. i 1. 100 nindan,
2. (of) the dyke (e) of the field beside the forest of Ambar,
3. Ur-dam,
ii 1. the farmer,
2. made (e-ak).
3. 350 nindan, front water(-work?) (a-igi),
4. 30 nindan, rear water(-work?) (a-egir),
Rev. 1. Sur (?) made.
2. The dyke of the field beside the forest of Ambar:
3. En-iggal,
iv 1. the overseer,
2. measured (it) (mu-gid₂),
3. (for) Bara-namtara,
4. wife of Lugalanda,
5. ruler
v 1. of Lagaš. Year 2.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ed3b (refs/oracc_P020283.html, fetched 2026-12-21): nindan 'a unit of length'; eg 'levee, dyke' (e); ašag 'field'; dag 'side' (da); tir 'forest'; Ambar; Urdam (PN); engar 'farmer'; ak 'to do'; lal 'less'; aʾigi 'a weir or dam'; aʾegir 'a weir or dam'; Surₓ.re₂; Eniggal (PN); nubanda 'overseer, captain'; gid 'to be long' (mu-gid₂); Baranamtarak; dam 'spouse'; Lugalanda; ensik 'ruler'; Lagaš.

**Numbers / metrology.** ED length: 1 nindan ≈ 6 m (metrology.md). 1(geš₂) 4(u) = 100 nindan ≈ 600 m; 6(geš₂) la₂ 1(u) = 360 − 10 = 350 nindan ≈ 2,100 m; 3(u) = 30 nindan ≈ 180 m. These are lengths of dyke/canal work. No total is written; 100 + 350 + 30 = 480 nindan ≈ 2,880 m if all belong together [not verified].

**nindax(DU).** The sign DU used as the length unit nindan (ORACC nindan).

**Obv. i 2.** e GAN₂ da tir ambar{ki}-ka = "the dyke of the field at the side of the forest of Ambar". Rev. 2 writes da-tir-ambar as one unit.

**Obv. ii 3-4.** a-igi and a-egir₄: ORACC glosses both as "a weir or dam". Literally "front water" and "back water"; perhaps the upstream and downstream parts of the water-work [not verified].

**Rev. 1.** surₓ(ERIM)-re₂: ORACC treats it as a name (Surₓ.re₂). Could also be a term [not verified].

**mu-gid₂.** "measured" (literally "made long"), the standard verb for the overseer's measuring of work.

**Date.** Year 2 of Lugalanda as ruler (CDLI Lugalanda.02). Absolute dates for ED Lagaš rulers are disputed; no MC year is given.

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC ED IIIb lemmas checked; hand copy looked at. B: ATF verbatim; nindan identified as length unit, not bread. C: a-igi/a-egir from ORACC. D: ED e-ak. E: Lugalanda year 2. F: lengths converted with ≈. G: none. H: uncertainties marked.

## P211795 — SANTAG 6, 290
- CDLI: https://cdli.earth/artifacts/211795 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/211795)
- One-line description: Umma offering record: flours, dates and groats for Nergal "of the city outskirts", plus eša and dabin flour for Ur-Ninmug, from Šara-kam; sealed with the governor's seal (Ayakala, ensi of Umma); month nesag, Šu-Suen 5.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: Erm 08025 (State Hermitage Museum, St. Petersburg)
- Date (CDLI): Šū-Suen.05.04.00 (us2 year)
- Publications: SANTAG 6 290 (primary)
- Images: /workspace/sumerian-tablets/batch12/P211795/P211795.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 20, Wave 2
- **Category: Offerings & Cult**
- **Confidence: Medium-high**

### Plain English
```
Flour, dates, and groats went for Nergal of the city outskirts: 3 sila of sig flour, 1 sila of dates, 5 sila of gu flour, 3 sila of eša flour, and 3 sila of dub-dub flour. One sila of eša flour and 1 sila of dabin went for Ur-Ninmuga. They came from Šara-kam under the governor’s seal. The month is nesag, the fourth month at Umma. The year is the year after King Šu-Suen built the Amorite wall, his 5th year. The seal names Ayakala, governor of Umma, servant of Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P211795 = SANTAG 6, 290
#atf: lang sux
@tablet
@obverse
1. 3(disz) sila3 zi3 sig15
2. 1(disz) sila3 zu2-lum
3. 5(disz) sila3 zi3-gu
4. 3(disz) sila3 esza
5. 3(disz) sila3 zi3 dub-dub
6. {d}ne3-eri11-gal iri bar-ra
@reverse
1. 1(disz) esza
2. 1(disz) dabin
3. ur-{d}nin-mug-ga
4. ki {d}szara2-kam-ta
5. kiszib3 ensi2-ka
6. iti nesag
$ seal impression
7. mu us2-sa {d}szu-{d}suen lugal#-e bad3 mar-tu# mu-du3
@seal 1
@column 1
1. {d}szu-{d}suen
2. lugal kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
@column 2
1. a-a-kal-la
2. ensi2
3. umma{ki}
4. ARAD2-zu
```

### Tentative translation
```
Obv. 1. 3 sila of sig₁₅ flour,
2. 1 sila of dates,
3. 5 sila of gu-flour,
4. 3 sila of eša-flour,
5. 3 sila of dub-dub flour:
6. (for) Nergal of the outskirts of the city (iri bar-ra).
Rev. 1. 1 (sila of) eša-flour,
2. 1 (sila of) dabin (barley groats),
3. (for) Ur-Ninmuga;
4. from Šara-kam;
5. sealed by the governor (kišib₃ ensi₂-ka).
6. Month: nesag (Umma month 4).
7. Year after "Šu-Suen, the king, built the Amorite wall" (= Šu-Suen 5).
Seal i 1. Šu-Suen,
2. mighty king,
3. king of Ur,
4. king of the four quarters;
ii 1. Ayakala,
2. governor
3. of Umma,
4. your servant.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P211795.html, fetched 2026-12-21): sila; zid 'flour'; sig₁₅ (zi₃ sig₁₅); zulum 'date'; zidgu 'a type of flour'; eša 'a fine flour'; ziddubdub 'a flour heap' (zi₃ dub-dub); Nergal; iri 'city'; bar 'outside, (other) side'; dabin 'semolina, barley grits'; Ur.nin.mug.ga; Šarakam (PN); kišib; ensik 'governor'; Ezemnesaŋ (MN); us 'follow'; Šusuen; bad 'wall'; MAR.TU 'westerner'; du 'build'; kalag 'strong'; Ayakala (PN); Umma; arad 'servant'.

**Flour types.** zi₃ sig₁₅: a flour quality; the reading of SIG₇/SIG₁₅ in this context is not settled [not verified]. zi₃-gu: "a type of flour" (ORACC). eša: "a fine flour". zi₃ dub-dub: ORACC "a flour heap"; perhaps flour for scattering/heaping in offerings [not verified]. dabin: "semolina, barley grits".

**Obv. 6.** {d}ne₃-eri₁₁-gal iri bar-ra: Nergal "of the outside of the city", i.e. a shrine of Nergal outside the city [not verified].

**Rev. 1-3.** The unit is omitted: "1 esza, 1 dabin" probably means 1 sila each [not verified]. Ur-Ninmuga is presumably a person receiving the flour, not the goddess Ninmug [not verified].

**Numbers.** Obv.: 3 + 1 + 5 + 3 + 3 = 15 sila; rev.: 1 + 1 = 2 (sila). No total written.

**Date.** Month nesag = Umma month 4 (year-names.md). Year "mu us₂-sa {d}szu-{d}suen lugal-e bad₃ mar-tu mu-du₃" = Šu-Suen 5 (../batch6/refs/wiki_year_names_shu-suen.txt, 5; year-names.md). CDLI agrees. Šu-Suen 5 ≈ 2031 BC (MC). The seal names Ayakala, ensi of Umma, as servant of Šu-Suen.

**Scholarly disagreement.** None found; flour terminology is only loosely defined.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: flour types from ORACC, with uncertainty. D: —. E: year = ŠS 5; CDLI agrees; MC. F: sums of sila. G: none. H: uncertainties marked.

## P128031 — RA 075, 087 11
- CDLI: https://cdli.earth/artifacts/128031 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/128031)
- One-line description: Badly damaged Ur III tablet of uncertain provenience listing persons (Ur-li, Ur-Šulpae, ...), "1 mina of silver" (?), and a "messenger"; much of the text is lost.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Administrative
- Museum no.: CFC 107
- Date (CDLI): --.--.00.00 (no date)
- Publications: RA 75 p. 87 11 (primary)
- Images: /workspace/sumerian-tablets/batch12/P128031/P128031.jpg, /workspace/sumerian-tablets/batch12/P128031/P128031_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 21, Wave 2
- **Category: Accounts & Inventories**
- **Confidence: Low** (fragmentary)

### Plain English
```
Most of this tablet is lost, and the kind of record is uncertain. The names Ur-li and Ur-Šulpae survive, with perhaps 1 mina of silver, some barley and reed, a messenger, Irib, and perhaps Lugal-zi.
```

### Transliteration (CDLI ATF)
```
&P128031 = RA 075, 087 11 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) ur-li 
2. 1(disz) ur-{d}szul-pa-e3 
3. [...] 1(disz) ma ku3 
4. [x] un sze gi 3(u) 
5. lu2 kin-gi4-a SU 
@reverse 
1. i-ri-ib# [x] 
2. na lu2-[...] 
3. [...] 
4. [...] 
5. 1(disz) x x [...] 
6. 1(disz) lugal-zi#? [...] 
```

### Tentative translation
```
Obv. 1. 1 (person:) Ur-li,
2. 1 (person:) Ur-Šulpae,
3. [...] 1 mina of silver (?),
4. [...] ... barley, reed (?), 30,
5. messenger ... (SU)
Rev. 1. Irib [...]
2. ... [...]
3.-4. (lost)
5. 1 ... [...]
6. 1 (person:) Lugal-zi (?) [...]
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P128031.html, fetched 2026-12-21): Ur.LI (PN); Uršulpaeak (PN); Ma.ku₃ (read as a name by ORACC); še 'barley'; gi 'reed'; lu 'person'; kiŋgia 'messenger'; Irib (PN); Lugal.zi.

**Line 3.** "1(disz) ma ku₃": if ma stands for ma-na, "1 mina of silver" (≈ 500 g, metrology.md). ORACC reads Ma.ku₃ as a name. Low confidence.

**Line 4.** "[x] un sze gi 3(u)": unclear; perhaps quantities of barley and reeds, with 30 [not verified].

**Line 5.** lu₂ kin-gi₄-a "messenger"; the following SU is unclear.

**Photo and copy.** The photo (P128031.jpg) shows a worn tablet with several lines lost; the hand copy (P128031_l.jpg) shows hatching over much of the reverse, consistent with the ATF.

**Date.** No date preserved.

**Numbers / metrology.** 1 mina (if read so); 30 (unclear unit).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked; photo and copy looked at. B: ATF verbatim. C: ma ku₃ possibly mina of silver. D: —. E: no date. F: —. G: none. H: most lines left uncertain.

## P134590 — TMH NF 1-2, 280 + 328
- CDLI: https://cdli.earth/artifacts/134590 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/134590)
- One-line description: Nippur cattle record: 2 plow oxen, 3 plow cows, 1 suckling male calf and 1 old cow, (making up?) a plow team (gu₄ si-la / apin) of Ur-gula; month sig₄-ga; year after "the Amorite wall was built" (Šu-Suen 5).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Administrative
- Museum no.: HS 1280 + HS 1328
- Date (CDLI): Šū-Suen.05.03.00 (us2 year)
- Publications: TMH NF 1-2 280 + 328 (primary); OrAnt 15 p. 323 (collation)
- Images: /workspace/sumerian-tablets/batch12/P134590/P134590.jpg, /workspace/sumerian-tablets/batch12/P134590/P134590_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 22, Wave 2
- **Category: Livestock**
- **Confidence: Medium** (some damaged signs; gu₄ si-la unclear)

### Plain English
```
The plow team of Ur-gula is listed as 2 plow oxen, 3 plow cows, 1 suckling male calf, and 1 old cow. A further line mentions Dumuzida. The month is sig-ga, the third month at Nippur. The year is the year after the Amorite wall was built, the 5th year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P134590 = TMH NF 1-2, 280 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) gu4#?-gesz# 
2. 3(disz) ab2-gesz 
3. 1(disz) amar-nita ga 
# sic nita 
4. 1(disz) ab2 szu-gi4 
5. gu4 si-la 
@reverse 
1. apin ur-gu-la 
2. x {d}dumu-zi-da 
3. iti sig4-ga 
4. mu us2-sa bad3 mar-tu ba-du3 

```

### Tentative translation
```
Obv. 1. 2 plow oxen (gu₄-ĝeš),
2. 3 plow cows (ab₂-ĝeš),
3. 1 suckling male calf (amar-nita ga),
4. 1 old cow (ab₂ šu-gi₄),
5. oxen ... (gu₄ si-la)
Rev. 1. (of) the plow (team) of Ur-gula;
2. ... Dumuzida;
3. Month: sig₄-ga (Nippur month 3).
4. Year after "the Amorite wall was built" (= Šu-Suen 5).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P134590.html, fetched 2026-12-21): gud 'ox'; ŋeš 'tree'; ab 'cow'; amar 'young'; nita 'male'; ga 'milk'; šugi 'senior, elder, old'; Si.la (ORACC reads si-la as a name); apin '(seed) plow'; Urgula (PN); Dumuzida (PN); Sigušubaŋar (MN; the Nippur month sig₄-ga); us 'follow'; bad 'wall'; MAR.TU; du 'build'.

**Lines 1-2.** gu₄-ĝeš and ab₂-ĝeš: "ox/cow of the wood", i.e. draft animals yoked to the plow [not verified this session]. Line 1 signs are damaged (#).

**Line 3.** amar-nita ga "male calf (fed on) milk", suckling calf. CDLI notes "sic nita".

**Line 4.** ab₂ šu-gi₄ "old cow" (šugi 'old').

**Line 5 - rev. 1.** gu₄ si-la / apin ur-gu-la. ORACC reads si-la as a personal name, which is unlikely. si-la may mean "assigned, delivered" or be part of a term for a plow team [not verified]. Rev. 1 apin ur-gu-la "the plow (team) of Ur-gula".

**Rev. 2.** "x {d}dumu-zi-da": the first sign is illegible; perhaps a second person or a title [not verified]. The hand copy (P134590_l.jpg) shows the reverse with a hatched damaged area in the middle.

**Numbers.** 2 + 3 + 1 + 1 = 7 animals. No total written.

**Date.** Month sig₄-ga = Nippur month 3 (../batch6/refs/wiki_ur_iii_calendars.txt; ../batch7/refs/ur3months.html). Year "mu us₂-sa bad₃ mar-tu ba-du₃" = Šu-Suen 5 (year after ŠS 4, the Amorite wall; year-names.md). CDLI agrees. ≈ 2031 BC (MC).

**Scholarly disagreement.** None found; gu₄ si-la unexplained.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked; copy looked at. B: ATF verbatim. C: si-la not accepted as PN. D: —. E: month 3 Nippur; year = ŠS 5; MC. F: 7 animals. G: none. H: uncertainties marked.

## P100081 — AAS 094
- CDLI: https://cdli.earth/artifacts/100081 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/100081)
- One-line description: Umma record of a barley deficit (arrears) of 22 gur 3 barig 4 ban₂ 3⅓ sila from the checked field (yield), (of) the third plow ox-team, ox ...; foreman Lu-Šara, son of Alla; Šulgi 44.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: AO 19732 (Musée du Louvre, Paris)
- Date (CDLI): Šulgi.44.00.00
- Publications: AAS 94 (primary)
- Images: /workspace/sumerian-tablets/batch12/P100081/P100081.jpg, /workspace/sumerian-tablets/batch12/P100081/P100081_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 23, Wave 2
- **Category: Cereals & Foodstuffs; Accounts & Inventories**
- **Confidence: Medium** (line 5 broken; gu₄-suhub₂ unclear)

### Plain English
```
The deficit from the checked field yield is 22 gur 3 barig 4 ban and 3 and 1/3 sila of barley, of the third plow ox-team. A further ox term is uncertain. The foreman is Lu-Šara, son of Alla. The year is the one in which Simurrum and Lullubum were destroyed for the ninth time, the 44th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P100081 = AAS 094 
#atf: lang sux 
@tablet 
@obverse 
1. 2(u) 2(asz) 3(barig) 4(ban2) 3(disz) 1/3(disz) sila3 sze gur 
2. la2-ia3 GAN2# kab2-du11#-ga 
3. gu4 apin 3(disz)-kam 
4. gu4-suhub2 
5. ugula lu2-{d}szara2 dumu al-la [...]-dam 
6. mu si-mu-ru-um{ki} lu-lu-bu-um{ki} a-ra2 1(u) la2 1(disz)-kam-asz ba-hul 
```

### Tentative translation
```
Obv. 1. 22 gur 3 barig 4 ban₂ 3⅓ sila of barley,
2. deficit (la₂-ia₃) of the checked field (yield) (GAN₂ kab₂-du₁₁-ga),
3. (of) the third plow ox-team (gu₄ apin 3-kam),
4. ... oxen (gu₄-suhub₂) (?);
5. foreman: Lu-Šara, son of Alla, [...];
6. Year: "Simurrum and Lullubum were destroyed for the ninth time" (= Šulgi 44).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P100081.html, fetched 2026-12-21): sila; še 'barley'; gur; laʾu 'arrears' (la₂-ia₃); iku (GAN₂); kabduga 'checked'; gudapin 'plow ox'; suhub 'a description of oxen' (gu₄-suhub₂); ugula 'overseer, foreman'; Lušara (PN); Alla (PN); Simurrum; Lulubum; ara 'times'; lal 'less'; hulu 'bad'.

**Numbers / metrology.** 2(u) 2(aš) = 22 gur (the tens precede the gur sign, as usual). 22 × 300 + 3 × 60 + 4 × 10 + 3⅓ = 6,600 + 180 + 40 + 3⅓ = 6,823⅓ sila ≈ 6,823 l.

**Line 2.** la₂-ia₃ "arrears, deficit" (ORACC laʾu); GAN₂ kab₂-du₁₁-ga "the field (yield) checked/inspected" (kabduga 'checked'). So the deficit is the shortfall of the inspected field yield.

**Lines 3-4.** gu₄ apin 3-kam "the third plow team"; gu₄-suhub₂: ORACC suhub 'a description of oxen', exact sense unclear [not verified].

**Line 5.** The end is broken; [...]-dam may be part of a verb or name.

**Year.** "mu si-mu-ru-um{ki} lu-lu-bu-um{ki} a-ra₂ 1(u) la₂ 1(disz)-kam-asz ba-hul": 10 − 1 = 9, "for the ninth time" = Šulgi 44 (44b; year-names.md). CDLI agrees. ≈ 2049 BC (MC).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; 22 gur place value checked; 1/3 sila noted. C: la₂-ia₃, kab₂-du₁₁-ga from ORACC. D: —. E: year = Šulgi 44; MC. F: 6,823⅓ sila. G: none. H: gu₄-suhub₂ uncertain.

## P221140 — DP 490
- CDLI: https://cdli.earth/artifacts/221140 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/221140)
- One-line description: Early Dynastic Girsu round tablet listing furniture and household goods: beds of boxwood and mes-halub wood, chairs, ivory pins, rings, bitumen baskets, chests, a boat model (?), brewing vats, millstones, a flask and pots; no totals or names preserved.
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: AO 13696 (Musée du Louvre, Paris)
- Date (CDLI): 00.00.00.00 (no date)
- Publications: DP 490 (primary)
- Images: /workspace/sumerian-tablets/batch12/P221140/P221140.jpg, /workspace/sumerian-tablets/batch12/P221140/P221140_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 24, Wave 2
- **Category: Household Goods & Furniture; Accounts & Inventories**
- **Confidence: Low-medium** (many rare object terms)

### Plain English
```
This round tablet lists household goods, with no totals or names. There are beds of boxwood and of mes-halub wood, some made with cords and one not, chairs including two of boxwood that may be inlaid, large and small ivory pins, wooden rings perhaps of a whip and of an axe, baskets with dry bitumen and empty baskets, a reed chest perhaps empty, blocks of šer-bil wood, a barge that may be a model, empty chests, brewing vats, millstones perhaps, a bed headboard, copper objects, wild-sheep horns perhaps, a block of igi-bur stone, an empty flask of 3 sila, a tisa pot, and two further items whose names are unclear.
```

### Transliteration (CDLI ATF)
```
&P221140 = DP 490 
#version: 0.2 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 1(asz@c) nu2 {gesz}taskarin esz2 ak 
2. 1(asz@c) nu2 mes ha-lu-ub2 esz2 ak 
3. 1(asz@c) {gesz}dur2-gar {gesz}szu4 
4. 2(asz@c) {gesz}dur2-gar {gesz}taskarin du8-a 
@column 2 
1. 1(asz@c) {gesz}na2 {gesz}taskarin esz2 nu-ak 
2. 8(asz@c) zu2 am-si ha-har-ra gal-gal 
3. 2(asz@c) zu2 am-si ha-har-ra tur-tur 
4. 8(asz@c) {gesz}har gesz usan3 
5. 1(asz@c) {gesz}har gesz ha-zi 
@column 3 
1. 2(asz@c) pisan 2(barig@c) esir2 had2 
2. 1(asz@c) pisan gid2-da su3 
3. 1(asz@c) pisan sag su3 
4. 1(asz@c) dub gesz-gi su3-su3 
5. 1(asz@c) {gesz}ellag szer7{sze3}-bil kusz3 2(disz@t) 
6. 2(asz@c) {gesz}ellag szer7{sze3}-bil kusz3 1(disz@t) kiszib3-la2 1(disz@t) 
@reverse 
@column 1 
1. 1(asz@c) {gesz}ma2-gid2 
2. 2(asz@c) dub-|NIR&NIR| su3 
3. 4(asz@c) {gesz}lam-ri kas 
4. 1(asz@c) 1(asz@c) ur5-nig2-gul 
5. 1(asz@c) {gesz}sag-erim2-nu2 
@column 2 
1. 5(asz@c) hi?-na NIG2 uruda 
2. 2(asz@c) a2 szeg9 im-ma2 
3. 1(asz@c) lagab {na4}igi-bur 
4. 1(asz@c) szagan 3(disz@t) sila3 su3 
5. 1(asz@c) ti-sa2 im-UD-DISZ 
@column 3 
1. 2(asz@c) kin-gur-ra 
```

### Tentative translation
```
Obv. i 1. 1 bed (nu₂) of boxwood, made with cords (eš₂ ak),
2. 1 bed of mes-halub wood, made with cords,
3. 1 chair (dur₂-ĝar) ... (ĝeššu₄),
4. 2 chairs of boxwood, inlaid/spread (?) (du₈-a).
ii 1. 1 bed (ĝešna₂) of boxwood, not made with cords,
2. 8 large ivory (zu₂ am-si) pins/pegs (ha-har-ra),
3. 2 small ivory pins/pegs,
4. 8 wooden rings (of) a whip (?),
5. 1 wooden ring (of) an axe (?).
iii 1. 2 baskets (pisan) of 2 barig, (with) dry bitumen,
2. 1 long basket, empty,
3. 1 ... basket, empty,
4. 1 tablet/chest (?) of reed, empty (?),
5. 1 block (ellag) of šer₇-bil wood, 2 cubits,
6. 2 blocks of šer₇-bil wood, 1 cubit (and) 1 hand-span (?).
Rev. i 1. 1 (model?) barge/tow-boat (ĝešma₂-gid₂),
2. 2 chests (?) (dub-|NIR&NIR|), empty,
3. 4 brewing vats (for) beer,
4. 1 + 1 millstone (?),
5. 1 headboard of a bed (ĝešsaĝ-erim₂-nu₂).
ii 1. 5 ... copper objects,
2. 2 horns of a wild sheep (?) ...,
3. 1 block of igi-bur stone,
4. 1 flask (šaĝan) of 3 sila, empty,
5. 1 tisa-pot ...
iii 1. 2 ... (kin-gur-ra).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ed3b (refs/oracc_P221140.html, fetched 2026-12-21): ŋešnud 'bed'; taškarin 'box tree, boxwood'; eš 'rope, thong, string'; ak 'to do'; mes 'a tree, hackberry'; halub 'a tree'; durŋar 'chair'; šu 'basket' (ĝeššu₄); du 'to spread' (du₈-a); zu 'ivory' (zu₂); amsi 'elephant'; haharrana 'a type of peg or pin'; gal 'big'; tur 'small'; har 'ring'; usan 'whip'; hazin 'ax'; bisaŋ 'basket'; esir 'bitumen, pitch'; ah 'to dry' (had₂); gid 'long'; sug 'empty' (su₃); saŋ 'head'; dub 'tablet'; ŋešgi 'reed thicket'; su 'to sink' (su₃-su₃); lagab 'block' (ORACC reads {gesz}ellag as lagab); šerbil 'a tree'; kuš 'cubit'; kišibla 'hand, wrist'; magid 'a tow-boat, barge'; dub.NIR&NIR 'a chest?'; lamdre 'brewing vat'; kaš 'beer'; araniŋgul 'a type of millstone'; saŋerim 'head board of a chair or bed'; urud 'copper'; a 'arm' (a₂); šeg 'an animal, wild sheep or mountain goat'; igibur 'a stone or stone object'; šaŋan 'a flask'; sila; tisa 'a pot'; kiŋgura 'a commodity'.

**Beds.** eš₂ ak "made with cords/ropes", probably beds with cord netting; eš₂ nu-ak "not made with cords" [not verified].

**Obv. iii 5-6.** {gesz}ellag: ORACC reads lagab 'block'. Lengths: 2 cubits (≈ 1 m) and 1 cubit (≈ 0.5 m); kiszib₃-la₂ 'hand, wrist' may be a fraction of a cubit [not verified].

**Rev. i 4.** "1(asz@c) 1(asz@c)" is an unusual way to write 2, perhaps two separate items [not verified].

**Numbers.** Counts of objects only; no totals. Capacity: obv. iii 1 pisan 2(barig) — ED Lagaš barig = 36 sila, so 2 barig = 72 sila; rev. ii 4 šagan 3 sila.

**Hand copy.** The copy (P221140_l.jpg) shows a round tablet with three columns on each side, the last reverse column mostly blank, consistent with the ATF.

**Date.** None.

**Scholarly disagreement.** None found; many terms are rare and glosses tentative.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC ED IIIb lemmas checked; copy looked at. B: ATF verbatim. C: object terms from ORACC, glosses marked tentative. D: —. E: no date. F: ED capacity units named. G: none. H: uncertainties marked.

## P105208 — BCT 1, 106
- CDLI: https://cdli.earth/artifacts/105208 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/105208)
- One-line description: Drehem disbursement of 10 grass-fed sheep for the soldiers (aga₃-us₂) and 10 grass-fed billy goats for the couriers (kas₄), (to) the kitchen, on day 8, from Ur-ku-nuna; Šu-Suen 5.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: A.0615_1982
- Date (CDLI): Šū-Suen.05.05.08 (us2 year)
- Publications: BCT 1 106 (primary)
- Images: /workspace/sumerian-tablets/batch12/P105208/P105208.jpg, /workspace/sumerian-tablets/batch12/P105208/P105208_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 25, Wave 2
- **Category: Livestock; Receipts & Transactions**
- **Confidence: High**

### Plain English
```
On day 8, 10 grass-fed sheep for the soldiers and 10 grass-fed billy goats for the couriers, for the kitchen, were disbursed from Ur-ku-nuna, via the scribe Hulal, with Arad-ĝu responsible. The month is ki-siki-Ninazu. The year is the year after King Šu-Suen built the Amorite wall called Muriq-Tidnim, his 5th year. The edge counts 20 sheep and goats.
```

### Transliteration (CDLI ATF)
```
&P105208 = BCT 1, 106 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) udu u2 
2. mu aga3-us2-e-ne-sze3 
3. 1(u) masz2-gal u2 
4. mu kas4-e-ne-sze3 
5. e2-muhaldim 
6. ARAD2-mu maszkim 
@reverse 
1. u4 8(disz)-kam 
2. ki ur-ku3-nun-na-ta 
3. ba-zi 
4. giri3 hu-la-al dub-sar 
5. iti ki-siki-{d}nin-a-zu 
6. mu us2-sa {d}szu-{d}suen lugal uri5{ki}-ma-ke4 bad3 mar-tu mu-ri-iq-ti-id-ni-im mu-du3 
@left 
1. 2(u) udu 
```

### Tentative translation
```
Obv. 1. 10 grass-fed sheep,
2. for (mu ...-še₃) the soldiers;
3. 10 grass-fed billy goats,
4. for the couriers (kas₄);
5. (for) the kitchen (e₂-muhaldim);
6. Arad-ĝu₁₀, responsible official.
Rev. 1. Day 8,
2. from Ur-ku-nuna
3. disbursed;
4. via Hulal, the scribe.
5. Month: ki-siki-Ninazu.
6. Year after "Šu-Suen, king of Ur, built the Amorite wall (called) Muriq-Tidnim" (= Šu-Suen 5).
Left 1. 20 sheep (and goats).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P105208.html, fetched 2026-12-21): udu 'sheep'; u 'grass, herb' (u₂ 'grass-fed'); mu 'name' (mu ...-še₃ 'for'); agaʾus 'a professional soldier'; mašgal 'billy goat'; kaš 'runner, courier'; emuhaldim 'kitchen'; Aradŋu (PN); maškim; ud 'day'; UrKugnunak (PN); zig (ba-zi); Hulal (PN); dubsar; Kisikininazuk (MN); Šusuen; Urim; bad 'wall'; MAR.TU; Muriqtidnim; du 'build'.

**u₂.** "grass-fed", as opposed to niga "fattened (with grain)".

**mu ...-še₃.** "for the sake of, for" (purpose).

**Numbers.** 10 + 10 = 20 = left edge "2(u) udu" ✔.

**Date.** Day 8. Month ki-siki-Ninazu = Drehem month 5 from ŠS 4 on (after the reform še-sag₁₁-ku₅ became month 1; year-names.md). CDLI gives month 5, which agrees. Year = Šu-Suen 5 (full form with Muriq-Tidnim). CDLI agrees. ≈ 2031 BC (MC).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: u₂ 'grass-fed'. D: —. E: month number checked for post-ŠS 4 calendar; year = ŠS 5; MC. F: total 20 matches. G: none. H: —.

## P101338 — AnOr 07, 043
- CDLI: https://cdli.earth/artifacts/101338 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/101338)
- One-line description: Drehem record: 78 grass-fed sheep and 42 grass-fed billy goats (total 120) from Inta'ea, taken over by Ku-Nanna, the governor (ensi₂); month ezem-mah, Šu-Suen 7.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: MM 0147
- Date (CDLI): Šū-Suen.07.10.00
- Publications: AnOr 7 43 (primary); MVN 18 43 (history); AuOr. Suppl. 11 43 (history)
- Images: /workspace/sumerian-tablets/batch12/P101338/P101338.jpg, /workspace/sumerian-tablets/batch12/P101338/P101338_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 26, Wave 2
- **Category: Livestock; Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Ku-Nanna the governor took charge of 78 grass-fed sheep and 42 grass-fed billy goats, 120 in all, from Inta'ea. The month is ezem-mah, the lofty festival. The year is the one in which King Šu-Suen destroyed the land of Zabšali, his 7th year.
```

### Transliteration (CDLI ATF)
```
&P101338 = AnOr 07, 043 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 1(u) 8(disz) udu u2 
2. 4(u) 2(disz) masz2-gal u2 
3. ki in-ta-e3-a-ta 
4. ku3-{d}nanna ensi2 i3-dab5 
@reverse 
1. iti ezem-mah 
2. mu {d}szu-{d}suen lugal uri5{ki}-ma-ke4 ma-da za-ab-sza-li{ki} mu-hul 
@left 
1. 2(gesz2) udu 
```

### Tentative translation
```
Obv. 1. 78 grass-fed sheep,
2. 42 grass-fed billy goats,
3. from Inta'ea:
4. Ku-Nanna, the governor, took charge of (them).
Rev. 1. Month: ezem-mah ("lofty festival").
2. Year: "Šu-Suen, king of Ur, destroyed the land of Zabšali" (= Šu-Suen 7).
Left 1. 120 sheep (and goats).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P101338.html, fetched 2026-12-21): udu 'sheep'; u 'grass'; mašgal 'billy goat'; Intaʾeʾa (PN); KugNanna (PN); ensik 'governor'; dab 'to seize, take'; Ezemmah (MN); Šusuen; Urim; mada 'land'; Zabšali; hulu 'bad'.

**Numbers.** 1(geš₂) 1(u) 8 = 78; 4(u) 2 = 42; 78 + 42 = 120 = 2(geš₂) on the left edge ✔.

**Line 4.** ku₃-{d}nanna ensi₂: which city Ku-Nanna governed is not stated [not verified].

**Date.** Month ezem-mah = Drehem month 10 from ŠS 4 on (year-names.md). CDLI gives month 10, which agrees. Year = Šu-Suen 7 (7b). CDLI agrees. ≈ 2029 BC (MC).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim; place values checked. C: —. D: i₃-dab₅. E: month and year agree with CDLI; MC. F: total 120 matches. G: none. H: —.

## P103194 — AUCT 1, 349
- CDLI: https://cdli.earth/artifacts/103194 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/103194)
- One-line description: Girsu record of 3 sheep carcasses taken out of the palace sheepfold: 2 carried to the "new house" via Ur-Ningirsu, and 1 for Ahuzu, the messenger of the king's boat, via Lugal-ur; month GAN₂-maš, Amar-Suen 3.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: AUAM 73.1180 (Andrews University)
- Date (CDLI): Amar-Suen.03.01.00
- Publications: AUCT 1 349 (primary)
- Images: /workspace/sumerian-tablets/batch12/P103194/P103194.jpg, /workspace/sumerian-tablets/batch12/P103194/P103194_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 27, Wave 2
- **Category: Livestock**
- **Confidence: Medium-high**

### Plain English
```
Three sheep carcasses were taken from the palace sheepfold. Two were carried to the new house via Ur-Ningirsu. One went for Ahuzu, messenger of the king’s boat, via perhaps Lugal-ur. The month is GAN-maš, the first month at Girsu. The year is the one in which the throne of Enlil was fashioned, the 3rd year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P103194 = AUCT 1, 349 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) ad7 udu 
2. e2-gibil-sze3 ba-de6 
3. giri3 ur-{d}nin-gir2-su 
4. 1(disz) ad7 udu 
5. a-hu-zu lu2 kin-gi4-a ma2 lugal 
@reverse 
$ blank space 
1. giri3 lugal-ur2? 
2. zi-ga 
3. e2-udu e2-gal-ta 
4. iti GAN2-masz 
5. mu gu-za {d}en-lil2-la2 ba-dim2
```

### Tentative translation
```
Obv. 1. 2 carcasses (ad₇) of sheep,
2. carried to the new house (e₂-gibil);
3. via Ur-Ningirsu.
4. 1 carcass of a sheep,
5. (for) Ahuzu, messenger of the king's boat;
Rev. 1. via Lugal-ur (?).
2. Expenditure (zi-ga)
3. from the sheepfold of the palace (e₂-udu e₂-gal-ta).
4. Month: GAN₂-maš (Girsu month 1).
5. Year: "The throne of Enlil was fashioned" (= Amar-Suen 3).
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P103194.html, fetched 2026-12-21): adda 'corpse' (ad₇); udu 'sheep'; E₂.gibil; de 'to carry' (ba-de₆); ŋiri 'via'; UrNinŋirsuk (PN); A.hu.zu (PN); kiŋgia 'messenger'; ma 'ship, boat'; lugal 'king'; Lugal.ur₂ (PN); ziga 'expenditure'; eʾuduk 'sheephouse'; egal 'palace'; Burumaš (MN); guza 'chair, stool'; Enlil; dim 'to create, fashion'. ePSD2 adda 'corpse', wr. ad₇ (LU₂ˢ) etc. (refs/epsd_summary_ad7.txt).

**ad₇ udu.** Dead sheep, carcasses, issued from the palace sheepfold, probably for consumption or hides [not verified].

**Obv. 2.** e₂-gibil-še₃ "to the new house"; ORACC treats E₂.gibil as a name.

**Rev. 1.** lugal-ur₂?: the last sign is uncertain.

**Numbers.** 2 + 1 = 3 carcasses. No total written.

**Date.** Month GAN₂-maš = Girsu month 1 (../batch7/refs/ur3months.html). CDLI gives month 1, agreeing. Year "mu gu-za {d}en-lil₂-la₂ ba-dim₂" = Amar-Suen 3 (short form of 3b "... {d}gu-za mah {d}en-lil₂-la₂ ša₃ hul₂-la in-dim₂"; year-names.md). CDLI agrees. ≈ 2042 BC (MC).

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: ad₇ 'corpse' checked in ePSD2. D: —. E: Girsu month 1; year = AS 3; MC. F: 3 carcasses. G: none. H: use of carcasses not verified.

## P109389 — Georgica 1.3.1
- CDLI: https://cdli.earth/artifacts/109389 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/109389)
- One-line description: Umma sealed receipt for 54 copper hoes weighing 26⅓ minas 5 shekels and 13 copper sickles weighing 2⅓ minas 3 shekels, "worked/repaired" (kin dub₂-ba), from Dadaga; weighed by the governor; sealed with the seal of Ur-Lisi, ensi of Umma, servant of Šulgi; month pa₄-u₂-e, Šulgi 46.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: OIM A02854 (Institute for the Study of Ancient Cultures, Chicago)
- Date (CDLI): Šulgi.46.11.00
- Publications: Georgica 1.3.1 (primary)
- Images: /workspace/sumerian-tablets/batch12/P109389/P109389.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 28, Wave 2
- **Category: Metals; Tools & Equipment**
- **Confidence: Medium-high** (kin dub₂-ba open)

### Plain English
```
Fifty-four copper hoes weighing 26 and 1/3 minas 5 shekels, and 13 copper sickles weighing 2 and 1/3 minas 3 shekels, perhaps worked or repaired, came from Dadaga. The governor weighed them. The month is pa-u-e, the eleventh month at Umma. The year is the one in which Kimaš was destroyed, the 46th year of King Šulgi. The seal names Ur-Lisi, governor of Umma, servant of Šulgi.
```

### Transliteration (CDLI ATF)
```
&P109389 = Georgica 1.3.1
#atf: lang sux
@tablet
@obverse
1. 5(u) 4(disz) {uruda}ha-bu3-da
2. ki#-la2#-bi 2(u) 6(disz) 1/3(disz) ma-na 5(disz) gin2
3. 1(u) 3(disz) {uruda}gur10
4. ki-la2-bi 2(disz) 1/3(disz) ma-na 3(disz) gin2
@reverse
1. kin dub2-ba
2. ki da#-da-ga-ta
3. ensi2#-ke4 i3#-la2
$ blank space
# seal impression
4. iti pa4-u2-e
5. mu ki-masz{ki} ba-hul
@seal 1
@column 1
1. {d}szul-gi
2. nita kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
@column 2
1. ur-{d}li9-si4
2. ensi2
3. umma{ki}
4. ARAD2-zu

```

### Tentative translation
```
Obv. 1. 54 copper hoes (habuda),
2. their weight: 26⅓ minas 5 shekels;
3. 13 copper sickles (gur₁₀),
4. their weight: 2⅓ minas 3 shekels;
Rev. 1. worked/repaired (?) (kin dub₂-ba);
2. from Dadaga;
3. the governor weighed (them) out.
4. Month: pa₄-u₂-e (Umma month 11).
5. Year: "Kimaš was destroyed" (= Šulgi 46).
Seal i 1. Šulgi,
2. mighty man,
3. king of Ur,
4. king of the four quarters;
ii 1. Ur-Lisi,
2. governor
3. of Umma,
4. your servant.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ur3 (refs/oracc_P109389.html, fetched 2026-12-21): habuda 'hoe, ax'; kila 'weight'; mana 'mina'; giŋ 'shekel'; kin 'sickle' (gur₁₀); kiŋ 'work' + dub 'to smash, crush' (kin dub₂-ba); Dadaga (PN); ensik 'governor'; la 'to hang, balance' (i₃-la₂); Paʾuʾe (MN); Kimaš; Šulgir; nita; kalag; Urim; anubda 'quarter'; limmu 'four'; Urlisin (PN); Umma; arad 'servant'. ePSD2 habuda 'hoe, ax' (refs/epsd_summary_habuda.txt).

**Weights (1 mina = 60 shekels ≈ 500 g; 1 shekel ≈ 8.33 g; metrology.md).**
- Hoes: 26⅓ minas 5 shekels = 26 × 60 + 20 + 5 = 1,585 shekels ≈ 13.2 kg. Per hoe: 1,585 / 54 ≈ 29.35 shekels ≈ 244 g.
- Sickles: 2⅓ minas 3 shekels = 120 + 20 + 3 = 143 shekels ≈ 1.19 kg. Per sickle: 143 / 13 = 11 shekels ≈ 92 g exactly.
The sickles' weight divides evenly by 13, which suggests a standard weight of 11 shekels per sickle.

**Rev. 1.** kin dub₂-ba: ORACC lemmatizes kiŋ 'work' + dub 'smash'. Perhaps "repaired/reforged work" or "beaten (metal) work" [not verified]. Low-medium.

**Rev. 3.** ensi₂-ke₄ i₃-la₂ "the governor weighed (them)"; la₂ 'to weigh'.

**Date.** Month pa₄-u₂-e = Umma month 11. Year "mu ki-masz{ki} ba-hul" = Šulgi 46 (short form of 46b "... ki-maš{ki} hu-ur₅-ti{ki} u₃ ma-da-bi u₄ 1-a mu-hul"; year-names.md). CDLI agrees. ≈ 2047 BC (MC). The seal is that of Ur-Lisi, ensi of Umma, servant of Šulgi.

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC lemmas checked. B: ATF verbatim. C: kin dub₂-ba uncertain. D: ergative ensi₂-ke₄. E: year = Šulgi 46; MC. F: weights converted to shekels; sickles exactly 11 shekels each. G: none. H: kin dub₂-ba marked.

## P221404 — TSA 43
- CDLI: https://cdli.earth/artifacts/221404 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/221404)
- One-line description: Early Dynastic Lagaš record of orchard produce: strings of apples (358), strings of figs (20) and grapes (8 ban₂) delivered by the gardeners E-ku, Ur-ki and E-ta-e, and handed over by them; Šul-me, the overseer, brought (them) into the Woman's House; year 1 (of Lugalanda, per CDLI).
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: not listed (Lagaš/Girsu by content)
- Genre: Administrative
- Museum no.: MRAH O.0011 (Royal Museums of Art and History, Brussels)
- Date (CDLI): Lugalanda.01.00.00
- Publications: TSA no. 43 (primary); RIAA (1925) 026 (history)
- Images: /workspace/sumerian-tablets/batch12/P221404/P221404.jpg, /workspace/sumerian-tablets/batch12/P221404/P221404_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 29, Wave 2
- **Category: Agriculture (orchards); Food & Provisions**
- **Confidence: High for numbers; Medium for wording**

### Plain English
```
Gardeners delivered orchard produce. E-ku brought 130 strings of apples and 4 ban of grapes. Ur-ki brought 90 strings of apples and 3 ban of grapes. E-ta-e brought 138 strings of apples, 20 strings of figs, and 1 ban of grapes. The total is 358 strings of apples, 20 strings of figs, and 1 barig 2 ban of grapes. Šul-me the overseer brought them into the Woman’s House. It is year 1.
```

### Transliteration (CDLI ATF)
```
&P221404 = TSA 43 
#version: 0.2 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 2(gesz2@c) 1(u@c) nig2-du3-a {gesz}haszhur 
2. 4(ban2@c) gesztin 
3. e2-ku4 
4. 1(gesz2@c) 3(u@c) nig2-du3-a {gesz}haszhur 
@column 2 
1. 3(ban2@c) gesztin 
2. ur-ki 
3. 2(gesz2@c) 2(u@c) la2 2(asz@c) nig2-du3-a {gesz}haszhur 
4. 2(u@c) nig2-du3-a {gesz}pesz3 
5. 1(ban2@c) gesztin 
@reverse 
@column 1 
1. e-ta-e11 
@column 2 
1. szu-nigin2 6(gesz2@c) la2 2(asz@c) nig2-du3-a {gesz}haszhur 
2. 2(u@c) nig2-du3-a {gesz}pesz3 
3. 1(barig@c) 2(ban2@c) gesztin 
@column 3 
1. nu-kiri6-ke4-ne 
2. szu-a bi2-gi4 
3. szul-me 
4. nu-banda3 
5. e2-munus-a i3-kux(DU) 1(|ASZxDISZ@t|) 
```

### Tentative translation
```
Obv. i 1. 130 strings (nig₂-du₃-a) of apples,
2. 4 ban₂ of grapes:
3. E-ku.
4. 90 strings of apples,
ii 1. 3 ban₂ of grapes:
2. Ur-ki.
3. 138 strings of apples,
4. 20 strings of figs,
5. 1 ban₂ of grapes:
Rev. i 1. E-ta-e.
ii 1. Total: 358 strings of apples,
2. 20 strings of figs,
3. 1 barig 2 ban₂ of grapes.
iii 1. The gardeners
2. delivered (them) (šu-a bi₂-gi₄);
3. Šul-me,
4. the overseer,
5. brought (them) into the Woman's House (e₂-munus). Year 1.
```

### Notes / uncertain words
**Lemmas.** ORACC epsd2/admin/ed3b (refs/oracc_P221404.html, fetched 2026-12-21): niŋduʾa 'a string of fruit'; hašhur 'apple (tree)'; ŋeštin 'vine, grapevine'; E₂.ku₄ (PN); Urki (PN); lal 'less'; peš 'fig'; Etae (PN); šuniŋin 'total'; nukirik 'gardener'; šu 'hand' + gi 'to turn, return' (šu-a bi₂-gi₄); Šul.me (PN); nubanda 'overseer, captain'; emi 'queen's household' (e₂-munus); kur 'to enter, to be brought in'.

**Parallel.** Very similar to Nik 1, 145 (P221914, batch 5): same gardeners E-ku, Ur-ki and E-ta-e, same products and the same closing formula, but there En-iggal is the overseer and the year is Lugalanda 2. This tablet names Šul-me as overseer of the Woman's House and is dated year 1.

**Arithmetic (ED Lagaš: barig = 6 ban₂, ban₂ = 6 sila; metrology.md).**
- Apples: 2(geš₂) 1(u) = 130; 1(geš₂) 3(u) = 90; 2(geš₂) 2(u) la₂ 2 = 140 − 2 = 138. Total 130 + 90 + 138 = 358 = 6(geš₂) la₂ 2 = 360 − 2 ✔.
- Figs: 20 = 20 ✔.
- Grapes: 4 + 3 + 1 = 8 ban₂ = 1 barig 2 ban₂ ✔ (48 sila ≈ 48 l).
All totals exact.

**Rev. iii 2.** šu-a bi₂-gi₄ "delivered" (literally "returned into the hand").

**Date.** Year 1, written with the ASZxDIŠ numeral; CDLI: Lugalanda.01. No absolute MC date given for ED Lagaš.

**Scholarly disagreement.** None found.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; ORACC ED IIIb lemmas checked; parallel P221914 compared. B: ATF verbatim; curved numerals read. C: nig₂-du₃-a 'string of fruit'. D: —. E: year 1. F: all three totals exact in ED units. G: none. H: —.

## P228533 — MSL 07, 198 V07
- CDLI: https://cdli.earth/artifacts/228533 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/228533)
- One-line description: Old Babylonian Nippur school tablet with a section of the lexical list Ura (Hh II, vessel section): zahum-basin, lahanum-flask, zadrum, wine jar, "new pot", sab-jars for syrup, sesame oil, ghee, first-quality oil and lard.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Lexical
- Museum no.: UM 29-13-076 (Penn Museum, Philadelphia)
- Date (CDLI): not listed
- Publications: MSL 7 198 V07 (primary); Veldhuis EEN p. 335 (history)
- Images: /workspace/sumerian-tablets/batch12/P228533/P228533.jpg, /workspace/sumerian-tablets/batch12/P228533/P228533_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: random draw (seed 20261221), hit 30, Wave 2
- **Category: Lexical & School Texts**
- **Confidence: Medium-high** (list; glosses from DCCLT; line 5 differs from the composite)

### Plain English
```
This school tablet lists vessels: a basin, a flask, a zadrum vessel that may be a drainage tile, a wine jar, a pot that the longer list calls a new pot, and jars for syrup, sesame oil, ghee, first-quality oil, and lard. The rest of the column is broken.
```

### Transliteration (CDLI ATF)
```
&P228533 = MSL 07, 198 V07
#atf: use lexical
#link: def A = Q000040 = OB Nippur ur5-ra 2
# UM 29-13-076 = MSL 07: 198 = V7
@tablet
# reverse ur5-ra 1
@obverse
1. {dug}[za-hu-um]
>>A 259
2. {dug}la-ha-nu#-um
>>A 260
3. {dug}za-ad-ru-um
>>A 261
4. dug gesztin-na
>>A 262
5. dug NE@s-la2
>>A 263
6. {dug}sab#
>>A 264
7. {dug}sab lal3#
>>A 265
8. {dug}sab i3-gesz#
>>A 266
9. {dug}sab i3-nun#
>>A 267
10. {dug}sab i3 [sag]
>>A 268
11. [{dug}]sab# i3# [szah]
>>A 269
$ rest of column broken
```

### Tentative translation
```
1. [zahum]-vessel (basin),
2. lahanum-vessel (flask),
3. zadrum-vessel (drainage tile?),
4. wine jar,
5. "NE-la₂" pot (composite: gibil-la₂, "new pot"),
6. sab-jar,
7. sab-jar for syrup (lal₃),
8. sab-jar for sesame oil,
9. sab-jar for ghee (i₃-nun),
10. sab-jar for [first-quality] oil,
11. sab-jar for [lard].
(rest of column broken)
```

### Notes / uncertain words
**Parallel source.** DCCLT edition of this tablet (ORACC dcclt, refs/oracc_P228533.html, fetched 2026-12-21), which matches the CDLI ATF, and the composite OB Nippur Ura 2 (Q000040, refs/oracc_Q000040.html). The ATF links lines to composite lines 259-269. DCCLT composite glosses: 259 dug za-ḫu-um 'basin'; 260 dug la-ḫa-nu-um 'flask'; 261 dug za-ad-ru-um 'drainage tile'; 262 dug ŋeštin-na 'vessel for wine'; 263 dug gibil-la₂ 'new pot'; 264 dug sab 'jar'; 265 dug sab lal₃ 'jar for syrup'; 266 dug sab i₃-ŋeš 'jar for sesame oil'; 267 dug sab i₃-nun 'jar for ghee'; 268 dug sab i₃ [saŋ] 'jar for first-quality oil'; 269 dug sab i₃ [šaḫ] 'jar for lard'.

**Line 5.** The tablet writes dug NE@s-la₂, while the composite has dug gibil-la₂ "new pot" (gibil = NE). CDLI's "NE@s" marks a variant form of the NE sign. Probably the same entry [not verified].

**Reverse.** The ATF header says "# reverse ur5-ra 1", and the CDLI genre comment says the reverse has Forerunner Hh 3 (reed section), but the reverse is not transliterated in the ATF. The photo (P228533.jpg) shows writing on the other side. So only the obverse is translated here.

**Genre.** Lexical list, not a connected text; translation gives the dictionary meanings of the entries.

**Date.** None.

**Numbers / metrology.** None.

**Scholarly disagreement.** None found beyond the line 5 sign variant.

### Revised after review (2026-12-21)
Self-review against methodology.md (no external review yet). A: CDLI record and ATF obtained; DCCLT edition and composite checked. B: ATF verbatim. C: glosses from DCCLT. D: n/a (list). E: no date. F: n/a. G: line 5 variant noted. H: reverse not transliterated.

## P141975 — ViOr 8/1, 033
- CDLI: https://cdli.earth/artifacts/141975 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/141975)
- One-line description: Ur III Umma sealed receipt: 60 bundles of reed and 11 talents of manu-wood (willow?), under the sealed document of Lu-kalla, within the bala; month Min-eš (Umma month 7), year after Anšan was destroyed (Šulgi 35). Reverse sealed by Lu-kalla the scribe, son of Lugal-en-nun.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: UPS — (Università Pontificia Salesiana, Rome, Italy)
- Dimensions: 40.0 x 40.0 x 16.0 mm (H x W x T)
- Date (CDLI): Šulgi.35.07.00 (us2 year)
- Publications: ViOr 8/1 033 (primary)
- Images: /workspace/sumerian-tablets/batch13/P141975/P141975.jpg, /workspace/sumerian-tablets/batch13/P141975/P141975_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Sixty bundles of reed and 11 talents of manu wood, perhaps willow, were received under the sealed document of Lu-kalla, within the bala. The month is Min-eš, the seventh month at Umma. The year is the year after Anšan was destroyed, the 35th year of King Šulgi. The seal names Lu-kalla, scribe, son of Lugal-en-nun.
```

### Transliteration (CDLI ATF)
```
&P141975 = ViOr 8/1, 033 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) sa gi 
2. 1(u) 1(asz) gu2 {gesz}ma-nu 
3. kiszib3 lu2-kal-la 
4. sza3 bala-a 
5. iti min-esz3 
6. mu us2-sa an-sza-an{ki} ba-hul 
@reverse 
$ blank space 
# seal impression 
@seal 1 
1. lu2-kal-la 
2. dub-sar 
3. dumu lugal-en-nun
```

### Tentative translation
```
Obv. 1. 60 bundles (sa) of reed (gi),
2. 11 talents (gu2) of manu-wood ({gesz}ma-nu; willow?),
3. sealed document (kiszib3) of Lu-kalla,
4. within the bala (sza3 bala-a),
5. month: Min-eš (Umma month 7),
6. year after Anšan was destroyed (mu us2-sa an-sza-an{ki} ba-hul).
Rev. (blank space; seal impression)
Seal 1. 1. Lu-kalla,
2. scribe (dub-sar),
3. son of Lugal-en-nun.
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P141975/html, fetched 2026-12-21 with curl -k; refs/oracc_P141975.html). BDTNS not consulted.

Glosses follow ORACC: sa 'bundle; reed-bundle' (ePSD2 sa [BUNDLE], 8,820 attestations), gi 'reed, cane', gun 'load; a unit of weight, talent' (ePSD2 gun [LOAD], written gu2), manu 'a wood, perhaps willow; cornel wood' (ePSD2, 1,405 attestations; DCCLT OB Nippur Ura 01 l. 42 glosses ŋeš ma-nu 'willow'), kišib 'cylinder seal; sealed tablet', bala 'to turn' (administrative 'bala', the rotating provincial obligation), us 'to follow' (us2-sa 'year after'), Anšan, hulu 'bad', dubsar 'scribe', dumu 'child, son'.

Numbers: 1(geš2) = 60 bundles (place value geš2 = 60). 1(u) 1(aš) = 11 talents; in the talent notation the unit is written with the AŠ sign, so 1(aš) = 1. 11 talents ≈ 330 kg at 1 talent ≈ 30 kg (metrology.md; modern value only as a reader's aid). The '1(aš)' reading as one unit is standard for gu2 [Medium-high].

The reed bundles and the wood are listed without a verb. 'kiszib3 PN' = 'sealed document of PN' marks the receipt as sealed by Lu-kalla, whose seal (name, 'scribe', 'son of Lugal-en-nun') is rolled on the reverse. The photo (P141975.jpg) shows the seal impression on the reverse; I did not read the seal from the photo independently.

'sza3 bala-a' = 'within the bala', the rotating obligation by which Umma supplied goods and labour (cf. batch 6 note on P211784); general interpretation [standard, not re-verified this session].

Month min-eš3 = Umma month 7 (year-names.md, CDLI wiki ur_iii_calendars). CDLI's date field Šulgi.35.07 agrees.

Year: the tablet writes 'mu us2-sa an-sza-an{ki} ba-hul' = 'year after the year: Anšan was destroyed' = Šulgi 35 (CDLI wiki year_names_shulgi, entry 35; refs/wiki_year_names_shulgi.txt). 34c is 'mu an-ša-an{ki} ba-hul' (without us2-sa) and 36a is 'mu us2-sa an-ša-an{ki} ba-hul mu us2-sa-a-bi' (second year after), so the form here is unambiguous (High). Šulgi 35 ≈ 2058 BC (MC; Šulgi 2092-2045 MC, year n ≈ 2093 − n). CDLI's date field Šulgi.35 agrees.

No ETCSL parallel (administrative tablet).


## P106367 — BIN 03, 560
- CDLI: https://cdli.earth/artifacts/106367 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/106367)
- One-line description: Ur III Puzriš-Dagan (Drehem) livestock record: 1 sheep from Nalu, taken in charge by Duga; 'therefrom' 1 sheep taken in charge by Ur-mes in month Ezem-mah; dated month Ezem-mekiĝal, year the boat (ibex of the abzu) was caulked (Šu-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: NBC 03137 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not listed
- Date (CDLI): Šū-Suen.02.09.00, Šū-Suen.02.11.00
- Publications: BIN 3 560 (primary); CBCY 3 137, NBC 03137 (citation)
- Images: /workspace/sumerian-tablets/batch13/P106367/P106367.jpg, /workspace/sumerian-tablets/batch13/P106367/P106367_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Receipts & Transactions; Accounts & Inventories**
- **Confidence: Medium-high**

### Plain English
```
Duga took charge of 1 sheep from Nalu. Out of that, Ur-mes took charge of 1 sheep in the month Ezem-mah, the ninth month at Drehem. The tablet is dated to Ezem-mekiĝal, the eleventh month, of the year the boat, the ibex of the abzu, was caulked, the 2nd year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P106367 = BIN 03, 560 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu 
2. ki na-lu5-ta 
3. du11-ga i3-dab5 
4. sza3-bi-ta 
5. 1(disz) udu 
6. ur-mes i3-dab5 iti ezem-mah 
@reverse 
1. iti ezem-me-ki-gal2 
2. mu ma2-dara3-abzu ba-ab-du8
```

### Tentative translation
```
Obv. 1. 1 sheep (udu),
2. from Nalu (ki na-lu5-ta),
3. Duga (du11-ga) took in charge (i3-dab5).
4. Out of it (sza3-bi-ta):
5. 1 sheep
6. Ur-mes took in charge, month Ezem-mah (Drehem month 9).
Rev. 1. Month: Ezem-mekiĝal (Drehem month 11).
2. Year: the boat, ibex of the abzu, was caulked (mu ma2-dara3-abzu ba-ab-du8).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P106367/html, fetched 2026-12-21, curl -k; refs/oracc_P106367.html).

Glosses: udu 'sheep'; ki … -ta 'from'; dab5 = dab 'to seize, take, hold; to take charge of' (ePSD2, 13,608 attestations); šag-bi-ta = sza3-bi-ta 'therefrom, out of it' (formulae.md); ma2-dara3-abzu: ORACC lemmatizes the whole as the object name Madurahabzu, du8 'to caulk'.

'du11-ga' (obv. 3): ORACC's automatic lemmatization reads it as the verb dug4 'to speak'. In the standard Drehem formula 'ki PN1-ta PN2 i3-dab5' the slot after ki PN1-ta is the recipient's name, so I take du11-ga as the personal name Duga (Medium-high). ORACC lemmas are hints only (methodology.md C).

Structure: 1 sheep came from Nalu and was taken in charge by Duga. 'Out of it' 1 sheep was then taken in charge by Ur-mes in month Ezem-mah, while the tablet itself is dated in month Ezem-mekiĝal. So the single sheep appears to have passed from Duga to Ur-mes two months later, and the phrase 'out of it' records that onward transfer (Medium). Since both quantities are 1, there is no arithmetic to check.

Months: before Šu-Suen 3 the Drehem calendar has ezem-mah = month 9 and ezem-me-ki-gal2 = month 11 (year-names.md). CDLI's date field 'Šū-Suen.02.09.00, Šū-Suen.02.11.00' matches both months.

Year: 'mu ma2-dara3-abzu ba-ab-du8' is the short form without {d}en-ki. Šu-Suen 2b is 'mu {d}šu-{d}suen lugal uri2{ki}-ma-ke4 ma2 dara3-abzu {d}en-ki in-dim2 mu-du8' ('Šu-Suen, king of Ur, made/caulked the boat of Enki, the ibex of the abzu'); 3a is 'mu us2-sa ma2 dara3-abzu {d}en-ki ba-ab-du8 ba-dim2' (CDLI wiki year_names_shu-suen; refs/wiki_year_names_shu-suen.txt; year-names.md). The passive ba-ab-du8 is the wording of 3a, so conventionally this short form is Šu-Suen 2, and CDLI's date field (Šū-Suen.02) agrees, but a dropped us2-sa (= Šu-Suen 3) cannot be excluded from the wording alone. Šu-Suen 2 ≈ 2034 BC (MC; Šu-Suen 2035-2027 MC).

**Scholarly disagreement (short year form).** Conventional identification Šu-Suen 2 (wiki 2b; CDLI date field); a dropped us2-sa would give Šu-Suen 3 (wiki 3a). Our choice: Šu-Suen 2, alternative noted (year-names.md, P122896; scholarship-review.md disagreement 11).

No ETCSL parallel (administrative tablet).


## P230166 — EEN 321, CBS 06686
- CDLI: https://cdli.earth/artifacts/230166 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/230166)
- One-line description: Old Babylonian Nippur school tablet, fragment of OB Nippur Ura 1 (the list of trees): fig, apple, quince, še-nu, še-dug, še-še, tamarisk and šaršabidu trees (composite lines 12-22). CDLI and DCCLT record a tu-ta-ti syllabic exercise on the reverse, which the CDLI ATF does not transliterate.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Lexical (Obv: OB Hh1 (gi_: Hh 3-7); Rev: tu-ta-ti Obv. gi#, rev. TUTATI.)
- Museum no.: CBS 06686 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Date (CDLI): not listed
- Publications: Veldhuis EEN p. 321, CBS 6686 (primary)
- Images: /workspace/sumerian-tablets/batch13/P230166/P230166.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Scholarly/Lexical Texts; School Work**
- **Confidence: Medium-high**

### Plain English
```
This school tablet lists trees: fig, apple, quince, the chaste tree, two other kinds of tree called še-dug and še-še, tamarisk, single tamarisk, mountain tamarisk, and two kinds of šaršabidu tree. The other side has a writing exercise that is not transliterated.
```

### Transliteration (CDLI ATF)
```
&P230166 = CBS 06686
#atf: use lexical
#link: def A = Q000039 = OB Nippur Ur5-ra 01 (wood)
#link: def B = Q000078 = Ur5-ra 03 (wood)
#link: def C = Q000079 = Ur5-ra 04 (wood)
#link: def D = Q000080 = Ur5-ra 05 (wood)
#link: def E = Q000081 = Ur5-ra 06 (wood)
#link: def F = Q000082 = Ur5-ra 07a (wood)
#link: def G = Q000304 = Ur5-ra 07b (wood)
@obverse
@column 1
1. [...] pesz3#
>>A 12
||B 29
2. [...] haszhur
>>A 13
||B 32
3. [...] haszhur-kur
>>A 14
||B 33
4. gesz# sze-nu
>>A 16
||B 49
5. gesz# sze-du10
>>A 15
||B 50
6. gesz sze-sze
>>A 17
||B 52
7. gesz# szinig
>>A 18
||B 67
8. gesz# szinig#-dili
>>A 19
||B 72
9. [...] szinig#-kur-ra#
>>A 20
||B 68
10. [...] szarx(NE)-sza4-bid3
>>A 21
||B 53
11. [...]-szarx(NE)-sza4-bid3
>>A 22
||B 54
```

### Tentative translation
```
Obv. col. i (line numbers of DCCLT OB Nippur Ura 01 = Q000039)
1. [...] ⸢fig tree⸣ (pesz3)                         (Ura 01 l. 12: ŋeš peš₃ 'fig tree')
2. [...] apple tree (haszhur)                       (l. 13: ŋeš ḫašḫur 'apple tree')
3. [...] quince tree (haszhur-kur)                  (l. 14: ŋeš ḫašḫur kur-ra 'quince tree')
4. ⸢(wood)⸣ še-nu (chaste tree)                      (l. 16: ŋeš še-nu 'chaste tree')
5. ⸢(wood)⸣ še-dug (a type of tree)                  (l. 15: ŋeš še-dug₃ 'type of tree')
6. (wood) še-še (a type of tree)                    (l. 17: ŋeš še-še 'type of tree')
7. ⸢(wood)⸣ tamarisk (szinig)                        (l. 18: ŋeš šinig 'tamarisk')
8. ⸢(wood)⸣ single tamarisk (szinig-dili)            (l. 19: ŋeš šinig dili 'single tamarisk')
9. [...] ⸢mountain⸣ tamarisk (szinig-kur-ra)         (l. 20: ŋeš šinig kur-ra 'mountain tamarisk')
10. [...] šaršabidu (szarx(NE)-sza4-bid3; a type of tree)  (l. 21: ŋeš šar₉-ša₄-bid₃ 'type of tree')
11. [...]-šaršabidu (a type of tree)                (l. 22: ŋeš mes šar₉-ša₄-bid₃ '... mes tree')
(The English glosses in brackets are DCCLT's glosses of the composite, given as identifications of the list entries, not as sentences.)
```

### Notes / uncertain words
Parallel source: DCCLT tablet page (oracc.museum.upenn.edu/dcclt/P230166/html) and the DCCLT composite OB Nippur Ura 01 (…/dcclt/Q000039/html), both fetched 2026-12-21 with curl -k (refs/dcclt_P230166.html, refs/dcclt_Q000039.txt). The ATF links each line to Q000039 (A) and to Q000078 (B, 'Ur5-ra 03 (wood)'). Lexical lists are not ETCSL texts; no ETCSL parallel applies.

The list is acrographic: every entry begins with the determinative ŋeš 'wood, tree', which is lost at the left edge in lines 1-3 and 9-11. Line 11 keeps only the end '-szarx(NE)-sza4-bid3'; the composite has 'ŋeš mes šar₉-ša₄-bid₃' there, so the lost part is probably 'gesz mes' (Medium).

Variants against the composite: line 3 writes 'haszhur-kur' where the composite has 'ḫašḫur kur-ra' (without -ra). Lines 4-5 are in the reverse order of the composite: the tablet has še-nu (composite l. 16) before še-du10 (composite l. 15). DCCLT's tablet page reads the same lines in the same order (refs/dcclt_P230166.html). The botanical identifications are DCCLT's; 'apple' for ḫašḫur and 'quince' for ḫašḫur kur-ra are conventional approximations.

**Scholarly disagreement (order of še-dug₃ / še-nu).** The composite puts še-dug₃ before še-nu; this tablet has še-nu first. This is a manuscript variant in the sequence, not a reading problem. Our choice: keep the tablet's order.

Reverse: CDLI's genre comment says 'Rev: tu-ta-ti' and DCCLT's tablet page gives the reverse as '(1 line missing) *ma / *mi / *mu-ma-mi / [*]šu / [*]**⸢ša⸣** / [*]ši!', i.e. a tu-ta-ti syllabic exercise. The CDLI ATF transliterates only the obverse, so the reverse is not in the transliteration above. The reverse on the photo (P230166.jpg) is worn; I could not read it. Because the reverse is a syllabic exercise, the tablet is also filed as school work.

No date. Old Babylonian ≈ 1900-1600 BC (CDLI period).


## P010991 — WF 034
- CDLI: https://cdli.earth/artifacts/10991 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/10991)
- One-line description: ED IIIa Šuruppak (Fara) field-purchase document: 12 minas of copper as the price of a field of 3 iku, plus 10 minas of copper as 'extra' and 8 minas as 'gift'; then wool, garments, bread, cakes, soup, fish soup and oil given to named persons (including the 'price-eaters'), with witnesses, the field scribe, the buyer Lugal-inimzida, and a closing 'bala' line.
- Period: ED IIIa (ca. 2600-2500 BC)
- Provenience: Shuruppak (mod. Fara)
- Genre: Administrative (field purchase.)
- Museum no.: VAT 12437 (Vorderasiatisches Museum, Berlin, Germany)
- Dimensions: not listed
- Date (CDLI): not listed
- Publications: WF 034 (primary); SRU 3 (history); OIP 104 116 (history)
- Images: /workspace/sumerian-tablets/batch13/P010991/P010991.jpg, /workspace/sumerian-tablets/batch13/P010991/P010991_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Legal Texts; Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Twelve minas of copper were the price of a field of 3 iku, with 10 minas extra and 8 minas as a gift. Wool, a garment, bread, cakes, soup, fish soup, and oil went to Lugal-heĝal, and a me-gal garment is listed. Bread, cakes, and soups went to Ama-barage, a price-eater, and to Ama-mah, Ur-Šubur, Ur-kinnir, and Eš-ta-mud, in smaller amounts for the last. Witnesses are named, and one phrase beside a name is unclear. Inim-Sudazi received half a shekel of silver, bread, cakes, soups, and oil. The back names the scribe of the field, Lugal-inimzida who bought the field, a word bala whose meaning is uncertain, Inim-Sudazi, and the temple of Dumuzi.
```

### Transliteration (CDLI ATF)
```
&P010991 = WF 034
#version: 0.1
#atf: lang sux
@tablet
@obverse
@column 1
1. 1(u@c) 2(asz@c) ma-na uruda
2. sa10 GAN2
3. 3(iku@c) GAN2-bi
4. 1(u@c) ma-na uruda
5. nig2-diri
6. 8(asz@c) ma-na uruda
7. nig2-ba
@column 2
1. 2(asz@c) siki ma-na
2. tug2
3. 2(u@c) ninda
4. 2(u@c) gug2
5. 4(asz@c) kur2 tu7(|HIxASZ@c|)
6. 4(asz@c) kur2 edakuax(|LAGABxHA.A|)
7. 1(asz@c) i3 sila3
8. lugal-he2-gal2
9. 1(asz@c) tug2-me-gal2
@column 3
1. 1(u@c) ninda
2. 1(u@c) gug2
3. 2(asz@c) kur2 tu7(|HIxASZ@c|)
4. 2(asz@c) kur2 edakuax(|LAGABxHA.A|)
5. ama-bara2-ge
6. lu2-sa10-gu7
7. 1(u@c) ninda
8. 1(u@c) gug2
9. 2(asz@c) kur2 tu7(|HIxASZ@c|)
10. 2(asz@c) kur2 edakuax(|LAGABxHA.A|) 
11. ama-mah
@column 4
1. 1(u@c) ninda
2. 1(u@c) gug2
3. 2(asz@c) kur2 tu7(|HIxASZ@c|)
4. 2(asz@c) kur2 edakuax(|LAGABxHA.A|)
5. ur-szubur
6. 1(u@c) ninda
7. 1(u@c) gug2
8. 2(asz@c) kur2 tu7(|HIxASZ@c|)
9. 2(asz@c) kur2 edakuax(|LAGABxHA.A|)
10. ur-kin-nir
@column 5
1. 5(asz@c) ninda
2. 5(asz@c) gug2
3. 1(asz@c) kur2 tu7(|HIxASZ@c|)
4. 1(asz@c) kur2 edakuax(|LAGABxHA.A|)
5. esz3-ta-mud
6. 1(asz@c) ur-{d}gu2
7. e2 DU DU
8. lu2-ki-inim
@reverse
@column 1
1. 1/2(asz@c) ku3 gin2
2. 1(u@c) ninda
3. 1(u@c) gug2
4. 2(asz@c) kur2 tu7(|HIxASZ@c|)
5. 2(asz@c) kur2 edakuax(|LAGABxHA.A|)
6. 1(asz@c) i3 sila3
7. inim-{d}sud3-da-zi
@column 2
1. dub-sar GAN2
@column 3
1. lugal-inim-zi-da
2. lu2 GAN2 sa10
3. bala
4. inim-{d}sud3-da-zi
5. e2-{d}dumu-zi
```

### Tentative translation
```
Obv. col. i
1. 12 minas of copper (uruda),
2. price (sa10) of the field (GAN2);
3. its field: 3 iku (3(iku@c) GAN2-bi);
4. 10 minas of copper,
5. extra (payment) (nig2-diri);
6. 8 minas of copper,
7. gift (nig2-ba).
Obv. col. ii
1. 2 minas of wool (siki),
2. a garment (tug2);
3. 20 breads,
4. 20 cakes (gug2),
5. 4 kur of soup (tu7),
6. 4 kur of fish soup (edakua),
7. 1 sila of oil (i3):
8. Lugal-heĝal;
9. 1 me-gal garment (tug2-me-gal2).
Obv. col. iii
1. 10 breads,
2. 10 cakes,
3. 2 kur of soup,
4. 2 kur of fish soup:
5. Ama-barage,
6. price-eater (lu2-sa10-gu7);
7. 10 breads,
8. 10 cakes,
9. 2 kur of soup,
10. 2 kur of fish soup:
11. Ama-mah.
Obv. col. iv
1. 10 breads,
2. 10 cakes,
3. 2 kur of soup,
4. 2 kur of fish soup:
5. Ur-Šubur;
6. 10 breads,
7. 10 cakes,
8. 2 kur of soup,
9. 2 kur of fish soup:
10. Ur-kinnir.
Obv. col. v
1. 5 breads,
2. 5 cakes,
3. 1 kur of soup,
4. 1 kur of fish soup:
5. Eš-ta-mud;
6. 1 Ur-Gu (ur-{d}gu2),
7. e2 DU DU (e2-du-du; meaning uncertain),
8. witness(es) (lu2-ki-inim).
Rev. col. i
1. 1/2 shekel of silver (ku3),
2. 10 breads,
3. 10 cakes,
4. 2 kur of soup,
5. 2 kur of fish soup,
6. 1 sila of oil:
7. Inim-Sudazi (inim-{d}sud3-da-zi).
Rev. col. ii
1. scribe of the field (dub-sar GAN2).
Rev. col. iii
1. Lugal-inimzida,
2. the one who bought the field (lu2 GAN2 sa10),
3. bala (meaning uncertain),
4. Inim-Sudazi,
5. temple of Dumuzi (e2-{d}dumu-zi).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 ED IIIa lemmatization (oracc.museum.upenn.edu/epsd2/admin/ed3a/P010991/html, fetched 2026-12-21, curl -k; refs/oracc_ed3a_P010991.html). CDLI lists the tablet as edited/cited in WF 034, SRU 3 and OIP 104, 116; none of these editions was consulted. BDTNS not consulted.

Numerals: the '@c' flag marks the curved ED numerals. 1(u@c) = 10, 1(aš@c) = 1, 1(iku@c) = 1 iku. So obv. i 1 '1(u@c) 2(aš@c)' = 12 minas; i 4 = 10 minas; i 6 = 8 minas; ii 3-4 '2(u@c)' = 20; v 1-2 '5(aš@c)' = 5. Rev. i 1 '1/2(aš@c) ku3 gin2' = ½ shekel of silver.

Glosses follow ORACC: mana 'mina'; urud 'copper'; obv. i 2 sa10: ORACC lemmatizes sam 'purchase price', while ePSD2 also has sa [PAY FOR] 'to pay for, buy; to be paid for, sell'; ašag 'field' (GAN2); niŋdirig 'extra, additional things' (ePSD2, 242 attestations); niŋba 'gift; allotment' (ePSD2, 530 attestations); siki 'wool'; tug 'textile, garment'; ninda 'bread'; gug 'cake'; kur (kur2) 'a unit of capacity' (ePSD2 kur [UNIT], written kur2 or gur2, 1,012 attestations); tu 'soup, broth'; edakua 'fish bone; fish soup'; i 'oil'; sila 'sila' (capacity); meŋal 'a textile' (ePSD2, 24 attestations, ED IIIa and Old Akkadian; written tug2 me-ŋal2); lukiʾinimak 'witness' (ePSD2, written lu2-ki-inim-ma or lu2-ki-inim); dubsar 'scribe'; e 'temple' (for e2 in e2-{d}dumu-zi).

Structure of ED IIIa sales: the copper price is followed by additional payments called nig2-diri ('extra') and nig2-ba ('gift'), and then by food and goods given to the seller's side, some of whom are labelled lu2-sa10-gu7, literally 'person who eats the price'. ORACC searches of the ED IIIa corpus show the same pattern in WF 033, WF 036, RTC 014 and others (refs/ed3a_search_nig2-diri.html, refs/ed3a_search_lu2_sa10_gu7.html, 'lu₂ sam₂ gu₇'). The usual interpretation is that these are supplementary payments to the seller and the seller's relatives or associates [general interpretation, not verified this session].

Arithmetic: there is no total on the tablet. The copper items add up to 12 + 10 + 8 = 30 minas if they were all paid, but the tablet does not say so (arithmetic of the sum: High; that it was a single payment: not stated). Food items: the main recipient Lugal-heĝal gets 20 breads, 20 cakes and 4 kur each of soup and fish soup; five persons (Ama-barage, Ama-mah, Ur-Šubur, Ur-kinnir, Inim-Sudazi) get 10, 10, 2 and 2 each; Eš-ta-mud gets 5, 5, 1 and 1. The shares are in the ratio 4 : 2 : 1, which fits a graded distribution, but no total is given. The size of the kur unit at Fara is not given in metrology.md [not verified].

Obv. ii 1-2 '2 minas wool, garment' stand before the food of Lugal-heĝal, and ii 9 '1 me-gal garment' follows his name. Who received the wool and the garments is not explicit (Medium-low).

Obv. v 6-8: '1(aš@c) ur-{d}gu2 / e2 DU DU / lu2-ki-inim'. ORACC lemmatizes 'DU DU' as the personal name Dudu. The ED IIIa corpus writes 'e₂-du-du' with a numeral before it in several tablets (e.g. '1 e₂-du-du', '2 e₂-du-du'; refs/ed3a_search_e2_du-du.html), so e2-du-du may be a title or function rather than a name. The '1' before Ur-Gu counts a person. I read '1 Ur-Gu, e2-du-du(?), witness(es)', leaving e2-du-du untranslated (Low).

Rev. iii: 'lugal-inim-zi-da / lu2 GAN2 sa10' = 'Lugal-inimzida, the one who bought the field' (ORACC search 'lu₂ aša₅ sa₁₀', 30 hits, the regular closing label of Fara field sales; refs/ed3a_search_lu2_GAN2_sa10.html). 'bala' follows, then 'inim-{d}sud3-da-zi' and 'e2-{d}dumu-zi'. 'bala' occurs in the same closing position in other Fara sale documents (refs/ed3a_search_bala.html, e.g. WF 033 r iv 4), often before a name. It may mean 'term of office' or name an official, but its sense here is uncertain (Low). Inim-Sudazi appears earlier as a recipient (rev. i 7). 'e2-{d}dumu-zi' = 'temple of Dumuzi' occurs only here and in WF 075 in the ED IIIa corpus (refs/ed3a_search_e2_dumu-zid.html); its role in the closing (a place, an institution, or a date by an official's term) is unclear (Low).

ED texts often leave person and tense unwritten (grammar.md); the document is a list, so no verbs need tense.

No date formula. ED IIIa ≈ 2600-2500 BC (CDLI period). No ETCSL parallel (administrative/legal document).


## P131787 — Tavolette 002
- CDLI: https://cdli.earth/artifacts/131787 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/131787)
- One-line description: Ur III Umma sealed delivery of reeds to the storehouse of E-tena: 4,120 reed bundles packed 19 to a bale, 3,600 reed bundles packed 18 to a bale, 20 reed ropes and 8 'nigin2 us2'; conveyed by Arad, son of Duga, under the sealed document of Biduga; month Pa'u'e (Umma month 11), year Ḫarši was destroyed (Šulgi 48 per CDLI).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: MAT 619 (Museo di Antichità di Torino, Turin, Italy)
- Dimensions: not listed
- Date (CDLI): Šulgi.48.11.00
- Publications: TCNU 619 (history); Boson, TCS 2 (primary)
- Images: /workspace/sumerian-tablets/batch13/P131787/P131787.jpg, /workspace/sumerian-tablets/batch13/P131787/P131787_d.jpg, /workspace/sumerian-tablets/batch13/P131787/P131787_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Reeds were brought into the storehouse of E-tena: 4,120 bundles packed 19 to a bale, 3,600 bundles packed 18 to a bale, 20 reed ropes, and 8 nigin of second quality, that last item uncertain. They came via Arad, son of Duga, under the sealed document of Biduga. The month is Pa'u'e, the eleventh month at Umma. The year is the one in which Ḫarši was destroyed. The seal cannot be read.
```

### Transliteration (CDLI ATF)
```
&P131787 = Tavolette 002 
#atf: lang sux 
@tablet 
@obverse 
1. 1(szar2) 8(gesz2) 4(u) sa gi 
2. gu-nigin2-ba 2(u) la2 1(disz) sa-ta 
3. 1(szar2) sa gi gu-nigin2-ba 2(u) la2 2(disz)-ta 
4. 2(u) {gi}gil 
5. 8(disz) nigin2 us2 
@reverse 
1. ga2-nun e2-te-na{ki} ba-an-kux(KWU147) 
2. giri3 ARAD2 dumu du11-ga 
3. kiszib3 bi2-du11-ga 
4. iti pa5-u2-e 
# some text moved to next line 
5. mu ha-ar-szi{ki} [ba]-hul 
@seal 1
$illegible
```

### Tentative translation
```
Obv. 1. 4,120 bundles (sa) of reed (gi),
2. their bale (gu-nigin2-ba) (at) 19 (20 less 1) bundles each;
3. 3,600 bundles of reed, their bale (at) 18 (20 less 2) each;
4. 20 reed ropes ({gi}gil; ropes of twined reeds),
5. 8 nigin2 us2 (meaning uncertain; 'coils/bundles of second quality'?),
Rev. 1. were brought into the storehouse (ga2-nun) of E-tena (e2-te-na{ki}).
2. Via (giri3) Arad (ARAD2), son of Duga.
3. Sealed document (kiszib3) of Biduga (bi2-du11-ga).
4. Month: Pa'u'e (Umma month 11),
5. year: Ḫarši was destroyed (mu ha-ar-szi{ki} [ba]-hul).
Seal 1. (illegible)
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P131787/html, fetched 2026-12-21, curl -k; refs/oracc_P131787.html).

Glosses: sa 'bundle; reed-bundle'; guniŋin 'bale' (ePSD2, 1,357 attestations; batch 6 note on gu-nigin2); gu-nigin2-ba … -ta = 'its bale (being) of … each', i.e. the number of bundles tied into one bale (ORACC lemmatizes guniŋin-bi-ak; the parallels in the ORACC Ur III corpus search 'gu-nigin2-ba', 820 hits, mostly Umma, refs/oracc_search_gu-nigin2-ba.html, show the same pattern 'gu-nigin2-ba N (sa)-ta'); lal 'less (= minus sign)'; {gi}gil: ORACC lemmatizes gilim 'a rope of twined reeds; reed post' (ePSD2 gilim [ROPE], 160 attestations); ŋanun 'storehouse'; E-tena (Umma place name, 121 Umma hits in ORACC); kur9 (kux) 'to enter, to be brought in'; ŋiri3 'via, by means of, under the authority of' (lexicon.md); kišib 'sealed tablet'.

Numbers and place values: obv. 1 '1(szar2) 8(gesz2) 4(u)' = 3,600 + 8 × 60 + 40 = 3,600 + 480 + 40 = 4,120 bundles. Obv. 3 '1(szar2)' = 3,600 bundles. Packing rates: '2(u) la2 1(disz)' = 20 − 1 = 19; '2(u) la2 2(disz)' = 20 − 2 = 18. Divisibility: 4,120 ÷ 19 = 216 bales 16 bundles (remainder 16), and 3,600 ÷ 18 = 200 bales exactly. So the first entry does not make a whole number of bales; the rate may describe the standard packing rather than an exact conversion, or one of the numbers needs collation (Low; the line art P131787_l.jpg agrees with the ATF numbers as far as I can see).

'8(disz) nigin2 us2' (obv. 5): ORACC lemmatizes niŋin 'total, sum' + us 'side', which gives no sense after a numeral. nigin2 is also written for things wound round (niŋin 'to encircle'), so '8 coils/rolls(?)' is possible, and us2 often qualifies goods as 'next, second (quality)' (cf. 'us2' after textile and flour qualities in Ur III totals) [both guesses; not verified]. The line art shows the line clearly: 8, NIGIN2, US2. I leave it untranslated in sense. No parallel for the bare phrase 'nigin2 us2' was found in the ORACC Ur III corpus searches (refs/oracc_search_nigin2_us2.html, …_nigin2 gi us2.html).

'kiszib3 bi2-du11-ga' (rev. 3): ORACC lemmatizes bi2-du11-ga as the verb dug4 'to speak' with prefixes. 'kišib3 bi2-du11-ga' is a frequent Umma phrase (ORACC Ur III search, 114 hits, refs/oracc_search_kiszib3_bi2-du11-ga.html), and Girsu examples add 'dumu ku5-da', which shows that Biduga is a personal name. I translate 'sealed document of Biduga' (Medium-high). CDLI records the seal as 'seal ID uncertain' (S002054).

Month pa5-u2-e = Umma month 11 (year-names.md). CDLI's date field Šulgi.48.11 agrees.

Year: 'mu ha-ar-szi{ki} [ba]-hul' = 'Ḫarši was destroyed'. The verb is restored by CDLI. Šulgi 27b is 'mu ha-ar-ši{ki} ba-hul' ('Ḫarši was destroyed'); Šulgi 48b is 'mu ha-ar-ši{ki} ki-maš{ki} hu-ur5-ti{ki} u3 ma-da-bi u4 1-bi ba-hul' ('Ḫarši, Kimaš, Ḫurti and their territories were destroyed in a single day'), and 48d is 'mu 2-kam ha-ar-ši{ki} ba-hul' ('Ḫarši was destroyed for the second time') (CDLI wiki year_names_shulgi; refs/wiki_year_names_shulgi.txt; year-names.md notes that Ḫarši alone = Šulgi 27b). The wording alone therefore points to Šulgi 27, while CDLI's date field gives Šulgi.48. Šulgi 27 ≈ 2066 BC, Šulgi 48 ≈ 2045 BC (MC). The prosopography (Arad son of Duga, Biduga, E-tena) would decide; I have not checked it [not verified].

**Scholarly disagreement (short year form).** On the wording, 'mu ha-ar-szi{ki} ba-hul' matches Šulgi 27b. CDLI dates the tablet to Šulgi 48, presumably from context (Biduga and the E-tena storehouse). Our choice: undecided, with CDLI's Šulgi 48 reported and Šulgi 27 kept as the wording-based alternative (Low-medium).

No ETCSL parallel (administrative tablet).


## P291913 — BPOA 06, 1418
- CDLI: https://cdli.earth/artifacts/291913 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/291913)
- One-line description: Ur III Umma sealed receipt: 4 wide boat mats for a 6-gur boat and 5 šerrum-mats, their measure 2/3 sar 5 gin2, from Šeškalla, under the sealed document of Ur-gigir; year Anšan was destroyed (Šulgi 34). Sealed by Ur-gigir the scribe, son of Baran.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 01000 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 36.0 x 38.0 x 16.0 mm (H x W x T)
- Date (CDLI): Šulgi.34.00.00
- Publications: JCS 02 (pp. 165-202) 168 (citation); CBCY 3 p. 053, NBC 01000 (citation); BPOA 6 1418 (primary)
- Images: /workspace/sumerian-tablets/batch13/P291913/P291913.jpg, /workspace/sumerian-tablets/batch13/P291913/P291913_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Receipts & Transactions**
- **Confidence: Medium-high**

### Plain English
```
Four wide mats for a boat of 6 gur, and 5 šerrum mats, measuring 2/3 sar 5 gin, came from Šeškalla under the sealed document of Ur-gigir. The year is the one in which Anšan was destroyed, the 34th year of King Šulgi. The seal names Ur-gigir, scribe, son of Baran.
```

### Transliteration (CDLI ATF)
```
&P291913 = BPOA 6, 1418 
#atf: lang sux 
@tablet 
@obverse 
1. 4(disz) kid dagal ma2 6(disz) gur-ka 
2. 5(disz) kid szer7-ru-um 
3. ki-la2-bi 2/3(disz) sar 5(disz) gin2 
4. ki szesz-kal-la-ta 
@reverse 
1. kiszib3 ur-{gesz}gigir-ka 
2. mu an-sza-an{ki} ba-hul 
@seal 1 
1. ur-{gesz}gigir 
2. dub-sar 
3. dumu bar-ra-an
```

### Tentative translation
```
Obv. 1. 4 wide mats (kid dagal) for a boat of 6 gur,
2. 5 šerrum-mats (kid szer7-ru-um),
3. their measure/weight (ki-la2-bi): 2/3 sar 5 gin2,
4. from Šeškalla (ki szesz-kal-la-ta),
Rev. 1. sealed document of Ur-gigir (kiszib3 ur-{gesz}gigir-ka).
2. Year: Anšan was destroyed (mu an-sza-an{ki} ba-hul).
Seal 1. Ur-gigir,
2. scribe,
3. son of Baran (bar-ra-an).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P291913/html, fetched 2026-12-21, curl -k; refs/oracc_P291913.html).

Glosses: kid 'a reed mat or woven object' (ePSD2 kid [MAT], 814 attestations); daŋal '(to be) wide, broad'; ma2 'ship, boat'; gur 'gur' (capacity, here the boat's capacity rating); šerrum 'a reed mat' (ePSD2, 294 attestations, Ur III only); kila 'weight' (ki-la2-bi 'its weight'); gin2 'shekel'; kišib 'sealed tablet'. ORACC lemmatizes sar as sar 'garden', which is wrong here: sar is the area/volume unit (1 sar = 60 gin2; metrology.md).

'kid dagal ma2 6(disz) gur-ka' = 'wide mats for a boat of 6 gur'. The ORACC Ur III corpus search 'kid dagal ma2' (20 hits, refs/oracc_search_kid_dagal_ma2.html) shows the same phrase with boat ratings of 12 to 120 gur, e.g. 'gi kid dagal ma2 1(geš2) gur'. The -ka is the genitive -ak (grammar.md G4). 'kid szer7-ru-um' = šerrum-mat (211 hits, refs/oracc_search_kid_szer7-ru-um.html), a type of reed mat; the exact difference from kid dagal is not known to me [not verified].

Measure: 'ki-la2-bi 2/3(disz) sar 5(disz) gin2'. ki-la2 means 'weight', but mats at Umma are measured in sar and gin2 (ORACC search 'kid ki-la2-bi', 30 hits, refs/oracc_search_kid_ki-la₂-bi.html, e.g. '2 kid šer₇-ru-um ki-la₂-bi 2/3 sar', 'gi kid ki-la₂-bi 10 gin₂'). 1 sar = 60 gin2, so 2/3 sar 5 gin2 = 40 + 5 = 45 gin2 = 3/4 sar. Whether this is a weight, an area of matting or a volume of reed is not settled by the tablet; I translate 'their measure/weight' (Medium). It covers both entries together, since it follows both (Medium). If it is an area, 3/4 sar ≈ 27 m² (reader's aid only).

Year: 'mu an-sza-an{ki} ba-hul' = 'Anšan was destroyed' = Šulgi 34 (wiki 34c 'mu an-ša-an{ki} ba-hul'; 35 is 'mu us2-sa an-ša-an{ki} ba-hul', which has us2-sa, absent here) (CDLI wiki year_names_shulgi). So the form is unambiguous (High). Šulgi 34 ≈ 2059 BC (MC). CDLI's date field Šulgi.34 agrees. No month is written.

Seal: the reverse is largely covered by seal impressions (P291913.jpg, P291913_d.jpg); the seal legend is taken from CDLI's ATF.

No ETCSL parallel (administrative tablet).


## P229025 — PBS 11/1, p.86 and pl. 37
- CDLI: https://cdli.earth/artifacts/229025 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/229025)
- One-line description: Old Babylonian Nippur school tablet: two lines of OB Nippur Ura 1, 'gesz bala' (spindle) and 'gesz e2-bala' (box for the spindle), composite lines 422-423. The other side, a list of personal names, is visible on the photo but not transliterated in the CDLI ATF.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Lexical (Obv: OB Hh1 (gi_: Hh 3-7); Rev: list of PN's (unidentified/general) Acc. to Chiera preserved part is obv. More probably it is reverse, with columns running from left to right. (True!) Obv. has traces of a pupil's copy of a gi# list. Two layers of clay on pupil's side, both inscribed!)
- Museum no.: CBS 06390 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Date (CDLI): not listed
- Publications: PBS 11/1 p.86 and pl. 37 (primary); OIP 11 p.15 (unpub. dup.) (citation); ZA 101 (pp. 246–73) 261 (citation); Veldhuis EEN p. 323 (history)
- Images: /workspace/sumerian-tablets/batch13/P229025/P229025.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Scholarly/Lexical Texts; School Work**
- **Confidence: Medium-high (ATF lines only; other side not transliterated)**

### Plain English
```
This school tablet has two lines of a word list: the spindle, and the box for the spindle. The other side shows a list of personal names that is not transliterated.
```

### Transliteration (CDLI ATF)
```
&P229025 = PBS 11/1, p. 86 and pl. 37
#atf: use lexical
#link: def A = Q000039 = OB Nippur Ur5-ra 01 (wood)
#link: def B = Q000078 = Ur5-ra 03 (wood)
#link: def C = Q000079 = Ur5-ra 04 (wood)
#link: def D = Q000080 = Ur5-ra 05 (wood)
#link: def E = Q000081 = Ur5-ra 06 (wood)
#link: def F = Q000082 = Ur5-ra 07a (wood)
#link: def G = Q000304 = Ur5-ra 07b (wood)
@obverse
@column 1
1. gesz bala
>>A 422
||E 19
2. gesz e2-bala
>>A 423
||E 30
```

### Tentative translation
```
Col. i (line numbers of DCCLT OB Nippur Ura 01 = Q000039)
1. (wood) spindle (gesz bala)                 (Ura 01 l. 422: ŋeš balak 'spindle')
2. (wood) box for the spindle (gesz e2-bala)   (l. 423: ŋeš e₂ balak 'box for the spindle')
```

### Notes / uncertain words
Parallel source: DCCLT tablet page (…/dcclt/P229025/html) and the composite OB Nippur Ura 01 (…/dcclt/Q000039/html), fetched 2026-12-21 with curl -k (refs/dcclt_P229025.html, refs/dcclt_Q000039.txt). The ATF links line 1 to Q000039 l. 422 and Q000081 l. 19, and line 2 to l. 423 and Q000081 l. 30 (E = 'Ur5-ra 06 (wood)'). No ETCSL parallel applies.

CDLI writes 'bala' and DCCLT writes 'bal' / 'balak' for the same word. DCCLT glosses l. 422 'spindle' and l. 423 'box for the spindle'. The reading balak follows DCCLT (Medium-high).

The CDLI ATF gives only these two lines, on the side labelled '@obverse'. CDLI's genre comment says the other side is a list of personal names and that the pupil's side has 'traces of a pupil's copy of a gi list' and 'two layers of clay … both inscribed'. The photo (P229025.jpg) shows one side with a few lines at the top and a worn surface, and the other side with several columns of a personal-name list. Neither the name list nor the traces are in the ATF, so they are not translated here [not collated]. The side labels obverse/reverse are discussed in CDLI's comment; I keep CDLI's label.

No date. Old Babylonian ≈ 1900-1600 BC (CDLI period).


## P107904 — CST (JRL) 389
- CDLI: https://cdli.earth/artifacts/107904 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/107904)
- One-line description: Ur III Puzriš-Dagan (Drehem) receipt for a dead lamb: 1 lamb that died on day 17, from En-dingirĝu, received by Šulgi-iriĝu; month Ezem-mekiĝal (Drehem month 11), year the en of Eridu was installed (Amar-Suen 8).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: JRL 0389 (John Rylands Library, University of Manchester, Manchester, UK)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.08.11.17
- Publications: CST (JRL) 389 (primary); MVN 12 p. 111 (collation)
- Images: /workspace/sumerian-tablets/batch13/P107904/P107904.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Šulgi-iriĝu received from En-dingirĝu 1 lamb that died on day 17. The month is Ezem-mekiĝal, the eleventh month at Drehem. The year is the one in which the en of Eridu was installed, the 8th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P107904 = CST 389 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) sila4 
2. ba-usz2 u4 1(u) 7(disz)-kam 
3. ki en-dingir-mu-ta 
4. {d}szul-gi-iri-mu 
@reverse 
1. szu ba-ti 
2. iti ezem-me-ki-gal2 
3. mu en eridu{ki} ba-hun
```

### Tentative translation
```
Obv. 1. 1 lamb (sila4),
2. (which) died (ba-usz2), day 17,
3. from En-dingirĝu (ki en-dingir-mu-ta),
4. Šulgi-iriĝu ({d}szul-gi-iri-mu)
Rev. 1. received (szu ba-ti).
2. Month: Ezem-mekiĝal (Drehem month 11).
3. Year: the en of Eridu was installed (mu en eridu{ki} ba-hun).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P107904/html, fetched 2026-12-21, curl -k; refs/oracc_P107904.html).

Glosses: sila4 = sila 'lamb' (ePSD2; not sila3, the capacity unit; sign-readings.md); usz2 = uš 'to die', ba-uš2 'it died' (formulae.md, P390102); u4 17-kam 'day 17'; ki … -ta 'from'; šu ba-ti = šu teŋ 'received' (formulae.md); en 'a priest, priestess'; Eridug 'Eridu'; huŋ 'to hire' (ba-hun 'was installed').

Names: ORACC normalizes en-dingir-mu as Endingirŋu and {d}szul-gi-iri-mu as Šulgiririŋu. The receiving official Šulgi-iriĝu is a known Drehem official who took in dead animals [not verified this session].

Day 17 on the reverse-dated month: the day is written on the obverse with the death, and the month follows on the reverse. The photo (P107904.jpg) shows four lines on the obverse and three on the reverse, matching the ATF.

Month ezem-me-ki-gal2 = Drehem month 11 before the Šu-Suen 3 calendar reform (year-names.md). CDLI's date field Amar-Suen.08.11.17 agrees.

Year: 'mu en eridu{ki} ba-hun' = 'the en of Eridu was installed', short form of Amar-Suen 8b 'mu en-nun-gal-an-na / en-nun-e-{d}amar-{d}suen ki-aĝ2 en eridu{ki} ba-hun' (CDLI wiki amar-suen_year-names; year-names.md). 9b 'mu us2-sa en eridu{ki} ba-hun-ga2' has us2-sa, which is absent here, so the short form is Amar-Suen 8 (High). Amar-Suen 8 ≈ 2037 BC (MC; Amar-Suen 2044-2036 MC). CDLI's date field agrees.

No ETCSL parallel (administrative tablet).


## P229026 — OIP 011, 196
- CDLI: https://cdli.earth/artifacts/229026 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/229026)
- One-line description: Old Babylonian Nippur school tablet, fragment of OB Nippur Ura 2, leather section: skins of the cat, wild cat, fox, kuda and chameleon (composite lines 359-363). CDLI notes a list of personal names on the reverse, not transliterated in the ATF.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Lexical (Obv: OB Hh2  (reed, vessels, clay, leather, metal: Hh 8-12); Rev: list of PN's ()
- Museum no.: CBS 06444 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Date (CDLI): not listed
- Publications: PBS 11/1 p.87 (unpubl. dupl) (history); OIP 11 196 (primary); MSL 7 209 V5) (history); ZA 101 (pp. 246–73) 261 (citation)
- Images: /workspace/sumerian-tablets/batch13/P229026/P229026.jpg, /workspace/sumerian-tablets/batch13/P229026/P229026_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: Scholarly/Lexical Texts; School Work**
- **Confidence: Medium-high**

### Plain English
```
This school tablet lists skins: cat skin, wild-cat skin, fox skin, kuda skin, and perhaps chameleon skin. The back has personal names that are not transliterated.
```

### Transliteration (CDLI ATF)
```
&P229026 = SLT 196
#atf: use lexical
#link: def A = Q000040 = OB Nippur ur5-ra 2
# CBS 06444 = SLT 196
@tablet
# reverse personal names' list
@obverse
1. {kusz}su-[a]
>>A 359
2. {kusz}su-a-[ri]
>>A 360
3. {kusz}ka5-[a]
>>A 361
4. {kusz}ku5-da
>>A 362
5. {kusz}ban2{muszen#}-[nu]
>>A 363
```

### Tentative translation
```
Obv. (line numbers of DCCLT OB Nippur Ura 02 = Q000040)
1. cat skin ({kusz}su-[a])                         (Ura 02 l. 359: kuš su-a 'cat skin')
2. wild-cat skin ({kusz}su-a-[ri])                 (l. 360: kuš su-a-ri 'wild-cat skin')
3. fox skin ({kusz}ka5-[a])                        (l. 361: kuš ka₅-a 'fox skin')
4. kuda skin ({kusz}ku5-da)                        (l. 362: kuš kud-da 'kuda skin')
5. chameleon(?) skin ({kusz}ban2{muszen#}-[nu])     (l. 363: kuš ban₂-ḪU-nu 'chameleon skin')
(Glosses in brackets are DCCLT's.)
```

### Notes / uncertain words
Parallel source: DCCLT tablet page (…/dcclt/P229026/html) and the composite OB Nippur Ura 02 (…/dcclt/Q000040/html), fetched 2026-12-21 with curl -k (refs/dcclt_P229026.html, refs/dcclt_Q000040.txt). No ETCSL parallel applies.

Every entry begins with the determinative kuš 'skin, leather'. The ends of lines 1-3 and 5 are restored by CDLI in brackets from the composite. DCCLT's tablet page reads the five lines as 'kuš su-[a] / kuš su-a-[ri] / kuš ka₅-[a] / kuš kud-da / kuš ban₂ ⸢mušen⸣-[nu]', matching CDLI.

Line 4: CDLI writes ku5-da, DCCLT kud-da; the same sign (TAR). DCCLT leaves 'kuda skin' unidentified.

Line 5: the bird sign is marked damaged (#). DCCLT glosses the composite entry 'chameleon skin'. That identification is DCCLT's and is kept with a question mark [not verified independently].

Reverse: CDLI's ATF has the note '# reverse personal names' list', and the genre comment says 'Rev: list of PN's'. The reverse is not transliterated, so it is not translated. The photo (P229026.jpg) shows five lines on one side and traces on the other.

No date. Old Babylonian ≈ 1900-1600 BC (CDLI period).


## P232761 — RIME 3/1.01.07.037, ex. 0010
- CDLI: https://cdli.earth/artifacts/232761 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/232761)
- One-line description: Lagash II stamped brick of Gudea, ruler of Lagaš, from Girsu (RIME 3/1.01.07.037, ex. 10): for Ningirsu, the mighty warrior of Enlil, Gudea made the fitting things manifest and built and restored his E-ninnu, the 'White Anzud' temple.
- Period: Lagash II (ca. 2200-2100 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Official or display (witness)
- Museum no.: BM 090792a (British Museum, London, UK)
- Dimensions: 229.0 x 191.0 mm (H x W)
- Date (CDLI): Gudea.00.00.00
- Publications: RIME 3/1 01.07.037, ex. 0010 (primary); CBI 006 (citation)
- Images: /workspace/sumerian-tablets/batch13/P232761/P232761.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122113)
- **Category: History & Royal Inscriptions**
- **Confidence: High**

### Plain English
```
For Ningirsu, the mighty warrior of Enlil, Gudea, ruler of Lagaš, made the fitting things manifest. He built Ningirsu’s E-ninnu, the White Anzud temple, and restored it for him.
```

### Transliteration (CDLI ATF)
```
&P232761 = RIME 3/1.01.07.037, ex. 0010 
#atf: lang sux 
@object brick 
@surface a 
@column 1 
1. {d}nin-gir2-su 
2. ur-sag kal-ga 
3. {d}en-lil2-la2-ra 
4. gu3-de2-a 
5. ensi2 
6. lagasz{ki}-ke4 
@column 2 
1. nig2-du7-e pa mu-na-e3 
2. e2-ninnu anzu2{muszen}-babbar2-ra-ni 
3. mu-na-du3 
4. ki-be2 mu-na-gi4
```

### Tentative translation
```
Col. i
1. For Ningirsu ({d}nin-gir2-su),
2. the mighty warrior (ur-sag kal-ga)
3. of Enlil ({d}en-lil2-la2-ra),
4. Gudea (gu3-de2-a),
5. ruler (ensi2)
6. of Lagaš (lagasz{ki}-ke4),
Col. ii
1. made the fitting things manifest (nig2-du7-e pa mu-na-e3);
2. his E-ninnu, the White Anzud (e2-ninnu anzu2{muszen}-babbar2-ra-ni),
3. he built for him (mu-na-du3),
4. (and) restored it for him (ki-be2 mu-na-gi4; lit. 'returned it to its place').
```

### Notes / uncertain words
Parallel source: ETCSRI composite Q000908, 'Gudea 037 (RIME 3/1.01.07.037 composite)' (oracc.museum.upenn.edu/etcsri/Q000908/html, fetched 2026-12-21, curl -k; refs/etcsri_Q000908.html and .txt). ETCSRI's English: 'For Ninĝirsu, the powerful warrior of Enlil, Gudea, ruler of Lagaš, brought about perfection: he built and restored his E-ninnu-anzud-babbar.' Another exemplar of the same inscription (P417436) was drafted in batches 5-6; this exemplar is different. RIME 3/1 was not consulted. The text is a royal inscription, not an ETCSL composition; ETCSRI is the parallel edition.

Line-by-line comparison with ETCSRI Q000908: the composite has 10 lines, this brick 6 + 4 = 10 lines, and the wording agrees except in line 7 (col. ii 1). ETCSRI lemmas: Ninŋirsuk; ursaŋ 'hero, warrior'; kalag 'strong'; Enlil-ak-ra (genitive + dative); Gudea; ensik 'ruler'; Lagaš-ak-e (genitive + ergative); niŋul 'an eternal, everlasting thing' + e; pa e 'to leave, go out' in pa e₃ 'to make appear'; Eninnu-anzubabbar-ani 'his E-ninnu-anzud-babbar'; du 'to build'; ki-bi-e 'to its place'; gi 'turn' in ki-be gi 'to restore'.

Col. i 1-3: '{d}nin-gir2-su ur-sag kal-ga {d}en-lil2-la2-ra' = 'for Ningirsu, the mighty warrior of Enlil'; the dative -ra is on Enlil's name but belongs to the whole phrase. Col. i 6 'lagasz{ki}-ke4' = Lagaš-ak-e, ergative, marking Gudea as the actor.

Col. ii 1 'nig2-du7-e pa mu-na-e3': mu-na- = ventive + dative 'for him' (Ningirsu). 'pa e3' = 'to make appear, make manifest'.

**Scholarly disagreement (line 7 reading).** CDLI's ATF of this brick reads 'nig2-du7-e', with DU7 'fitting, perfect'. ETCSRI's composite reads the same sign as niĝ2-ul-e, 'the everlasting things' (UL and DU7 are values of one sign). The batch 5-6 draft of P417436 records the same difference. Our choice: follow CDLI's ATF for this exemplar ('fitting things'), with ETCSRI's 'everlasting things' noted (Medium).

Col. ii 2: 'e2-ninnu anzu2{muszen}-babbar2-ra-ni' = 'his E-ninnu of the White Anzud', the name of Ningirsu's temple at Girsu. ETCSRI treats it as one temple name, Eninnu-anzubabbar. anzud = the lion-headed eagle.

Col. ii 4: 'ki-be2 mu-na-gi4', literally 'he returned it to its place for him', is the standard formula 'he restored it'.

The photo (P232761.jpg) shows a stamped brick with two columns of 6 and 4 lines, matching the ATF.

Date: Gudea of Lagaš, Lagash II, ca. 2200-2100 BC (CDLI period). Gudea's reign is not dated by year names (CDLI date field Gudea.00.00.00).

## P253959 — CUSAS 35, 416
- CDLI: https://cdli.earth/artifacts/253959 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/253959)
- One-line description: Fragmentary ED IIIa livestock account from the Umma region: 444 ewes and 48 (+?) ..., after a break at least 20 rams (col. i); 16 ewes and 4 two-year-old sheep (col. ii). No names, total or date preserved.
- Period: ED IIIa (ca. 2600-2500 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: MS 4929 (Schøyen Collection, Oslo, Norway)
- Dimensions: 67.0 x 45.0 x 23.0 mm (H x W x T)
- Date (CDLI): not listed
- Publications: CUSAS 35 416 (primary)
- Images: /workspace/sumerian-tablets/batch14/P253959/P253959.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Accounts & Inventories**
- **Confidence: Medium-low**

### Plain English
```
This livestock account is fragmentary. It lists 444 ewes and 48, the rest of that line broken, and after a break at least 20 rams. Another column has 16 ewes and 4 two-year-old sheep. No names, total, or date survive.
```

### Transliteration (CDLI ATF)
```
&P253959 = CUSAS 35, 416 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 7(gesz2@c) 2(u@c) 4(asz@c) u8 5(u@c)# la2 2(disz@t)# [x] 
$ (break of n lines filled with fake material) 
2'. [n] 2(u@c) udu#-nita 
@column 2 
1. 1(u@c) 6(asz@c) u8 
2. 4(asz@c@90) udu mu# 2(disz@t) 
$ blank space 
@reverse 
$ blank space
```

### Tentative translation
```
Obv. col. i
1. 444 ewes (u8), 48 minus? ... (5(u@c) la2 2(disz@t) [x])
   (break of n lines)
2'. [n+] 20 rams (udu-nita)
Obv. col. ii
1. 16 ewes (u8),
2. 4 sheep (udu), 2 years old (mu 2).
   (blank space)
Rev. (blank)
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 ED IIIa administrative lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ed3a/P253959/html, fetched 2026-12-21, curl -k; refs/oracc_ed3a_P253959.html). It is not in the Ur III corpus.

Glosses (ORACC): u 'sheep, ewe' (u8); udunita 'ram' (udu-nita); udu 'sheep'; mu 'year'; min 'two'. So col. ii 2 'udu mu 2' = 'sheep, 2 years (old)', the usual age notation for sheep [Medium-high].

Numbers: the ED IIIa numerals are written in the curved (@c) forms, which in ED texts are the forms used for discrete objects such as animals (sign-readings.md notes @c/@t; the use of curved forms for counted animals here is consistent with the animal vocabulary). Values: 7(geš2@c) = 420, 2(u@c) = 20, 4(aš@c) = 4, so 444 ewes. '5(u@c) la2 2(disz@t)' = 50 minus 2 = 48, with la2 'less' (ePSD2 lal 'less (= minus sign)'); what followed the 48 is lost ('[x]'). Col. i 2': '[n] 2(u@c) udu-nita' = at least 20 rams, the higher numeral lost. Col. ii: 1(u@c) 6(aš@c) = 16 ewes; 4(aš@c@90) = 4 (the @90 marks a rotated numeral form).

The tablet is a fragment: CDLI notes a break of an unknown number of lines in column i filled with modern fake material (visible on the photo P253959.jpg, where the middle of the obverse is restored), and the reverse is blank. No total, personal name or date survives, so the account cannot be tied to a transaction or checked arithmetically. It lists flocks by category (ewes, rams, two-year-old sheep), so it is an inventory/account.

Provenience: CDLI gives Umma, with the comment 'CUSAS 35: Umma region'. No date is given; the period is ED IIIa (ca. 2600-2500 BC).

No ETCSL parallel (administrative tablet).



## P118415 — MVN 15, 135
- CDLI: https://cdli.earth/artifacts/118415 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/118415)
- One-line description: Ur III Puzriš-Dagan (Drehem) barley account, broken: 1 gur 1 barig 5 sila under 14 sealed documents of Alulu and 4 barig 5 sila under 7 of Ur-Mami, subtotal 2 gur 1 ban2 from Arad; then 1 gur 3 barig 4 ban2 2 sila under 11 sealed documents of Agu-[...].
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: BkMus 74.71.20 (Berkshire Museum, Pittsfield, Massachusetts, USA)
- Dimensions: not listed
- Date (CDLI): --.--.--.--
- Publications: MVN 15 135 (primary)
- Images: /workspace/sumerian-tablets/batch14/P118415/P118415.jpg, /workspace/sumerian-tablets/batch14/P118415/P118415_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Accounts & Inventories**
- **Confidence: Medium**

### Plain English
```
This barley account is broken. One gur 1 barig 5 sila stood under 14 sealed documents of Alulu, and 4 barig 5 sila under 7 of Ur-Mami, a subtotal of 2 gur 1 ban from Arad. Then 1 gur 3 barig 4 ban 2 sila stood under 11 sealed documents of Agu, the rest of the name broken. The back is blank.
```

### Transliteration (CDLI ATF)
```
&P118415 = MVN 15, 135 
#atf: lang sux 
@tablet 
@obverse 
1. 1(asz) 1(barig) 5(disz) sila3 sze gur 
2. kiszib3 1(u) 4(disz) a-lu5-lu5 
3. 4(barig) 5(disz) sila3 kiszib3 7(disz) ur-{d}ma-mi 
4. 2(asz) 1(ban2) gur 
5. ki ARAD2-ta 
6. 1(asz) 3(barig) 4(ban2) 2(disz) sila3 gur 
7. kiszib3 1(u) 1(disz) a-gu#?-[(x)] 
$ rest broken 
@reverse 
$ blank space
```

### Tentative translation
```
Obv. 1. 1 gur 1 barig 5 sila of barley (sze gur),
2. sealed documents (kiszib3): 14, (of) Alulu (a-lu5-lu5);
3. 4 barig 5 sila, sealed documents: 7, (of) Ur-Mami (ur-{d}ma-mi);
4. 2 gur 1 ban2 (gur),
5. from Arad (ki ARAD2-ta);
6. 1 gur 3 barig 4 ban2 2 sila (gur),
7. sealed documents: 11, (of) Agu-[...] (a-gu#?-[(x)]).
   (rest broken)
Rev. (blank)
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P118415/html, fetched 2026-12-21, curl -k; refs/oracc_P118415.html). ORACC: sila 'a unit of capacity', še 'barley', gur 'unit of capacity', kišib 'cylinder seal; sealed tablet', ki 'place' + -ta 'from'; Alulu, Ur-mami and Arad as personal names.

**Arithmetic (subtotal).** Ur III capacity: 1 gur = 5 barig = 300 sila; 1 barig = 6 ban2 = 60 sila; 1 ban2 = 10 sila (metrology.md).
- Line 1: 1 gur 1 barig 5 sila = 300 + 60 + 5 = 365 sila.
- Line 3: 4 barig 5 sila = 240 + 5 = 245 sila.
- Sum: 365 + 245 = 610 sila = 2 gur 10 sila = 2 gur 1 ban2, exactly the amount in line 4.
So line 4 is the subtotal of lines 1 and 3, 'from Arad', i.e. the barley that came from Arad under the sealed documents of Alulu (14 documents) and Ur-Mami (7 documents) (High).

Lines 6-7 begin a further entry (1 gur 3 barig 4 ban2 2 sila = 522 sila) under 11 sealed documents of a person whose name is damaged ('a-gu#?-[(x)]'). The rest of the tablet is broken, so no grand total survives.

The numbers 14, 7 and 11 follow the word kiszib3 and precede the personal name. I read them as counts of sealed documents (receipts) held by each person, not as quantities of barley (Medium). An alternative, that they count something else, is not suggested by the layout [not verified against the edition MVN 15].

The photo (P118415.jpg) and line art (P118415_l.jpg) show seven ruled lines on the obverse, the last broken at the right edge, and a blank reverse, matching the ATF.

No date is preserved (CDLI date field '--.--.--.--'). No ETCSL parallel (administrative tablet).



## P113443 — MVN 02, 144
- CDLI: https://cdli.earth/artifacts/113443 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/113443)
- One-line description: Ur III Girsu sealed receipt: 32 gur 1 barig 1 ban2 6 sila of barley, sealed document of Ur-Ningešzida, from Ur-Lamma son of Lu-Urub, received by Ur-niĝ the scribe, son of Lugal-gaba; year the en of Inanna of Uruk was chosen by extispicy (Ibbi-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: MAH 16392 (Musée d'Art et d'Histoire, Geneva, Switzerland)
- Dimensions: not listed
- Date (CDLI): Ibbi-Suen.02.00.00
- Publications: MVN 2 144 (primary)
- Images: /workspace/sumerian-tablets/batch14/P113443/P113443.jpg, /workspace/sumerian-tablets/batch14/P113443/P113443_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Ur-niĝ the scribe received 32 gur 1 barig 1 ban 6 sila of barley, under the sealed document of Ur-Ningešzida, from Ur-Lamma son of Lu-Urub. The year is the one in which the priest of Inanna of Uruk was chosen by extispicy, the 2nd year of King Ibbi-Suen. The seal names Ur-niĝ, scribe, son of Lugal-gaba.
```

### Transliteration (CDLI ATF)
```
&P113443 = MVN 02, 144 
#atf: lang sux 
@tablet 
@obverse 
1. 3(u) 2(asz) 1(barig) 1(ban2) 6(disz) sila3 sze gur 
2. kiszib3 ur-{d}nin-gesz-zi-da 
3. ki ur-{d}lamma dumu lu2-uru11{ki}-ta 
4. ur-nig2 
@reverse 
1. szu ba-ti 
$ 1 line blank 
2. mu en {d}inanna unu{ki}-ga masz2-e i3-pa3 
@seal 1 
1. ur-nig2 
2. dub-sar 
3. dumu lugal-gaba
```

### Tentative translation
```
Obv. 1. 32 gur 1 barig 1 ban2 6 sila of barley (3(u) 2(aš) 1(barig) 1(ban2) 6(diš) sila3 še gur),
2. sealed document (kiszib3) of Ur-Ningešzida (ur-{d}nin-gesz-zi-da),
3. from Ur-Lamma, son of Lu-Urub (ki ur-{d}lamma dumu lu2-uru11{ki}-ta),
4. Ur-niĝ (ur-nig2)
Rev. 1. received (šu ba-ti).
   (1 line blank)
2. Year: the en-priest(ess) of Inanna of Uruk was chosen by extispicy (mu en {d}inanna unu{ki}-ga masz2-e i3-pa3).
Seal 1. 1. Ur-niĝ,
2. scribe (dub-sar),
3. son of Lugal-gaba.
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P113443/html, fetched 2026-12-21, curl -k; refs/oracc_P113443.html). ORACC lemmas: sila, še, gur; ki; Urlammar; dumu 'child, son'; LuʾUrubak; Urniŋ; šu teŋ 'to receive' (ba-ti); mu; en 'a priest, priestess'; Inanak; Unug; maš-e pad 'to be chosen by extispicy' (ePSD2 maše pad, 26 attestations); dubsar 'scribe'. ORACC's automatic lemma for obv. 2 reads 'ezem' (festival) where the ATF has kiszib3; this is an automatic-lemma error and is ignored.

Quantity: 3(u) 2(aš) = 32 gur. 32 gur 1 barig 1 ban2 6 sila = 9,600 + 60 + 10 + 6 = 9,676 sila ≈ 9,676 l (modern value only as a reader's aid). No total to check.

Formula: 'ki PN-ta ... PN2 šu ba-ti' = 'from PN ... PN2 received' (formulae.md). 'kiszib3 PN' = sealed document of PN (Ur-Ningešzida), the official responsible for the sealed receipt, while the receiver Ur-niĝ rolled his own seal (name, 'scribe', 'son of Lugal-gaba'). The relation between Ur-Ningešzida and the receiver is not stated [not verified].

Year: the tablet writes 'mu en {d}inanna unu{ki}-ga masz2-e i3-pa3' = 'year: the en of Inanna of Uruk was chosen by means of the omens'. CDLI wiki year_names_ibbi-suen 2b: 'mu en-{d}inanna unu{ki} maš2-e i3-pa3' (refs/wiki_year_names_ibbi-suen.txt); 3a is the 'mu us2-sa' form of the same event. year-names.md lists this wording as Ibbi-Suen 2. CDLI's date field Ibbi-Suen.02 agrees (High). Ibbi-Suen 2 ≈ 2025 BC (MC; Ibbi-Suen 2026-2003 MC). No month is written.

No ETCSL parallel (administrative tablet).



## P290860 — BPOA 06, 1164
- CDLI: https://cdli.earth/artifacts/290860 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/290860)
- One-line description: Ur III Umma record: 2 barig of barley (of Ur-gigir, chosen by extispicy?), barley from the quay, a delivery, stored next to the palace of the chief administrator; via Lu-dingira son of A'anduru; month Dal; year 'Šaššurum was destroyed' (Šulgi 42 or Amar-Suen 6/7).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 00587 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 35.0 x 33.0 x 16.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.07.05.00
- Publications: CBCY 3 p. 033, NBC 00587 (citation); BPOA 6 1164 (primary)
- Images: /workspace/sumerian-tablets/batch14/P290860/P290860.jpg, /workspace/sumerian-tablets/batch14/P290860/P290860_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Receipts & Transactions; Accounts & Inventories**
- **Confidence: Medium**

### Plain English
```
Two barig of barley, of or for Ur-gigir, perhaps chosen by extispicy, were barley brought to the quay as a delivery and stored next to the palace of the chief administrator. They went via Lu-dingira, son of A'anduru. The month is Dal, the fifth month at Umma. The year is the one in which Šašrum was destroyed, the 42nd year of King Šulgi or the 6th or 7th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P290860 = BPOA 6, 1164 
#atf: lang sux 
@tablet 
@obverse 
1. 2(barig) sze ur-{gesz}gigir 
2. masz-e pa3-da 
3. sze kar-ra mu-kux(DU) 
4. e2-gal szabra-ke4 us2-sa-a si-ga 
@reverse 
1. giri3 lu2-dingir-ra 
2. dumu a2-<an>-du-ru 
3. iti dal 
# some text moved to next line 
4. mu sza-asz-szu2-ru-um{ki} ba-hul
```

### Tentative translation
```
Obv. 1. 2 barig of barley, (of/for?) Ur-gigir (ur-{gesz}gigir),
2. chosen by extispicy (masz-e pa3-da),
3. barley (brought to) the quay (sze kar-ra), delivery (mu-kux(DU)),
4. stored (si-ga) (in the building) adjoining (us2-sa-a) the palace of the chief administrator (e2-gal szabra-ke4).
Rev. 1. via (giri3) Lu-dingira (lu2-dingir-ra),
2. son of A'anduru (a2-<an>-du-ru),
3. month: Dal (Umma month 5),
4. year: Šaššurum (Šašrum) was destroyed (mu sza-asz-szu2-ru-um{ki} ba-hul).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P290860/html, fetched 2026-12-21, curl -k; refs/oracc_P290860.html). ORACC: še 'barley'; Urgigirak (PN); maš-e pad 'to choose' (pad3-da); kar 'harbor, quay' + genitive; mu.DU 'delivery'; egal 'palace'; šabra 'chief administrator of a temple or other household'; sig 'to impose' (sig9-ga); ŋiri 'via, by means of, under the authority of someone'; itud 'month'; Dal (MN); Šašrum; hulu 'bad' in ba-hul 'was destroyed'.

Obv. 2 'masz-e pa3-da' = 'chosen by extispicy' (ePSD2 maše pad). In Umma it often follows a personal name as a title or epithet (ORACC Ur III search 'masz-e pa3-da', 15 hits, e.g. 'lu2-{d}šara2 maš-e pa3-da', BPOA 6, 0088; refs/oracc_search_masz-e_pa3-da.html). Here it stands on its own line after Ur-gigir, so it most likely qualifies Ur-gigir ('Ur-gigir, chosen by extispicy'), but it could be a separate person (Medium). Its relation to the barley (owner, recipient) is not marked.

Obv. 3 'sze kar-ra mu-kux(DU)': še kar-ra is a common Umma term (ORACC search 'sze kar-ra', 920 hits, mostly Umma). The month name še-kar-ra-ĝal2-la, 'barley is at the quay' (Umma month 3, CDLI wiki ur_iii_calendars), shows the sense 'barley (delivered) at the quay' [Medium]. mu-kux(DU) = delivery (lemma mu.DU).

Obv. 4 'e2-gal szabra-ke4 us2-sa-a si-ga': ORACC lemmatizes 'us2-sa-a' as a personal name Us₂.sa.a. I reject that: the parallel 'mu-kuₓ(DU) e2-kikken us2-sa e2-šu-tum šabra-ke4 us2-sa si-ga' (MVN 21, 311 r 7; ORACC search 'szabra-ke4', refs/oracc_search_szabra-ke4.html) shows us2-sa 'adjoining, next to' (us 'to follow'), and si-ga 'filled, stored' (sig9 'to fill, load'). So: 'stored (in the store) adjoining the palace of the šabra'. This phrase occurs only on this tablet in the ORACC Ur III corpus (search 'us2-sa-a si-ga', 1 hit). si-ga as 'stored' Medium-high.

Rev. 2: CDLI restores a2-<an>-du-ru; the name is kept as written/restored.

Quantity: 2 barig = 120 sila ≈ 120 l. No arithmetic to check.

Month: dal = Umma month 5 (year-names.md). CDLI's date field Amar-Suen.07.05 agrees on the month.

**Year — ambiguity / CDLI date.** The tablet writes 'mu sza-asz-szu2-ru-um{ki} ba-hul' = 'year: Šaššurum was destroyed'. CDLI dates the tablet to Amar-Suen 7. The CDLI wiki lists:
- Šulgi 42b: 'mu lugal-e ša-aš-ru-um{ki} mu-hul', 'the king destroyed Šašrum'; year-names.md records the short form 'mu sza-asz-ru{ki} ba-hul' as Šulgi 42 (P121545).
- Šulgi 43a: 'mu us2-sa ša-aš-ru-um{ki} ba-hul'.
- Amar-Suen 6b: 'mu {d}amar-{d}suen lugal-e ša-aš-ru-um{ki} a-ra2 2(diš)-kam u3 šu-ru-ud-hu-um{ki} mu-hul', 'destroyed Šašrum for the second time and Šurudhum'.
- Amar-Suen 7a: 'mu us2-sa ša-aš-ru-um{ki} ba-hul', 'year after: Šašrum was destroyed'.
**Scholarly disagreement (dating):** the short form without us2-sa fits Šulgi 42 best on the wording (year-names.md), but a shortened Amar-Suen 6b (dropping 'for the second time') cannot be excluded, and CDLI's AS 7 would require a dropped us2-sa from 7a. The batch 12 draft of P292088 faced the same short form. I leave the year open between Šulgi 42 and Amar-Suen 6/7 (Medium-low) without prosopography. Šulgi 42 ≈ 2051 BC MC; Amar-Suen 6 ≈ 2039 BC MC; Amar-Suen 7 ≈ 2038 BC MC (Amar-Suen 2044-2036 MC).

The photos (P290860.jpg, P290860_d.jpg) show a small tablet with four lines on each face, matching the ATF.

No ETCSL parallel (administrative tablet).



## P109317 — FAOS 02, 053
- CDLI: https://cdli.earth/artifacts/109317 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/109317)
- One-line description: Ur III Kisurra sealed receipt: 1 gur of barley from Lu-Damu, received by Ur-Suen; month Kin-Inanna, year the en of Inanna of Uruk was chosen by extispicy (Ibbi-Suen 2); seal of Ur-Suen son of Bilga.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Kisurra (mod. Abu Hatab)
- Genre: Administrative
- Museum no.: VAT 12591 (Vorderasiatisches Museum, Berlin, Germany)
- Dimensions: not listed
- Date (CDLI): Ibbi-Suen.02.06.00
- Publications: FAOS 2 53 (primary)
- Images: /workspace/sumerian-tablets/batch14/P109317/P109317.jpg, /workspace/sumerian-tablets/batch14/P109317/P109317_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Ur-Suen received 1 gur of barley from Lu-Damu. The month is Kin-Inanna. The year is the one in which the priest of Inanna of Uruk was chosen by extispicy, the 2nd year of King Ibbi-Suen. The seal names Ur-Suen, son of Bilga, and the rest is broken.
```

### Transliteration (CDLI ATF)
```
&P109317 = FAOS 02, 053 
#atf: lang sux 
@tablet 
@obverse 
1. 1(asz) sze gur 
2. ki lu2-{d}da-mu-ta# 
3. ur-[{d}]suen# 
4. szu ba#-an#-[ti] 
@reverse 
$ blank space 
1. iti kin#-{d}inanna 
2. mu en {d}inanna unu{ki} masz2-e i3#-pa3# 
@seal 1 
1. ur-{d}suen 
2. dumu bil-ga 
3. [x] x [...]
```

### Tentative translation
```
Obv. 1. 1 gur of barley (1(aš) sze gur),
2. from Lu-Damu (ki lu2-{d}da-mu-ta#),
3. Ur-Suen (ur-[{d}]suen#)
4. received (szu ba#-an#-[ti]).
Rev. (blank space)
1. Month: Kin-Inanna (iti kin#-{d}inanna),
2. year: the en of Inanna of Uruk was chosen by extispicy (mu en {d}inanna unu{ki} masz2-e i3#-pa3#).
Seal 1. 1. Ur-Suen,
2. son of Bilga,
3. [x] x [...]
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P109317/html, fetched 2026-12-21, curl -k; refs/oracc_P109317.html). ORACC: še, gur; ki; LuDamuk; Ursuen; šu teŋ 'receive' (ba-n-ti); itud; Ezemkininanak (MN); en; Inanak; Unug; maš-e pad; dumu; Bilga.

Formula 'ki PN-ta PN2 šu ba-an-ti' = 'from PN, PN2 received' (formulae.md). The verb has the 3rd-person object marker -n- ('received it'). The seal names the receiver, Ur-Suen, son of Bilga; the third seal line is mostly lost.

Quantity: 1(aš) še gur = 1 gur = 300 sila ≈ 300 l. No arithmetic to check.

The photo (P109317.jpg) is worn and cracked; several signs are marked damaged (#) in the ATF, and I did not re-read them from the photo.

Month: kin-{d}inanna, 'work of Inanna', is month 6 of the Nippur calendar (CDLI wiki ur_iii_calendars; refs/wiki_ur_iii_calendars.txt). CDLI's date field Ibbi-Suen.02.06 agrees on month 6. Kisurra's own calendar is [not verified].

Year: 'mu en {d}inanna unu{ki} masz2-e i3-pa3' = Ibbi-Suen 2 (2b 'mu en-{d}inanna unu{ki} maš2-e i3-pa3'; CDLI wiki year_names_ibbi-suen; year-names.md). 3a is the year after this event. CDLI's date field Ibbi-Suen.02 agrees (High). Ibbi-Suen 2 ≈ 2025 BC (MC).

No ETCSL parallel (administrative tablet).



## P212060 — Hermitage 3, 252
- CDLI: https://cdli.earth/artifacts/212060 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/212060)
- One-line description: Ur III Puzriš-Dagan (Drehem) disbursement: 1 šu-gid2 gazelle and 4 dead gazelles for the kitchen, from the delivery of Šagana-kum, on day 21, from Abba-saga; month Ses-da-gu7, year En-unugal of Inanna was installed (Amar-Suen 5); left-edge total 5.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: Erm 14758 (State Hermitage Museum, St. Petersburg, Russian Federation)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.05.02.21
- Publications: Hermitage 3 252 (primary)
- Images: /workspace/sumerian-tablets/batch14/P212060/P212060.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Receipts & Transactions**
- **Confidence: Medium-high**

### Plain English
```
On day 21, 1 gazelle of the šu-gid kind and 4 dead gazelles for the kitchen, from the delivery of Šagana-kum, were disbursed from Abba-saga. The month is Ses-da-gu, the second month at Drehem. The year is the one in which En-unugal of Inanna of Uruk was installed, the 5th year of King Amar-Suen. The edge counts 5.
```

### Transliteration (CDLI ATF)
```
&P212060 = Hermitage 3, 252 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz)! masz-da3 szu-gid2 
2. 4(disz) masz-da3 ba-usz2 
3. e2-muhaldim-sze3 
4. sza3# mu-kux(DU) sza3-ga-na-kum 
5. u4 2(u) 1(disz)-kam 
6. ki ab-ba-sa6-ga-ta 
@reverse 
1. ba-zi 
$ blank space 
2. iti ses-da-gu7 
3. mu en-unu6-gal {d}inanna unu{ki} ba-hun 
@left 
1. 5(disz)
```

### Tentative translation
```
Obv. 1. 1 gazelle (masz-da3), šu-gid2 (1(disz)!),
2. 4 gazelles, dead (ba-usz2),
3. for the kitchen (e2-muhaldim-sze3),
4. from the delivery of Šagana-kum (sza3# mu-kux(DU) sza3-ga-na-kum),
5. day 21 (u4 2(u) 1(disz)-kam),
6. from Abba-saga (ki ab-ba-sa6-ga-ta)
Rev. 1. were disbursed (ba-zi).
   (blank space)
2. Month: Ses-da-gu7 (Drehem month 2),
3. year: En-unugal (En-unu6-gal) of Inanna of Uruk was installed (mu en-unu6-gal {d}inanna unu{ki} ba-hun).
Left edge 1. 5
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P212060/html, fetched 2026-12-21, curl -k; refs/oracc_P212060.html). ORACC: mašda 'gazelle'; šugid 'designation of animals, unfit for work?'; uš 'to die'; emuhaldim 'kitchen' + terminative; šag; mu.DU 'delivery'; Šaganakum (PN); Abbasaga; zig 'to rise' in ba-zi 'was withdrawn/disbursed' (formulae.md ba-zi 'disbursed'); Ses-da-gu7 (MN); EnunugalAnak; huŋ 'to hire' in ba-hun 'was installed'.

**Arithmetic.** Left edge '5(diš)': 1 + 4 = 5 gazelles (High).

šu-gid2: ePSD2 šugid '~animal', 'designation of animals, unfit for work?' (2,164 attestations; refs/epsd2_szu-gid2.html). In Drehem livestock texts šu-gid2 animals are commonly understood as animals withdrawn or delivered as a levy/tax, as opposed to the dead ones (ba-uš2) [general interpretation, not re-verified this session]. The CDLI '!' marks the numeral 1 as a scribal peculiarity or correction.

'sza3 mu-kux(DU) sza3-ga-na-kum' = 'from among the delivery of Šagana-kum'. Šagana-kum is a known Drehem official associated with deliveries (ORACC search 'sza3-ga-na-kum', 26 hits, 23 from Puzriš-Dagan, e.g. 'mu-kuₓ(DU) ša₃-ga-na-kum'; refs/oracc_search_sza3-ga-na-kum.html). e2-muhaldim-še3 = 'for the kitchen' (ePSD2 emuhaldim 'kitchen').

The gazelles were disbursed from Abba-saga, the well-known Drehem official in charge of livestock [identification by name only; not verified here].

Month: ses-da-gu7 = Drehem month 2 before Šu-Suen 3 (year-names.md); the wiki glosses it 'Piglet Feast'. Day 21. CDLI's date field Amar-Suen.05.02.21 agrees.

Year: 'mu en-unu6-gal {d}inanna unu{ki} ba-hun' = 'year: En-unugal (En-unu6-gal-(an-na)) was installed as en of Inanna of Uruk' = Amar-Suen 5 (5b 'mu en-unu6-gal-an-na / en-u3-nu-gal-an-na en-{d}inanna unu{ki}-ga ba-hun'; CDLI wiki amar-suen_year-names; year-names.md). 6a is the year after. CDLI's date field Amar-Suen.05 agrees (High). Amar-Suen 5 ≈ 2040 BC (MC).

The photo (P212060.jpg) shows the left edge with the numeral, matching the ATF.

No ETCSL parallel (administrative tablet).



## P415779 — RIME 4.04.01.03, ex. add382
- CDLI: https://cdli.earth/artifacts/415779 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/415779)
- One-line description: Clay cone of Sîn-kāšid of Uruk (RIME 4.04.01.03): Sîn-kāšid, mighty man, king of Uruk, king of Amnānum, provider of the E-ana, built his royal palace.
- Period: Early Old Babylonian (ca. 2000-1900 BC)
- Provenience: not listed
- Genre: Official or display
- Museum no.: ASM 12151 (Arizona State Museum, Tucson, Arizona, USA)
- Dimensions: not listed
- Date (CDLI): Sin-kashid.00.00.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch14/P415779/P415779.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: History & Royal Inscriptions**
- **Confidence: High**

### Plain English
```
Sîn-kāšid, the mighty man, king of Uruk, king of Amnānum, and provider of the E-ana, built the palace of his kingship.
```

### Transliteration (CDLI ATF)
```
&P415779 = RIME 4.04.01.03, ex. add382 
#atf: lang sux 
@object cone 
@surface a 
1. {d}suen-ga-szi#-id# 
2. nita kal#-ga# 
3. lugal unu#{ki#}-ga# 
4. lugal am-na#-nu#-um# 
5. u2-a# 
6. e2-an#-na# 
7. e2-gal# 
8. nam-lugal#-la#-ka#-[ni] 
9. mu-du3# 
$ blank space
```

### Tentative translation
```
1. Sîn-kāšid ({d}suen-ga-szi-id),
2. the mighty man (nita kal-ga),
3. king of Uruk (lugal unu{ki}-ga),
4. king of Amnānum (lugal am-na-nu-um),
5. provider (u2-a)
6. of the E-ana (e2-an-na),
7. the palace (e2-gal)
8. of his kingship (nam-lugal-la-ka-[ni])
9. built (mu-du3).
```

### Notes / uncertain words
**Parallel source: ETCSRI Q002240, 'Sin-kašid 03 (RIME 4.04.01.03 composite)'** (oracc.museum.upenn.edu/etcsri/Q002240/html, fetched 2026-12-21, curl -k; refs/etcsri_Q002240.html). ETCSRI's English: 'Sin-kašid, the powerful man, king of Unug, king of Amnanum, provider of the E-ana, built his royal palace.' CDLI lists this object as 'RIME 4.04.01.03, ex. add382', an exemplar of that inscription. RIME 4 was not consulted. This is a royal inscription, not an ETCSL composition; **no ETCSL parallel** applies.

Line-by-line comparison with ETCSRI Q002240: the composite has 8 lines, this cone 9, because the cone puts 'u2-a' and 'e2-an-na' on separate lines (composite line 5 'u₂-a e₂-an-na'). Wording otherwise agrees. The composite writes the name {d}suen-ka₃-ši-id; CDLI's ATF of this cone writes {d}suen-ga-szi-id, a spelling variant (GA for ka₃) without difference in meaning. The final '-ni' of line 8 is restored by CDLI.

Lines 1-6: the king's name and titles. nita kal-ga = 'mighty man/male'; ETCSRI 'powerful man'. lugal unu{ki}-ga = 'king of Uruk' (genitive -ak). lugal am-na-nu-um = 'king of Amnānum', an Amorite tribe (ePSD2 Amnanum GN, 16 attestations, OB). u2-a = 'provider, caretaker' (standard royal epithet; ETCSRI 'provider'); e2-an-na = the E-ana temple of Inanna at Uruk.

Lines 7-9: 'e2-gal nam-lugal-la-ka-ni mu-du3' = 'he built the palace of his kingship', i.e. his royal palace. nam-lugal-ak-ani = 'of his kingship'; mu-du3 = ventive + du3 'built' (grammar.md G2; the ventive is not translated).

The photo (P415779.jpg) shows a clay cone inscribed around its body; most signs are marked as damaged (#) in the ATF, consistent with the worn surface.

Date: Sîn-kāšid of Uruk, Early Old Babylonian (CDLI ca. 2000-1900 BC); CDLI date field Sin-kashid.00.00.00. No year name. Absolute dates for Sîn-kāšid are [not verified] here.



## P128987 — SACT 2, 030
- CDLI: https://cdli.earth/artifacts/128987 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/128987)
- One-line description: Ur III Umma labour inspection during the harvest: 101 workers for 1 day harvesting, 746½ bundling sheaves, 31 stationed at the gate-tower of Utu; foreman Tab-šala; via Lu-Namnunka and Ur-Gunu; sealed by Lu-Namnunka; confirmed by Adumu; year (the en of) Nanna of Karzida was installed (Amar-Suen 9).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: SMUI 1913.14.1291 (Spurlock Museum, University of Illinois, Urbana-Champaign, Illinois, USA)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.09.00.00
- Publications: SACT 2 30 (primary)
- Images: /workspace/sumerian-tablets/batch14/P128987/P128987.jpg, /workspace/sumerian-tablets/batch14/P128987/P128987_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Labor Records**
- **Confidence: Medium-high**

### Plain English
```
During the harvest an inspection counted 101 workers for 1 day harvesting barley, 746 and a half workers bundling sheaves, and 31 workers stationed at the gate-tower of Utu. The foreman was Tab-šala. It went via Lu-Namnunka and Ur-Gunu, under the sealed document of Lu-Namnunka. The year is the one in which the priest of Nanna of Karzida was installed, the 9th year of King Amar-Suen. Adumu confirmed it. The seal names Lu-Namanka, scribe, son of Lu-Šara, the land registrar.
```

### Transliteration (CDLI ATF)
```
&P128987 = SACT 2, 030 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 4(u) 1(disz) gurusz u4 1(disz)-sze3 sze gurx(|SZE.KIN|)-a 
2. 1(gesz'u) 2(gesz2) 2(u) 6(disz) 1/2(disz) gurusz zar3 tab-ba 
3. 3(u) 1(disz) gurusz dub-la2-{d}utu-ka gub-ba 
4. ugula tab-sza!-la 
5. gurum2 ak sza3 buru14 
@reverse 
1. giri3 lu2-{d}nam2-nun-ka 
2. u3 ur-{d}gu4-nu2 
3. kiszib3 lu2-{d}nam2-nun-ka 
$ blank space 
4. mu {d}nanna kar-zi-da ba-hun 
@left 
1. a-du-mu mu-gi-in 
@seal 1 
1. lu2-{d}nam2-an-ka 
2. dub-sar 
3. dumu lu2-{d}szara2 
4. sa12-du5-ka
```

### Tentative translation
```
Obv. 1. 101 workers (guruš) for 1 day, harvesting barley (sze gurx(|SZE.KIN|)-a),
2. 746½ workers, bundling sheaves (zar3 tab-ba),
3. 31 workers stationed (gub-ba) at the gate-tower of Utu (dub-la2-{d}utu-ka),
4. foreman (ugula): Tab-šala (tab-sza!-la),
5. inspection made (gurum2 ak), during the harvest (sza3 buru14).
Rev. 1. via (giri3) Lu-Namnunka (lu2-{d}nam2-nun-ka)
2. and (u3) Ur-Gunu (ur-{d}gu4-nu2),
3. sealed document (kiszib3) of Lu-Namnunka.
   (blank space)
4. Year: (the en of) Nanna of Karzida was installed (mu {d}nanna kar-zi-da ba-hun).
Left edge 1. Adumu (a-du-mu) confirmed it (mu-gi-in).
Seal 1. 1. Lu-Namanka (lu2-{d}nam2-an-ka),
2. scribe (dub-sar),
3. son of Lu-Šara (lu2-{d}szara2),
4. the land registrar (sa12-du5).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P128987/html, fetched 2026-12-21, curl -k; refs/oracc_P128987.html). ORACC: ŋuruš 'young adult male, able-bodied male worker'; ud 'day'; še 'barley'; gur 'to reap' (gurx(|ŠE.KIN|)-a); zar 'sheaf (of barley), stack of sheaves'; tab 'to double' (tab-ba); Dub.la₂.utu (SN) + locative; gub 'to stand' (gub-ba); ugula 'overseer, foreman'; gurumak 'inspection, check'; šag 'heart'; buru 'harvest'; ŋiri 'via'; kišib 'seal'; Nanna; Karzida; huŋ in ba-hun 'installed'; Araŋu (for a-du-mu); gin 'firm' (mu-gi-in); dubsar; saŋ.DUN₃ 'land recorder'.

Numbers: 1(geš2) 4(u) 1(diš) = 60 + 40 + 1 = 101 worker-days (for 1 day, u4 1-še3). 1(geš'u) 2(geš2) 2(u) 6(diš) 1/2 = 600 + 120 + 20 + 6½ = 746½ worker-days. 3(u) 1(diš) = 31. Sum: 101 + 746½ + 31 = 878½ worker-days; the tablet gives no total, so this is only a reader's sum.

Obv. 1 'sze gurx(|SZE.KIN|)-a' = 'harvesting barley' (gur 'to reap'). Obv. 2 'zar3 tab-ba': ePSD2 zar tab 'to pair sheaves' (638 attestations); in Umma harvest accounts guruš zar3 tab-ba are workers bundling/stacking sheaves (ORACC search 'zar3 tab-ba', 622 hits, 582 Umma; refs/oracc_search_zar3_tab-ba.html). 'Bundling sheaves' Medium-high.

Obv. 3 'dub-la2-{d}utu-ka gub-ba': ePSD2 dubla 'gate tower' (refs/epsd2_dub-la2.html); ORACC treats dub-la₂-{d}utu as a place name. 'Stationed at the gate-tower of Utu' (Medium). gub-ba = 'standing, stationed'.

Obv. 4: CDLI marks sza! as a scribal correction; the line art (P128987_l.jpg) notes 'Mistake of scribe'.

Obv. 5 'gurum2 ak sza3 buru14' = 'inspection made, during the harvest': a standard Umma harvest-inspection formula (ORACC search 'gurum2 ak sza3 buru14', 22 hits, all Umma; refs/oracc_search_gurum2_ak_sza3_buru14.html).

Left edge 'a-du-mu mu-gi-in' = 'Adumu confirmed/verified it' (gin 'to be firm; to confirm, verify', ePSD2; refs/epsd2_gi-in.html). The same note occurs on other Umma tablets (ORACC search 'mu-gi-in', 22 hits, e.g. BPOA 7, 1635; refs/oracc_search_mu-gi-in.html). ORACC normalizes a-du-mu as Araŋu; I keep Adumu as written (cf. batch 9 note on a-du-mu).

Seal vs text: the text and rev. 3 write lu2-{d}nam2-nun-ka, but the seal legend writes lu2-{d}nam2-an-ka. The two divine names differ (Namnun vs Naman); probably the same official with a variant writing, or a different person [not verified]. The seal calls him scribe, son of Lu-Šara the land registrar (sa12-du5; lexicon.md: sa12-du5 not found in ePSD2, gloss from ORACC 'land recorder').

No month is written.

Year: 'mu {d}nanna kar-zi-da ba-hun' = 'year: (the en of) Nanna of Karzida was installed'. year-names.md lists 'mu en kar-zi-da{ki} ba-<hun>' as Amar-Suen 9 (short form of 9c, en of Nanna of Karzida; same event as the Ga'eš form). Here the word en is omitted, but Nanna of Karzida identifies the event. 9c: 'mu en-{d}nanna-{d}amar-{d}suen-ki-ag2-ra en-{d}nanna ga-eš{ki} / kar-zi-da{ki}-ka a-ra2 3-kam ba-hun' (CDLI wiki amar-suen_year-names). CDLI's date field Amar-Suen.09 agrees (Medium-high). Amar-Suen 9 ≈ 2036 BC (MC).

No ETCSL parallel (administrative tablet).



## P292548 — BPOA 07, 1715
- CDLI: https://cdli.earth/artifacts/292548 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/292548)
- One-line description: Ur III Umma sealed receipt: 1 goat hide (from a dead goat), from Ur-Mami, received by Ayakala; sealed document of Nabasa the scribe, son of Ugudu; month Min-eš, year after Simurrum and Lullubum were destroyed for the ninth time (Šulgi 45).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 02681 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 38.0 x 40.0 x 14.0 mm (H x W x T)
- Date (CDLI): Šulgi.45.07.00 (us2 year)
- Publications: CBCY 3 p. 112, NBC 02681 (citation); BPOA 7 1715 (primary)
- Images: /workspace/sumerian-tablets/batch14/P292548/P292548.jpg, /workspace/sumerian-tablets/batch14/P292548/P292548_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Ayakala received 1 goat hide from a dead goat, from Ur-Mami, under the sealed document of Nabasa. The month is Min-eš, the seventh month at Umma. The year is the year after Simurrum and Lullubum were destroyed for the ninth time, the 45th year of King Šulgi. The seal names Nabasa, scribe, son of Ugudu.
```

### Transliteration (CDLI ATF)
```
&P292548 = BPOA 7, 1715 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) kusz masz2 [ba-usz2] 
2. ki ur-{d}ma-mi-ta 
3. a-kal-la szu ba-ti 
4. kiszib3 na-ba-sa2 
5. iti min-esz3 
@reverse 
1. mu us2-sa si-mu-ru-um lu-lu-bu a-ra2 1(u) la2 1(disz)-kam ba-hul 
@seal 1 
1. na-ba-sa2 
2. dub-sar 
3. dumu ugu2-du6
```

### Tentative translation
```
Obv. 1. 1 goat hide (kusz masz2), [dead (animal)] ([ba-usz2]),
2. from Ur-Mami (ki ur-{d}ma-mi-ta),
3. Ayakala (a-kal-la) received (szu ba-ti),
4. sealed document (kiszib3) of Nabasa (na-ba-sa2),
5. month: Min-eš (Umma month 7).
Rev. 1. Year after Simurrum and Lullubum were destroyed for the ninth time (mu us2-sa si-mu-ru-um lu-lu-bu a-ra2 1(u) la2 1(disz)-kam ba-hul).
Seal 1. 1. Nabasa,
2. scribe (dub-sar),
3. son of Ugudu (ugu2-du6).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P292548/html, fetched 2026-12-21, curl -k; refs/oracc_P292548.html). ORACC: kuš 'skin, hide'; maš 'goat' (maš2); uš 'to die'; Ur.ma.mi; Ayakala; šu teŋ; kišib; Nabasa; Mineš (MN); us 'follow' (us2-sa); Simurrum; lulum 'Lullubu'; ara 'times'; lal 'less'; hulu; dubsar; Ugu₂.du₆.

Obv. 1: 'kusz masz2' = hide of a goat. The verb '[ba-usz2]' ('died') is CDLI's restoration; ORACC includes it. 'kuš maš2 ba-uš2' is attested at Umma (ORACC search 'kusz masz2 ba-usz2', 3 hits, including this tablet; refs/oracc_search_kusz_masz2_ba-usz2.html), so the restoration is plausible (Medium-high). The hide of a dead goat was received by Ayakala from Ur-Mami.

'kiszib3 na-ba-sa2' = sealed document of Nabasa, whose seal (Nabasa, scribe, son of Ugudu) is on the reverse. The detail photo (P292548_d.jpg) shows seal impressions over the reverse.

Month: min-eš3 = Umma month 7 (year-names.md). CDLI's date field Šulgi.45.07 agrees.

Year: 'mu us2-sa si-mu-ru-um lu-lu-bu a-ra2 1(u) la2 1(disz)-kam ba-hul' = 'year after: Simurrum and Lullubum were destroyed for the ninth time' (10 minus 1 = 9). CDLI wiki year_names_shulgi: 44b 'mu si-mu-ru-um{ki} u3 lu-lu-bu-um{ki} a-ra2 1(u) la2 1-kam-aš ba-hul'; 45a 'mu us2-sa si-mu-ru-um{ki} u3 lu-lu-bu-um{ki} a-ra2 9-kam-aš ba-hul' (refs/wiki_year_names_shulgi.txt). year-names.md lists this form as Šulgi 45 (45a). The 'us2-sa' makes it unambiguous against 44. CDLI's date field 'Šulgi.45 (us2 year)' agrees (High). Šulgi 45 ≈ 2048 BC (MC; Šulgi 2092-2045 MC).

No ETCSL parallel (administrative tablet).



## P124172 — OIP 121, 442
- CDLI: https://cdli.earth/artifacts/124172 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/124172)
- One-line description: Ur III Puzriš-Dagan (Drehem) receipt of dead animals: 1 grain-fed sheep of good, next grade and 1 suckling female lamb, dead on day 5, from Nalu, received by Šulgi-irimu; month Akiti, year the throne of Enlil was made (Amar-Suen 3).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: OIM A05171 (Institute for the Study of Ancient Cultures West Asia & North Africa Museum, Chicago, Illinois, USA)
- Dimensions: 25.0 x 23.0 x 13.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.03.06.05
- Publications: OIP 121 442 (primary)
- Images: /workspace/sumerian-tablets/batch14/P124172/P124172.jpg  (_l = lineart, _d = detail photo)
- Selected by: plain random draw (seed 2026122114)
- **Category: Receipts & Transactions**
- **Confidence: High**

### Plain English
```
On day 5 Šulgi-irimu received from Nalu 1 grain-fed sheep of good quality, next grade, and 1 suckling female lamb, both dead. The month is Akiti. The year is the one in which the throne of Enlil was made, the 3rd year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P124172 = OIP 121, 442 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu niga saga us2 
2. 1(disz) kir11# ga 
3. ba-usz2 u4 5(disz@t)-kam 
4. ki na-lu5-ta 
@reverse 
1. {d}szul-gi-iri-mu 
2. szu ba-ti 
3. iti a2-ki-ti 
4. mu {d}gu-za {d}en-lil2-la2 ba-dim2
```

### Tentative translation
```
Obv. 1. 1 grain-fed sheep, good quality, next grade (udu niga saga us2),
2. 1 female lamb, suckling (kir11# ga),
3. dead (ba-usz2), day 5 (u4 5(disz@t)-kam),
4. from Nalu (ki na-lu5-ta).
Rev. 1. Šulgi-irimu ({d}szul-gi-iri-mu)
2. received (szu ba-ti).
3. Month: Akiti (iti a2-ki-ti),
4. year: the throne of Enlil was made (mu {d}gu-za {d}en-lil2-la2 ba-dim2).
```

### Notes / uncertain words
Parallel source: ORACC ePSD2 Ur III lemmatization (…/epsd2/admin/ur3/P124172/html, fetched 2026-12-21, curl -k; refs/oracc_P124172.html). ORACC: udu 'sheep'; niga 'fattened'; sag 'rare, precious' (sag10, 'good'); us '(to be) of lesser quality' (us2); kir 'female lamb'; ga 'milk'; uš 'die'; Nalu; Šulgiririŋu; šu teŋ; Akiti (MN); guza 'chair, stool'; Enlil; dim 'create, make'.

Obv. 1 'udu niga saga us2' = a fattened (grain-fed) sheep of good quality, of the next (lesser) grade: the standard Drehem grade 'niga saga us2' (ORACC search 'niga saga us2', 651 hits, mostly Puzriš-Dagan; refs/oracc_search_niga_saga_us2.html). lexicon.md records 'gu4-e us2-sa' as a lowest quality of grain-fed sheep; us2 here marks the grade below 'saga' [Medium-high].

Obv. 2 'kir11 ga' = suckling female lamb (ePSD2 kir 'female lamb'; kirga 'suckling lamb', written kir11-ga; refs/epsd2_kir11.html; cf. lexicon.md sila4 ga 'suckling lamb').

Obv. 3 'ba-usz2 u4 5-kam' = '(they) died, on the 5th day'. Both animals are dead animals received by Šulgi-irimu from Nalu, the Drehem official who handled dead animals [identification of Nalu by name; not verified here].

Count: 1 + 1 = 2 animals; no total written.

Month: a2-ki-ti = Drehem month 6 before Šu-Suen 3 (year-names.md; CDLI wiki ur_iii_calendars). CDLI's date field Amar-Suen.03.06.05 agrees on month 6 and day 5.

Year: 'mu {d}gu-za {d}en-lil2-la2 ba-dim2' = 'year: the throne of Enlil was made'. year-names.md lists 'mu {gesz}gu-za {d}en-lil2-la2 ba-dim2' as Amar-Suen 3 (short form of 3b 'mu {d}amar-{d}suen lugal-e {d}gu-za mah {d}en-lil2-la2 ša3 hul2-la in-dim2'). Alternatives: 4a is 'mu us2-sa {d}gu-za mah / ša3 hul2-la {d}en-lil2-la2 ba-dim2' (year after), so a dropped us2-sa would give Amar-Suen 4; here the tablet has no us2-sa. CDLI's date field Amar-Suen.03 agrees with AS 3 (Medium-high). Amar-Suen 3 ≈ 2042 BC (MC). The divine determinative before gu-za is a spelling variant.

The photo (P124172.jpg) is faint but shows a small tablet with four lines per face.

No ETCSL parallel (administrative tablet).

## P110158 — HLC 285 (pl. 050)
- CDLI: https://cdli.earth/artifacts/110158 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/110158)
- One-line description: Ur III Girsu dead-animal note: one sheep (and one lamb?) of the palace sheep-house that died, from Amar-šuba, via the courier Nur-Adad.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: OIM A31945 (Institute for the Study of Ancient Cultures West Asia & North Africa Museum, Chicago, Illinois, USA)
- Dimensions: 35.0 x 31.0 x 15.0 mm (h x w x th)
- Date (CDLI): Amar-Suen.08.02.12
- Publications: HLC HLC 285 (pl. 050) (primary); ASJ 2, p.197-224 p. 205 (collation)
- Images: /workspace/sumerian-tablets/batch3/P110158/P110158.jpg, /workspace/sumerian-tablets/batch3/P110158/P110158_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random Ur III administrative draw
- **Category: Accounts & Inventories**
- **Confidence: Medium-high**

### Plain English
```
One sheep, and perhaps one lamb, of the palace sheep house died. They came from Amar-šuba, via the courier Nur-Adad. Twelve days of the month Gu-rabi-mumu had passed, the second month at Girsu. The year is the one in which Ennungalanna, the priestess of Eridu, was installed, the 8th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P110158 = HLC 285 (pl. 050) 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu ba-usz2! 1(disz) sila3 
2. udu e2-udu e2-gal 
3. ki amar-szuba3 
4. giri3 nu-ur2-{d}iszkur ra2-gaba 
@reverse 
$ blank space 
1. iti gu4-ra2-bi2-mu2-mu2 u4 1(u) 2(disz) ba-zal 
2. mu en-nun-gal en eridu{ki} ba-hun
```

### Tentative translation
```
Obv. 1. 1 sheep, dead (ba-usz2!); 1 lamb(?) (CDLI: sila3),
2. sheep of the sheep-house (e2-udu) of the palace (e2-gal),
3. from (ki ... -ta, understood) Amar-šuba;
4. via (giri3) Nur-Adad, the courier (ra2-gaba).
Rev. 1. Month: Gu-rabi-mumu (Girsu month 2), 12 days having passed,
2. Year: Ennungal(anna), the en-priestess of Eridu, was installed (= Amar-Suen 8).
```

### Notes / uncertain words
Glosses: udu 'sheep', uš 'to die', e'uduk 'sheephouse', egal 'palace', ŋiri 'via, by means of, under the authority of someone' (ORACC lemmatization of this text, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P110158); ragaba 'rider, messenger' (ePSD2 o0036959). The exclamation mark on usz2! is CDLI's: the sign is irregular. **Uncertain:** CDLI's ATF reads '1(disz) sila3' and ORACC lemmatizes it automatically as the capacity unit sila 'litre', which makes no sense after a dead sheep. I take it as sila4 'lamb' (a probable misreading of a near-identical sign or a CDLI typo; low-medium, needs collation; the photo and line drawing are too small to decide). 'ki' in line 3 lacks the usual '-ta', which is common in short Girsu notes. Month: CDLI's date field gives month 2; the Girsu calendar is not yet filled in on the CDLI wiki calendar page (2026-12-03), so the month number rests on CDLI. Year: abbreviated form of Amar-Suen 8b 'Ennungalanna ... was installed as en-priestess of (Enki in) Eridu' (CDLI wiki, amar-suen_year-names). CDLI lists a collation in ASJ 2, p. 205, which I have not seen; it may settle the sila3/sila4 question.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Medium-high.


## P106691 — BIN 05, 257
- CDLI: https://cdli.earth/artifacts/106691 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/106691)
- One-line description: Ur III Umma field-work account: weeding, cutting thorn-bush and hoeing on two fields, converted into workdays at fixed rates, wage 6 sila per hired man; sealed by Uš-mu.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 03576 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not listed
- Date (CDLI): Amar-Suen.04.00.00
- Publications: BIN 5 257 (primary); CBCY 3 159, NBC 03576 (citation)
- Images: /workspace/sumerian-tablets/batch3/P106691/P106691.jpg, /workspace/sumerian-tablets/batch3/P106691/P106691_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random Ur III administrative draw
- **Category: Labor Records**
- **Confidence: Medium**

### Plain English
```
Weeds, thorn-bush, and hoeing were counted on two fields, Udul-saga and the field of the purification priests. The thorn-bush workdays are written as 8, which does not match the area, and may be meant as 480. A hired man was paid 6 sila. The foreman was Lugal-Ištaran, and Uš-mu sealed the tablet. The year is the one in which Enmahgalanna was installed as priestess of Nanna, the 4th year of King Amar-Suen. The seal names Uš-mu, son of Lugal-tida.
```

### Transliteration (CDLI ATF)
```
&P106691 = BIN 05, 257 
#atf: lang sux 
@tablet 
@obverse 
1. 3(gesz'u) sar {gesz}har-an bu3#-ra 2(u) sar-<ta> 
2. a2-bi u4 1(gesz2) 3(u)-kam 
3. 2(szar2) sar gesz {u2}kiszi17 ku5 1(u) 5(disz) sar-ta 
4. a2-bi u4 8(disz)-kam 
5. 1(szar2) la2 1(u) sar al 4(disz) sar-ta 
6. a2-bi u4 1(gesz'u) 7(gesz2) 3(u)-kam 
7. 3(gesz'u) sar al 5(disz) sar-ta a2-bi 
8. u4 6(gesz2)-kam 
@reverse 
1. a-sza3-ge kin ak-a 
2. a-sza3 u2-du-lu2-saga 
3. u3 a-sza3 iszib-e-ne 
4. a2 lu2 hun-ga2 6(disz) sila3 
5. ugula lugal-{d}isztaran [(x)] 
6. kiszib3 usz-a-mu# 
7. mu en-mah-gal-an-na {d}nanna ba-hun 
@seal 1 
1. usz-mu 
2. dumu lugal-ti#-[da]
```

### Tentative translation
```
Obv. 1. 1800 sar of har-an weeds pulled out, at 20 sar (per worker-day):
2. its labour: 90 workdays.
3. 7200 sar of thorn-bush (kiši17) cut, at 15 sar:
4. its labour: 8 → 480(?) workdays (CDLI: 8(disz)).
5. 3600 minus 10 (?) sar hoed (al), at 4 sar:
6. its labour: 1050 workdays.
7. 1800 sar hoed, at 5 sar: its labour
8. 360 workdays.
Rev. 1. Work done on the fields (a-sza3-ge kin ak-a):
2. the field 'Udul-saga'
3. and the field of the purification priests (iszib-e-ne).
4. Wage of a hired man: 6 sila (of barley, per day).
5. Foreman: Lugal-Ištaran.
6. Sealed document of Uš-mu.
7. Year: Enmahgalanna was installed as en-priestess of Nanna (= Amar-Suen 4).
Seal: Uš-mu, son of Lugal-tida.
```

### Notes / uncertain words
Formulary and rates: 'u2 har-an bu3-ra N sar-ta' is a standard Umma field-work entry (35 Ur III Umma hits in ORACC, e.g. BPOA 1 783 '2(geš'u) 5(geš2) sar u2 har-an bu3-ra 2(u) sar-ta'; search https://oracc.museum.upenn.edu/epsd2/admin/ur3?q=har-an%20bu3-ra). Here CDLI's ATF has {gesz}har-an where the parallels have {u2}har-an (only MVN 16 1013 also has geš); a possible GEŠ/U2 misreading (low-medium; collate). har-an is otherwise unglossed in ePSD2 for this sense (ePSD2 harran gives 'route' and 'a carpenter's tool', neither fitting), so I keep 'har-an weeds' as a description, not a gloss. kišig 'a thorny bush, acacia' (ePSD2, wr. u2 kiši17 etc.); a 'wage, wages', luhuŋa 'hireling', išib 'purification priest', kiŋ ak 'to do work' (ORACC lemmatization, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P106691); al 'hoe' (ORACC; used here as the activity 'hoeing'). **Arithmetic** (sar ÷ rate = workdays): 1800/20 = 90 ✓; 1800/5 = 360 ✓. 7200/15 = 480 = 8(gesz2), but CDLI writes 8(disz) (8): the sign shape of 8 and 8 × 60 is the same vertical wedge, so this is a place-value transcription slip (medium-high). Line 5: '1(szar2) la2 1(u)' = 3590 sar at 4 sar gives 897½, not the written 1050; 1050 × 4 = 4200 = 1(szar2) 1(gesz'u), so the area in line 5 is probably misread in the ATF or miswritten on the tablet (low-medium; I could not resolve it on the photo). Totals as transliterated are not given on the tablet. 6 sila per day is the usual hired-worker wage in Umma accounts (ORACC lem. luhuŋa; standard rate, not computed here). Year: Amar-Suen 4b 'Enmahgalanna, the en-priestess of Nanna, was installed' (CDLI wiki). Field name u2-du-lu2-saga is lemmatized by ORACC as a field name (FN); 'Udul-saga' is my normalization. The tablet says kiszib3 usz-a-mu while the seal reads usz-mu: the same man (my assumption, medium).

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Medium.


## P142365 — YOS 04, 301
- CDLI: https://cdli.earth/artifacts/142365 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/142365)
- One-line description: Ur III Drehem receipt: about 7,971 talents (≈240 tonnes) of fresh reed delivered month by month over eight months of Ibbi-Suen year 1 by the labour of the workers of Dumurula, from the grand vizier, received by Zugali.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: YBC 01387 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not listed
- Date (CDLI): Ibbi-Suen.01.05.00, Ibbi-Suen.01.06.00, Ibbi-Suen.01.07.00, Ibbi-Suen.01.08.00, Ibbi-Suen.01.09.00, Ibbi-Suen.01.10.00, Ibbi-Suen.01.11.00, Ibbi-Suen.01.12.00; accounting period Ibbi-Suen.01.05.00 to Ibbi-Suen.01.12.00
- Publications: Fs Reiner (pp. 37-56) 045 (citation); YOS 4 301 (primary)
- Images: /workspace/sumerian-tablets/batch3/P142365/P142365.jpg, /workspace/sumerian-tablets/batch3/P142365/P142365_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random Ur III administrative draw
- **Category: Receipts & Transactions; Accounts & Inventories**
- **Confidence: High**

### Plain English
```
Zugali received a delivery of fresh reed, the labour of the workers of Dumurula, from the grand vizier, via Lu-girizal. The monthly amounts run for eight months and total 7,971 and 1/3 talents. The year is the one in which Ibbi-Suen is king, his 1st year.
```

### Transliteration (CDLI ATF)
```
&P142365 = YOS 04, 301 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz'u) 7(gesz2) 3(u) 4(asz) 1/3(asz) gu2 gi-zi 
2. iti ki-siki-{d}nin-a-zu 
3. 2(gesz'u) 4(gesz2) 9(asz) gu2 
4. iti ezem-{d}nin-a-zu 
5. 2(gesz'u) 1(gesz2) 2(u) 5(asz) 1/3(asz) gu2 
6. iti a2-ki-ti 
7. 1(gesz'u) 1(u) 9(asz) 1/2(asz) gu2 
8. iti ezem-{d}szul-gi 
9. 1(gesz'u) 6(gesz2) 1(asz) 1/2(asz) gu2 
10. iti ezem-{d}szu-{d}suen 
11. 1(gesz'u) 5(gesz2) 2(u) 6(asz) 5/6(asz) gu2 
12. iti ezem-mah 
13. 1(gesz'u) 7(gesz2) 1(u) 5/6(asz) gu2 
@reverse 
1. iti ezem-an-na 
2. 1(gesz'u) 4(u) 4(asz) gu2 
3. iti ezem-{d}me-ki-gal2 
$ blank space 
4. szunigin 2(szar2) 1(gesz'u) 2(gesz2) 5(u) 1(asz) 1/3(asz)# gu2 gi-zi 
5. a2 erin2 du6-mu-ru-la{ki} 
6. ki sukkal-mah-ta 
7. mu-kux(DU) 
8. zu2-ga-li szu ba-ti 
9. giri3 lu2-giri17-zal 
10. mu {d}i-bi2-{d}suen lugal
```

### Tentative translation
```
Obv. 1. 1054⅓ talents of fresh reed (gi-zi): month Kisiki-Ninazu (5);
3. 1449 talents: month Ezem-Ninazu (6);
5. 1285⅓ talents: month Akiti (7);
7. 619½ talents: month Ezem-Šulgi (8);
9. 961½ talents: month Ezem-Šu-Suen (9);
11. 926⅚ talents: month Ezem-mah (10);
13. 1030⅚ talents: Rev. 1. month Ezem-Anna (11);
2. 644 talents: 3. month Ezem-Mekigal (12).
4. Total: 7971⅓ talents of fresh reed,
5. labour (a2) of the workers (erin2) of Dumurula,
6. from the grand vizier (sukkal-mah),
7. delivery (mu-kux(DU));
8. Zugali received it (szu ba-ti);
9. via (giri3) Lu-girizal.
10. Year: Ibbi-Suen (is) king (= Ibbi-Suen 1).
```

### Notes / uncertain words
Arithmetic checked: the eight monthly amounts add up exactly to 7971⅓ talents (2(szar2) 1(gesz'u) 2(gesz2) 5(u) 1(asz) 1/3 = 7200 + 600 + 120 + 51⅓). At ≈30 kg per talent (CDLI wiki ur_iii_metrological_systems) that is ≈239 tonnes. Glosses: gizi 'fresh reed' (ePSD2, 754 attestations), gun 'talent', sukkalmah 'an official' (ePSD2), mu.DU 'delivery', šu teŋ 'receive', ŋiri 'via' (ORACC lemmatization, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P142365). 'Grand vizier' is the conventional English for sukkal-mah; ePSD2 only says 'an official'. Months follow the Drehem calendar after Šu-Suen 3, when še-sag-ku5 became month 1 (CDLI wiki ur_iii_calendars), which gives Kisiki-Ninazu = 5 ... Ezem-Mekigal = 12, matching CDLI's date fields. Year: Ibbi-Suen 1b 'Ibbi-Suen is king' (CDLI wiki). du6-mu-ru-la{ki} (ORACC: settlement name 'Du6.mu.ru.la'; my normalization Dumurula, unverified pronunciation). Previously cited in Fs Reiner (pp. 37-56) no. 45, per CDLI; I have not seen that discussion.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: High.


## P121545 — NATN 848
- CDLI: https://cdli.earth/artifacts/121545 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/121545)
- One-line description: Ur III Nippur receipt (tablet and envelope): 3 royal gur of še-muš barley as seed and for fodder, received at Upi(?); year Šulgi 42.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Administrative (CDLI: Receipt of barley seed in ?; Drehem calendar; 5x6 lines; 3.9x3.6)
- Museum no.: UM 55-21-112 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Date (CDLI): Šulgi.42.09.00 (Reichskalender)
- Publications: NATN 848 (primary)
- Images: /workspace/sumerian-tablets/batch3/P121545/P121545.jpg, /workspace/sumerian-tablets/batch3/P121545/P121545_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: random Ur III administrative draw
- **Category: Receipts & Transactions**
- **Confidence: Medium**

### Plain English
```
Three royal gur of še-muš barley, as seed and for fodder, were received in a place that may be Upi. The rest of the acting line is broken. The month is Ezem-mah, the ninth month. The year is the one in which Šašrum was destroyed, the 42nd year of King Šulgi. The envelope repeats the receipt, with broken names, and the seal is broken.
```

### Transliteration (CDLI ATF)
```
&P121545 = NATN 848 
#atf: lang sux 
@tablet 
@obverse 
1. 3(asz) sze gur lugal sze musz 
2. sze-numun mur-gu4-sze3 
3. [...] ak [...] x-ki-ke4 
@reverse 
1. szu ba#-ti# 
2. sza3 u-pi5#?{ki#} 
3. giri3 {d}x-[x] 
$ 1 line blank 
4. iti ezem-mah 
5. mu sza-asz-ru{ki} ba-hul 
@envelope 
@obverse 
6. [3(asz) sze gur lugal sze musz] 
7. [sze-numun mur-gu4-sze3] 
8. 2(disz) [...] 
9. 1(disz) x [...] 
10. ki lu2-[...] 
$ blank space 
11. {d}szara2-i-[...] 
@reverse 
1. szu ba-an-ti 
2. x x x x 
$ rest broken 
@seal 1 
1. u3-gu2?-[x] 
2. x-x [x]
```

### Tentative translation
```
Tablet
Obv. 1. 3 gur (≈900 litres) of barley, royal measure, še-muš barley,
2. as seed barley (and) for fodder (mur-gu4-sze3),
3. [...] done(?) (ak) [...] x-ki-ke4.
Rev. 1. Received (szu ba-ti)
2. in Upi(?) (u-pi5?{ki}).
3. Via [divine name]-[...].
4. Month: Ezem-mah (Drehem month 9 before Šu-Suen 3).
5. Year: Šašrum was destroyed (= Šulgi 42).
Envelope
6-7. [3 gur of barley, royal measure, še-muš barley, as seed (and) for fodder] (restored by CDLI from the tablet),
8. 2 [...],
9. 1 x [...],
10. from Lu-[...];
11. Šara-i[...] (personal name);
Rev. 1. received it (szu ba-an-ti).
2. (illegible)
Seal: U-gu(?)-[x], ... (broken).
```

### Notes / uncertain words
Glosses: še 'barley', gur 'unit of capacity', šeŋuš 'a barley' (ePSD2 o0039101, wr. še-muš), šenumun 'seed barley', murgu 'fodder' (ePSD2, wr. mur-gu4; 407 attestations), šu teŋ 'receive' (ORACC lemmatization, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P121545). 1 gur ≈ 300 sila ≈ 300 l (CDLI wiki ur_iii_metrological_systems). **Uncertain:** whether line 2 means 'seed barley for fodder' or 'for seed and fodder' (no conjunction is written; I give the second as the likelier sense, low-medium). Line 3 is broken. 'u-pi5?{ki}' is queried by CDLI; reading it as Upi (Opis) is my guess (low). The envelope lists more than the tablet (lines 8-9) and names a different agent (Šara-i[...]), so the envelope is not a simple duplicate; its lines are too broken to reconstruct. CDLI's date is Šulgi 42 month 9 (Reichskalender): ezem-mah was month 9 before the Šu-Suen 3 reform (CDLI wiki ur_iii_calendars); the year 'mu sza-asz-ru{ki} ba-hul' is a short form of Šulgi 42b 'the king destroyed Šašrum' (CDLI wiki; 42b has mu-hul, and 43a adds 'mu us2-sa', which is absent here). CDLI genre note: 'Receipt of barley seed; Drehem calendar'.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Medium.


## P121569 — NATN 872
- CDLI: https://cdli.earth/artifacts/121569 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/121569)
- One-line description: Ur III Nippur loan: Daya receives 5 shekels of silver from Šulgi-ili as an interest-bearing loan at 1 shekel per 5 (20%), before three witnesses; Ibbi-Suen year 6.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Legal (CDLI: Receipt of silver loan with interest; 5x5 lines; 4.3x3.7)
- Museum no.: UM 55-21-133 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Date (CDLI): Ibbi-Suen.06.12.00
- Publications: NATN 872 (primary)
- Images: /workspace/sumerian-tablets/batch3/P121569/P121569.jpg, /workspace/sumerian-tablets/batch3/P121569/P121569_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre draw (Legal)
- **Category: Legal Texts; Receipts & Transactions**
- **Confidence: High**

### Plain English
```
Daya received 5 shekels of silver from Šulgi-ili as a loan. The interest is 1 shekel on each 5 shekels. The witnesses were perhaps Warad-ṭab, Ilum-dan, and Ur-Šumah. The month is Šesag-ku, the twelfth month at Nippur. The year is the one in which the great wall was built, the 6th year of King Ibbi-Suen. The seal names Daya, son of Kagu.
```

### Transliteration (CDLI ATF)
```
&P121569 = NATN 872 
#atf: lang sux 
@tablet 
@obverse 
1. 5(disz) gin2 ku3-babbar ur5-sze3 
2. masz2 5(disz) gin2 1(disz) gin2-ta 
3. ki {d}szul-gi-i3-li2-ta 
4. da-a-a 
5. szu ba-ti 
@reverse 
1. igi ARAD2-du10-sze3 
2. igi dingir-dan-sze3 
3. igi ur-{d}szu-mah-sze3 
$ blank space 
4. iti sze-sag11#-ku5 
5. mu bad3-gal ba-du3 
@seal 1 
1. da-a-a 
2. dumu ka5-a-mu
```

### Tentative translation
```
Obv. 1. 5 shekels of silver as an interest-bearing loan (ur5-sze3);
2. its interest (masz2): on 5 shekels, 1 shekel each (= 20%).
3. From Šulgi-ili
4. Daya
5. received it.
Rev. 1. Before Warad-ṭab(?) (ARAD2-du10);
2. before Ilum-dan (dingir-dan);
3. before Ur-Šumah.
4. Month: Šesag-ku (Nippur month 12).
5. Year: the great wall was built (= Ibbi-Suen 6).
Seal: Daya, son of Kagu (ka5-a-mu).
```

### Notes / uncertain words
Glosses: kugbabbar 'silver', ura 'interest-bearing loan' (wr. ur5-ra), maš 'interest (on a loan)', giŋ 'shekel', šu teŋ 'receive', igi 'before (witness)' (ORACC lemmatization, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P121569). 1 shekel ≈ 8.33 g (CDLI wiki ur_iii_metrological_systems), so the loan is ≈42 g of silver. The rate '1 shekel on 5 shekels' is written on the tablet (20%); the loan term is not stated. Witness names: ARAD2-du10 is usually normalized Warad-ṭab or Urdu-dug (not certain), dingir-dan = Ilum-dan (ORACC lemmatizes only the element 'Lammar' here, which looks like an automatic error), ur-{d}szu-mah = Ur-Šumah. ka5-a-mu: ORACC 'Kaŋu'; I keep the transliteration. Year: 'mu bad3-gal ba-du3' is the short form of Ibbi-Suen 6b 'built for Nippur and Ur their great walls' (CDLI wiki); IS 7 is 'mu us2-sa bad3 gal ...', so the form without us2-sa points to IS 6, as CDLI dates it (medium-high). Nippur month 12 = še-sag11-ku5 (CDLI wiki ur_iii_calendars). CDLI genre note: 'Receipt of silver loan with interest'.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: High.


## P142070 — YOS 04, 006
- CDLI: https://cdli.earth/artifacts/142070 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/142070)
- One-line description: Ur III Nippur sworn undertaking about a sold son: Šeškalla sold his son Lu-Iškur, and swears by the king that he will produce him for Ur-dukuga before the governor in month 3; three witnesses; Ibbi-Suen year 1.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Legal
- Museum no.: YBC 01107 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not listed
- Date (CDLI): Ibbi-Suen.01.12.00, Ibbi-Suen.02.03.00; accounting period Ibbi-Suen.01.12.00 to Ibbi-Suen.02.03.00
- Publications: YOS 4 6 (primary)
- Images: /workspace/sumerian-tablets/batch3/P142070/P142070.jpg, /workspace/sumerian-tablets/batch3/P142070/P142070_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre draw (Legal)
- **Category: Legal Texts**
- **Confidence: Low-medium**

### Plain English
```
Šeškalla sold his son Lu-Iškur, and swore by the king that in month Sig, the third month at Nippur, he would produce the son for Ur-dukuga before the governor. The witnesses were Ur-gu, Girini, and Ekibi. The month of the tablet is Šesag-ku, the twelfth month. The year is the one in which Ibbi-Suen is king, his 1st year. The seal cannot be read.
```

### Transliteration (CDLI ATF)
```
&P142070 = YOS 04, 006 
#atf: lang sux 
@tablet 
@obverse 
1. szesz-kal-la 
2. lu2-{d}iszkur 
3. dumu-ni ba-ra-sa10 
4. ur-du6-ku3-ra 
# some text moved to next line 
5. iti sig4 
6. igi ensi2-ka-sze3 
7. in-na-dab-be2-a 
@reverse 
1. mu lugal-bi in-pa3 
2. 1(disz) ur-gu 
3. 1(disz) giri3-ni 
4. 1(disz) e2-ki-bi 
$ blank space 
# seal impression 
5. lu2-inim-ma-bi-me 
6. iti sze-sag11-ku5 
# some text moved to next line 
7. mu {d}i-bi2-{d}suen lugal-am3 
@seal 1 
$ illegible
```

### Tentative translation
```
Obv. 1. Šeškalla —
2. Lu-Iškur,
3. his son, was sold (ba-ra-sa10) —
4. (that) for Ur-dukuga,
5. in month Sig4 (Nippur month 3),
6. before the governor (ensi2),
7. he will produce (lit. 'seize') him (in-na-dab5-be2-a),
Rev. 1. he swore by the name of the king.
2. 1 Ur-gu,
3. 1 Girini,
4. 1 Ekibi:
5. they are its witnesses.
6. Month: Šesag-ku (Nippur month 12).
7. Year: Ibbi-Suen is king (= Ibbi-Suen 1).
Seal: illegible.
```

### Notes / uncertain words
Glosses: sa 'to pay for, buy; to be paid for, sell' (ePSD2, wr. sa10), dab 'to seize' (ePSD2; ORACC lemmatizes this text's verb as dib 'to pass', which I think is wrong, low-medium), ensik 'governor', mu lugal pad 'to swear (by the king)', luʾinimak 'witness' (ePSD2 o0033263) (ORACC lemmatization, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P142070). **Interpretation is uncertain.** The syntax is elliptic. My reading: Šeškalla had sold his son Lu-Iškur (ba-ra- 'away'), and now swears to present the son (or the sale) for Ur-dukuga before the governor in month Sig4. The tablet is dated month 12 of IS 1; month 3 then lies in the next year, which matches CDLI's accounting period 'IS 1.12 to IS 2.03' (medium). Alternative readings: Ur-dukuga is the buyer who must bring Lu-Iškur before the governor; or this records a dispute in which the son was seized. Who swears is not stated; I take it to be Šeškalla. Nippur months: sig4-ga = 3, še-sag11-ku5 = 12 (CDLI wiki ur_iii_calendars). Year: Ibbi-Suen 1b 'Ibbi-Suen is king' (CDLI wiki; here with copula -am3). No photo-based check: the photo is good, but the reading turns on syntax, not signs.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Low-medium.


## P134762 — Trouvaille 89
- CDLI: https://cdli.earth/artifacts/134762 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/134762)
- One-line description: Ur III Drehem letter-order from the scribe Abba-kalla: tell Ude-nigsaga to give one lamb from the deliveries to Suhuš-kin, without refusal.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Letter
- Museum no.: MRAH O.0058 (Musées royaux d’Art et d’Histoire, Brussels, Belgium)
- Dimensions: 41.0 x 36.0 x 13.0 mm (h x w x th)
- Date (CDLI): 00.00.00.00
- Publications: Trouvaille 89 (primary); Limet, TSU 5 (history); TCS 1 320 (history); TCS 1 320 (citation); RIAA (1925) 058 (history)
- Images: /workspace/sumerian-tablets/batch3/P134762/P134762.jpg, /workspace/sumerian-tablets/batch3/P134762/P134762_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre draw (Letter)
- **Category: Letters**
- **Confidence: Medium-high**

### Plain English
```
The letter says: to Ude-nigsaga, say, give 1 lamb from the deliveries to Suhuš-kin, and do not refuse. The seal names Abba-kalla, scribe, son of Lu-Ningirsu.
```

### Transliteration (CDLI ATF)
```
&P134762 = Trouvaille 89 
#atf: lang sux 
@tablet 
@obverse 
1. u4-de3-nig2-saga 
2. u3-na-a-du11 
3. 1(disz) sila4 mu-kux(DU)-ta 
4. suhusz-ki-in 
5. he2-na-ab-szum2-mu 
@reverse 
1. na-mi-gur-re 
@seal 1 
1. ab-ba-kal-la 
2. dub-sar 
3. dumu lu2-{d}nin-gir2-su
```

### Tentative translation
```
Obv. 1. To Ude-nigsaga
2. say: (u3-na-a-du11)
3. "1 lamb from the deliveries (mu-kux(DU)-ta)
4. to Suhuš-kin
5. let him (= you) give;
Rev. 1. let him not refuse (na-mi-gur-re)."
Seal: Abba-kalla, scribe, son of Lu-Ningirsu.
```

### Notes / uncertain words
A standard Ur III letter-order (Sollberger, TCS 1, no. 320 lists it, per CDLI). Glosses: dug 'to speak, say', sila 'lamb', šum 'to give', gur 'to turn, return' (ORACC lemmatization, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P134762); dubsar 'scribe'. 'na-mi-gur-re' (prohibitive na- + gur) is the usual closing of such orders, 'he should not turn it back/refuse' (my rendering from the lemma, medium). **Correction to ORACC:** ORACC lemmatizes 'mu-kux(DU)' in line 3 as a personal name 'Mu.kuₓ'. In Drehem it is the delivery noun mu.DU 'delivery', as ORACC lemmatizes it elsewhere (e.g. P142365, P131649); '1 lamb from the deliveries' is the likelier sense (medium-high). Ude-nigsaga and Suhuš-kin are personal names (ORACC). The seal owner Abba-kalla, scribe, son of Lu-Ningirsu is very probably the well-known Drehem disbursing official of Šu-Suen's reign (my identification from the name and title; not checked against a prosopography, medium). No date.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Medium-high.


## P100405 — Aleppo 073
- CDLI: https://cdli.earth/artifacts/100405 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/100405)
- One-line description: Ur III Umma letter-order (no addressee): "20 bundles of reed — let him give (them)"; sealed by the scribe A-kalla, son of Ur-Nigar the šuš3-official.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Letter
- Museum no.: NMSA 4187 (National Museum of Syria, Aleppo, Syria)
- Dimensions: not listed
- Date (CDLI): 00.00.00.00
- Publications: Aleppo 073 (primary)
- Images: /workspace/sumerian-tablets/batch3/P100405/P100405.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre draw (Letter)
- **Category: Letters**
- **Confidence: Medium-high**

### Plain English
```
The letter says only: 20 bundles of reed, let him give them. The seal names A-kalla, scribe, son of Ur-Nigar, a šuš official.
```

### Transliteration (CDLI ATF)
```
&P100405 = Aleppo 073 
#atf: lang sux 
@tablet 
@obverse 
1. 2(u) sa gi 
2. he2-na-ab-szum2-mu 
@reverse 
@seal 1 
1. a-kal-la 
2. dub-sar 
3. dumu ur-nigar{gar} szusz3
```

### Tentative translation
```
Obv. 1. 20 bundles of reed (sa gi),
2. let him give (them)! (he2-na-ab-szum2-mu)
Rev. (no text)
Seal: A-kalla, scribe, son of Ur-Nigar, šuš3-official.
```

### Notes / uncertain words
Glosses: sa 'reed-bundle', gi 'reed', šum 'to give', dubsar 'scribe', kuš '(šuš3) a high official' (ORACC lemmatization, https://oracc.museum.upenn.edu/epsd2/admin/ur3/P100405). The tablet has only the order and the seal: no addressee formula (u3-na-a-du11) and no date. Such short sealed orders function as payment chits (genre per CDLI: Letter). The šuš3 title belongs to the father, Ur-Nigar, not to A-kalla (seal syntax). Sumerian 'he2-na-ab-szum2-mu' is a precative 'may he give it to him'. Whether A-kalla son of Ur-Nigar is the same as the well-known Umma official is not checked here. No line drawing on CDLI; photo only.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Medium-high.


## P519407 — RIME 2.01.04.add59, ex. 001
- CDLI: https://cdli.earth/artifacts/519407 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/519407)
- One-line description: Old Akkadian royal inscription on a clay plaque: Naram-Suen settles a boundary claim of Šubur-Nagarpae, governor of Umma, against Adab, with witnesses from Adab, Tallani, Ibrat and Pašime and the governor of Adab, Lugal-ša.
- Period: Old Akkadian (ca. 2340-2200 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Royal Inscription
- Language: Akkadian with Sumerian logograms (ATF 'lang akk'; CDLI catalogue says Sumerian)
- Museum no.: IM -- (National Museum of Iraq, Baghdad, Iraq)
- Dimensions: 97.0 x 96.0 mm (h x w)
- Date (CDLI): Naramsin.00.00.00
- Publications: Fs Sommerfeld (pp. 409-416) p.409-416 (primary); FMTLAB 2 (history); JCS 77, p.197-204 p.197-204 (history)
- Images: /workspace/sumerian-tablets/batch3/P519407/P519407.jpg, /workspace/sumerian-tablets/batch3/P519407/P519407_d.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre draw (Royal Inscription)
- **Category: History & Royal Inscriptions; Legal Texts**
- **Confidence: Low-medium**

### Plain English
```
This royal inscription is broken. Perhaps Šubur-Nagarpae, governor of Umma, made a claim, and King Naram-Suen established the boundary for Ninhursag. The elders of the towns are mentioned, and a phrase about those towns is unclear. On the back, after a break, people of Umma, Adab, Tallani, Ibrat, and Pašime who were before them, and the boundary markers, are named. The governors of Umma and of Adab, Lugal-ša, are named at the piling up of the boundary markers, and the last verb is unclear.
```

### Transliteration (CDLI ATF)
```
&P519407 = RIME 2.01.04.add59, ex. 001
#atf: lang akk 
@object plaque 
@obverse 
@column 1 
1. 1(asz@c) szul-{d}nagar-pa-e3 
2. _ensi2_ 
3. umma{ki} 
4. ir3-gum-ma 
5. {d}na-ra-am-{d}suen 
6. _lugal_ 
$ rest broken 
@column 2 
1. _ki-sur-ra_ 
2. a-na {d}nin-hur-sag 
3. u-ki2-in 
4. _abba2-abba2_ 
5. _iri{ki}-iri{ki}_ 
6. e3-da-a-szum 
$ rest broken 
@reverse 
@column 1 
$ beginning broken 
1'. [_abba2?-abba2?_] 
# or _ensi2-ensi2_ 
2'. [umma{ki}] 
3'. adab#{ki} 
4'. tal#-la-ni{ki} 
5'. ib-ra-at{ki} 
6'. pa2-szi2-me{ki} 
7'. szu-ut ma-ha-ar-su-nu 
8'. _BULUG4-GI_ 
$ erasure 
@column 2 
$ beginning broken 
1'. [szul-{d}nagar-pa-e3] 
2'. _ensi2#_ 
3'. umma{ki} 
4'. lugal-sza3 
5'. _ensi2_ 
6'. adab{ki} 
7'. in sa-ba{ki} _BULUG4-GI_ 
8'. i-s,a-da
```

### Tentative translation
```
Obv. col. i 1. Šul(? CDLI; Salgues & Westenholz: Šubur)-Nagarpae,
2. the governor (ensi2)
3. of Umma,
4. made a claim (ir3-gum-ma, Akk. irgum-ma 'he claimed, and'),
5. Naram-Suen,
6. the king,
(rest broken)
col. ii 1. the boundary (ki-sur-ra)
2. for Ninhursag
3. he established (u-ki2-in, Akk. ukīn).
4. The elders (abba2-abba2)
5. of the towns (iri{ki}-iri{ki})
6. e3-da-a-szum (meaning unclear to me; perhaps the 'neighbouring towns' that the editors discuss)
(rest broken)
Rev. col. i (beginning broken)
1'. [the elders?] (CDLI comment: or 'the governors')
2'. [of Umma],
3'. Adab,
4'. Tallani,
5'. Ibrat,
6'. Pašime,
7'. who were before them (szu-ut ma-ha-ar-su-nu),
8'. the boundary markers (BULUG4-GI) ...
(erasure)
col. ii (beginning broken)
1'. [Šubur-Nagarpae],
2'. governor
3'. of Umma,
4'. Lugal-ša,
5'. governor
6'. of Adab:
7'. in the piling-up (CDLI: in sa-ba{ki}; editors: in sapāki) of the boundary markers
8'. they ... (i-s,a-da, unclear).
```

### Notes / uncertain words
Background source (abstract only): Salgues & Westenholz, 'A Boundary Dispute between Adab and Umma', JCS 77 (2025) 197-204, https://www.journals.uchicago.edu/doi/10.1086/736079. **Language:** the ATF is marked '#atf: lang akk'. This is an Akkadian text with Sumerian logograms (ensi2, lugal, ki-sur-ra, abba2), but CDLI's catalogue lists the language as Sumerian. I include it as the one royal inscription in the genre draw; the site label is 'Akkadian (with Sumerian logograms)'. **Sources:** the gist (Naram-Suen settles a land claim by the governor of Umma in favour of Adab; witnesses from Adab, neighbouring towns, and Tallani, Ibrat and Pašime; boundary markers 'piled up' before both governors; Lugal-ša of Adab first attested here) comes from the abstract of Salgues & Westenholz, JCS 77 (2025), which re-edits Lafont's 2020 edition (Fs Sommerfeld pp. 409-416). I have not seen either article; the line renderings are mine. kisura 'border, boundary; territory' (ePSD2), bulug 'needle ... stake; boundary' (ePSD2). Akkadian: irgum from ragāmum 'to claim (legally)', ukīn 'he established', šūt maḫar-šunu 'who (were) before them' (standard Old Akkadian grammar; my reading). **Divergences from the 2025 edition:** CDLI's ATF gives the Umma governor as 'szul-{d}nagar-pa-e3' and rev. ii 7' as 'in sa-ba{ki}' (a place 'Saba'), while the editors read Šubur-Nagarpae and 'in sapāki pulukke' 'in the piling-up of the boundary markers'. I follow the editors for the sense. obv. ii 6 and rev. ii 8' are left unclear. CDLI's artifact page lists the object as IM (National Museum of Iraq), while the CDLI page for the JCS 77 article lists its collection as 'Adra, Jawad, Heri, Lebanon'.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Low-medium.


## P010263 — OIP 099, 327
- CDLI: https://cdli.earth/artifacts/10263 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/10263)
- One-line description: ED IIIa Abu Salabikh literary tablet "Lugalbanda and Ninsun": the earliest story of the meeting and marriage of the hero Lugalbanda and the goddess Ninsun (much is unclear).
- Period: ED IIIa (ca. 2600-2500 BC)
- Provenience: uncertain (mod. Abu Salabikh)
- Genre: Literary (CDLI: Lugalbanda and Ninsun.)
- Museum no.: IM 070263 (National Museum of Iraq, Baghdad, Iraq)
- Dimensions: not listed
- Date (CDLI): not listed
- Publications: JCS 20 (pp. 73-88) 1966, 085 (citation); OIP 99 327 (primary); OIP 99 p. 91 (citation); JCS 41 (pp. 069-086) (history); OrAnt 20 (pp. 81-97 & 305) 087 (citation); JEOL 47, p.73-89 (history); Bing 1977 (citation); Wilcke 1987-1990, 130-131 (citation); Alster 1992, 063 (citation)
- Images: /workspace/sumerian-tablets/batch3/P010263/P010263.jpg, /workspace/sumerian-tablets/batch3/P010263/P010263_l.jpg  (_l = lineart, _d = detail photo)
- Selected by: genre draw (Literary)
- **Category: Religion & Mythology**
- **Confidence: Low**

### Plain English
```
This early story is hard to read, and much of the wording is uncertain. Ninsun, the tutelary goddess, was going about and knew it well. Lugalbanda took her by the side and kissed her eye and mouth. They stayed in Iri'aza until day broke. A tablet was brought, and Lugalbanda perhaps bowed to the ruler of Uruk. The ruler asked to admire the things brought from the mountains, and the Anuna gods, perhaps, set them in order. Lugalbanda went out to the outer courtyard. Ninsun hurried, perhaps stood in the water, and touched the ground, and Lugalbanda washed. She told him that he was a spouse brought from the mountains, and to speak sweet words. The tablet ends with 5 men and broken lines about the courtyard of a gate.
```

### Transliteration (CDLI ATF)
```
&P010263 = OIP 099, 327 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. {d}lamma nin-sun2 agarin 
2. mu-DU-DU
3. [{d}]lamma nin#-sun2-ke4 gal in-zu 
4. igi mu-lib 
5. giri3-na mu-nu 
@column 2 
1. lugal#-banda3{da} gal-zu# 
2. {d}lamma nin-ra 
3. da mu-ni-dab 
4. igi a-sub5
5. ka a-sub5
6. bir2 gal in-ga-mu-zu 
@column 3 
1. [{d}lamma nin-sun2 u2] 
2. mu-DU 
3. u2-a-za mu-zal ba-bara3 
4. ki hi-is 
5. en-na u4 zal 
6. uruaz dur2 al-durunx(|KU.KU|)-esz2 
@column 4 
1. [lugal-banda3{da}] 
2. gal in-zu 
3. ni2-rix(RU) szu im-ti 
4. {d}lamma nin-sun2 lugal-banda3{da} 
5. inim mu-gi4-gi4 
@column 5 
1. [en-ra unu-sze3] 
2. [ga-da]-zi# 
3. dub mu-kux(DU)-sze3 
4. lugal-banda3{da} 
5. en-ra ki mu-na-za 
6. en lugal-banda3{da} 
@reverse 
@column 1 
1. inim mu-gi4-gi4 
2. nig2 kur-ta de6-zu 
3. u6 ga-du11 
4. a-nun si mu-sa2-sa2-[ne] 
5. nig2 kur#-[ta] de6-[zu] 
6. [u6 ga-ne-du11] 
@column 2 
1. lugal-banda3{da#} kisal-bar-sze3 
2. im-ma-ta#-e3# 
3. ni2#-rix(RU) gu2-ku5 
4. ni2-rix(RU) a-nun 
5. e2# szu [i3-ni]-gi4# 
6. [amalu] 
7. [lugal-banda3{da}] 
@column 3 
1. ab-lal3 im-ta-e3 
2. {d}lamma nin-sun2 
3. i3-ul4 a-gub ki# ba-tag 
4. lugal-banda3{da} 
5. ha-luh 
6. e2# [a] ki# ub#-tag# 
7. amalu# 
@column 4 
1. lugal-banda3{da}-ra 
2. inim mu-gi4-gi4 
3. za dam kur-ta mu-DU 
4. dam mu-da-nu 
5. uszbarx(|U2+UR2|) nitalam 
6. dumu-zu me-te 
7. sza3 du10 du11-ma 
@column 5 
1. 5(disz) nita 
$ blank space 
2. ni2-rix(RU) a#-nun# e2 mu-za 
3. kisal-bar ka2-szar2-tum2#-tum2-ma 
4. kusz4# szu# ga#-ti 
5. ni2-rix(RU) [a]-nun# 
6. [e2 inim mu-gi4-gi4]
```

### Tentative translation
```
Obv. col. i 1. The tutelary goddess (lamma) Ninsun, ... (agarin),
2. was going about (mu-DU-DU).
3. Lamma Ninsun knew (it) well (gal in-zu);
4. she ... the eye (igi mu-lib),
5. lay down(?) at his feet (giri3-na mu-nu).
col. ii 1. Lugalbanda, the wise one (gal-zu),
2. to Lamma Nin(sun)
3. took (her) by the side (da mu-ni-dab);
4. kissed the eye (igi a-sub5),
5. kissed the mouth (ka a-sub5),
6. ... he also knew greatly (bir2 gal in-ga-mu-zu).
col. iii 1. [Lamma Ninsun ... plants]
2. brought (mu-DU);
3. in the grass(?) (u2-a-za) she passed (the time) (mu-zal), it was spread out (ba-bara3);
4. the place was ... (ki hi-is);
5. until day broke (en-na u4 zal),
6. in Iri'aza they stayed (uruaz dur2 al-durunx-esz2).
col. iv 1. [Lugalbanda]
2. understood well;
3. took the ... in hand (ni2-rix szu im-ti).
4. Lamma Ninsun to Lugalbanda
5. replied:
col. v 1. ["To the en, to Uruk]
2. [let us go(?)]";
3. to the tablet that had been brought,
4. Lugalbanda
5. bowed down(?) to the en (en-ra ki mu-na-za);
6. the en to Lugalbanda
Rev. col. i 1. replied:
2. "The things brought from the mountains,
3. let me admire (u6 ga-du11)!" —
4. the Anuna(?) (a-nun) set (them) in order;
5-6. "the things brought from the mountains, [let me admire them]."
col. ii 1. Lugalbanda to the outer courtyard (kisal-bar)
2. went out;
3. ... (ni2-rix gu2-ku5),
4. ... the Anuna(?);
5. the house answered [...];
6. [the amalu priestess(?)]
7. [Lugalbanda ...]
col. iii 1. came out of the nest (ab-lal3);
2. Lamma Ninsun
3. hurried(?) (i3-ul4), stood in the water(?), touched the ground (ki ba-tag);
4. Lugalbanda
5. washed (ha-luh);
6. the house [...] touched the ground(?);
7. the amalu priestess(?).
col. iv 1. To Lugalbanda
2. she replied:
3. "You, a spouse brought from the mountains (za dam kur-ta mu-DU),
4. a spouse is not with ... (dam mu-da-nu);
5. father-in-law (uszbarx) and equal spouse (nitalam),
6. your son, the fitting one(?) (me-te),
7. speak sweet words to the heart (sza3 du10 du11-ma)."
col. v 1. 5 men.
2. ... the Anuna(?), the house ...;
3. the outer courtyard of the gate Šar-tumtum(?) (ka2-szar2-tum2-tum2-ma),
4. let me take the ... in hand (kusz4 szu ga-ti);
5. ... the Anuna(?);
6. [the house replied].
```

### Notes / uncertain words
Background sources (not consulted directly): Jacobsen, 'Lugalbanda and Ninsuna', JCS 41 (1989) 69-86; Lisman, JEOL 47 (2018-19) 73-89; summary in Wikipedia 'Ninsun', https://en.wikipedia.org/wiki/Ninsun. **This is a very difficult Early Dynastic literary text and my rendering is a word-by-word attempt (Low).** Only one copy survives. The standard editions are Jacobsen 1989 (JCS 41) and Lisman 2018-19 (JEOL 47), listed by CDLI; I could not consult them. Wikipedia 'Ninsun' summarizes them: Ninsun meets Lugalbanda, they spend a night in Iri'aza, a tablet arrives, they go to the en of Uruk, and the marriage is arranged. That frame guided my line division, so the narrative order above leans on that summary, not on my own reading. Glosses checked in ePSD2: lammar '(female) tutelary deity' (wr. d lamma), ne su-ub 'to kiss' (sub, ePSD2; written here a-sub5 without ne), durun 'to sit, plural stem of tuš; to dwell' (wr. durunx(KU.KU), ePSD2), u6 dug4 'to admire; to regard' (ePSD2), ablal 'nest' (ePSD2, wr. ab-lal3), luh 'to clean, wash' (ePSD2, wr. hu-luh / ha-luh here), ušbar 'father-in-law; mother-in-law' (ePSD2, wr. ušbarx(U2.UR2), ED IIIa attested), nitalam '(equal ranking) spouse' (ePSD2), amalu 'a priestess; goddess' (ePSD2). Not found in ePSD2 searches (2026-12-03): agarin (Wikipedia's summary mentions beer bread; agarin may be a bread or mash term, unverified), kisal-bar (I take it as kisal 'courtyard' + bar 'outer'), ni2-rix(RU), a-nun (I guess the gods Anuna, low), ka2-szar2-tum2-tum2-ma (a gate name, guess). 'Iri'aza' = uruaz (CDLI), a mountain place per the summary. ED orthography often omits grammatical elements, so person and tense are guesses throughout.

### Revised after review (2026-12-03)
Not yet reviewed separately. Drafted 2026-12-03 by Cuneiform Scholar with the batch-1/2 review checks applied at the drafting stage: ePSD2/ORACC glosses, CDLI wiki year names and months, arithmetic. Confidence: Low.

## P123380 — OIP 115, 143
- CDLI: https://cdli.earth/artifacts/123380
- One-line description: Ur III Drehem receipt for one dead sheep, delivered at Tummal on day 28 from En-dingirmu and received by Ur-nigar (Šulgi 48, month 7).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: OIM A03274 (Institute for the Study of Ancient Cultures, West Asia & North Africa Museum, Chicago, Illinois, USA)
- Dimensions: 23.0 x 20.0 x 12.0 mm (H x W x T)
- Date (CDLI): Šulgi.48.07.28
- Publications: OIP 115, 143 (primary)
- Images: /workspace/sumerian-tablets/batch5/P123380/P123380.jpg
- Selected by: plain random draw (seed 20261214)
- **Category: Livestock; Receipts & Transactions**
- **Confidence: High**

### Plain English
```
On day 28, in Tummal, Ur-nigar received 1 dead sheep from En-dingirmu. The month is the Festival of Šulgi, the seventh month at Drehem. The year is the one in which Harši and Kimaš were destroyed, the 48th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P123380 = OIP 115, 143 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu 
2. ba-usz2 
3. u4 2(u) 8(disz)-kam 
4. sza3 tum-ma-al{ki} 
5. ki en-dingir-mu-ta 
@reverse 
1. ur-nigar{gar} 
2. szu ba-ti 
$ blank space 
3. iti ezem-{d}szul-gi 
4. mu ha-ar-szi{ki} u3 ki-masz{ki} ba-hul 
```

### Tentative translation
```
Obv. 1. 1 sheep (udu),
2. dead (ba-uš2),
3. day 28,
4. in Tummal;
5. from En-dingirmu
Rev. 1. Ur-nigar
2. received.
3. Month: Festival of Šulgi (Drehem month 7).
4. Year: "Harši and Kimaš were destroyed" (= Šulgi 48).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization of this tablet (oracc.museum.upenn.edu/epsd2/admin/ur3/P123380/html, fetched 2026-12-14 with curl -k; saved refs/oracc_P123380.html): udu [sheep], uš [to die] (ba:uš), ud [day], šag [heart] (šag4 'in, inside'), Tummal (SN), ki [place] (ki PN-ta 'from PN'), Endingirŋu (PN), Urniŋarak (PN), šu teŋ 'to receive' (šu ba-ti), itud [month], Ezemšulgirak (MN), Harši (SN), u [and], Kimaš (SN), hulu [to be bad] (ba-hul 'was destroyed'). ORACC normalizes the receiver's name as Ur-niŋarak (ur-nigar{gar}); I give the conventional English 'Ur-nigar'.

Numbers: 1(diš) = 1; day 2(u) 8(diš) = 20 + 8 = 28. Single animal, no total to check.

Year: the tablet's own wording 'mu ha-ar-ši{ki} u3 ki-maš{ki} ba-hul' is a short form of Šulgi 48b, 'mu ha-ar-ši{ki} ki-maš{ki} hu-ur5-ti{ki} u3 ma-da-bi u4 1-bi ba-hul' ("Harši, Kimaš, Hurti and their territories were destroyed in a single day"; CDLI wiki year_names_shulgi, fetched 2026-12-14, refs/wiki_year_names_shulgi.txt). The CDLI date field (Šulgi.48) agrees. Note that 'mu ha-ar-ši{ki} ba-hul' alone is Šulgi 27b, and 'ki-maš ... ba-hul' alone is Š46; the pairing Harši + Kimaš only fits 48b. The wiki's Amar-Suen 1b, 'mu us2-sa ha-ar-ši{ki} u3 ki-maš{ki} ba-hul' ('year after Harši and Kimaš were destroyed'), uses exactly this tablet's wording after us2-sa, confirming it as a current short form of Š48; since this tablet has no us2-sa, AS 1 is excluded. Šulgi 48 ≈ 2045 BC (MC; Sallaberger & Schrakamp 2015 give Šulgi 2092-2045 MC, via scholarship-review.md §5). Confidence in the year: High.

Month: ezem-{d}šul-gi 'Festival of Šulgi' (ORACC MN Ezemšulgirak; CDLI wiki ur_iii_calendars lists it among the Drehem months and notes that it occurs in all Ur III calendars except Nippur's). Its place as Drehem month 7 rests on the CDLI date field (…07…) and the wiki note that a2-ki-ti was month 6 before Šu-Suen 3; the wiki month list fetched is alphabetical, so the number 7 is [not verified directly from a month table this session] (Medium-high).

Context: ba-uš2 receipts of dead animals 'from PN' received by an official are typical of the Drehem 'dead animal' office; Ur-nigar(gar) as the receiving official in late Šulgi is my recollection of the Drehem literature (e.g. Tsouparopoulou's work on the dead-animal archive) and is [not verified] this session. En-dingirmu's office (shepherd or herd manager?) is [not verified]. Tummal is the cult place of Ninlil near Nippur (ORACC SN Tummal); the receipt places the death there.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim from CDLI. B: every lemma checked against the live ORACC lemmatization. C: place values checked (28). D: year from the tablet's own wording (Š48b short form), checked against the wiki; CDLI date agrees; MC date added. E: no metrology beyond a head count. F: no total. G: disagreement — none found; the Harši-only / Kimaš-only short forms (Š27, Š46) were checked and excluded. H: unverified points (month number source, identities of the officials) marked. Change from first draft: month number qualified as not verified from a month table.


## P210007 — LB 0548
- CDLI: https://cdli.earth/artifacts/210007
- One-line description: Ur III Girsu roster of workers (guruš) counted by labor capacity (full, ½, ⅓), many of them a-ru-a 'votive-offering' (dedicated) persons; overseer Dati, via Lu-ekare; month Festival of Šulgi.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: LB 0548 (de Liagre Böhl Collection, Netherlands Institute for the Near East, Leiden, The Netherlands)
- Dimensions: not given by CDLI
- Date (CDLI): 00.00.07.00 (month only; no year on the preserved tablet)
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch5/P210007/P210007.jpg
- Selected by: plain random draw (seed 20261214)
- **Category: Labor & Personnel**
- **Confidence: Medium (structure and totals); Low for the category labels im-e tak4-a-me, en-u2, ĝeš-e dab5-ba-me**

### Plain English
```
This roster is broken in several places. It lists workers by full, half, and third capacity, many of them dedicated persons. Some groups are marked with phrases that are uncertain. The totals that survive are 30 full workers, 7 at half capacity, and 3 at one third. The overseer was Dati, and it went via Lu-ekare. The month is the Festival of Šulgi.
```

### Transliteration (CDLI ATF)
```
&P210007 = LB 0548 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 1(asz@c) lu2-{d}igi-ma-sze3 
2. dumu bar-ra-ni 
3. 1(asz@c) ka5-a-mu 
4. dumu lugal-ba-sa6 
5. 1(asz@c) lu2-e2-an-na 
6. dumu a-tu simug 
7. 1(asz@c) lu2-{d}na-ru2-a 
8. dumu ha-ba 
9. 1(asz@c) lu2-{d}nin-szubur 
10. ki ur-{d}su4-an-na szandana-ta 
11. 1(asz@c) nin-a2-ga2 
12. a-ru-a giri3-ni-ba-dab5 
13. 1(asz@c) {d}na-ru2-a-igi-du 
14. a#-ru#-a# ur-{d}nin-szubur 
15. [...] 
$ rest broken 
@column 2 
1. 1/2(asz@c) a-du10-ga 
2. dumu nin#-{d}li9-si4# 
3. 1/2(asz@c) ma2-gur8-re x 
4. 1/2(asz@c) lu2-{d}nin-szubur 
5. 1/2(asz@c) an-gu x 
6. dumu lugal-a2-zi-da 
7. 1/2(asz@c) ur-mes 
8. dumu geme2-bara2-si-ga 
9. im-e tak4-a-me 
10. 1(asz@c) lu2-{d}suen 
11. 1(asz@c) lu2-{d}nin-szubur 
12. en-u2-me 
13. 1(disz) ur-zigum-ma 
14. a-ru-a al-la 
15. x x x-he2-gal2 
$ rest broken 
@reverse 
@column 1 
$ beginning broken 
1'. x x x 
2'. a-ru-a lu2-kisal szu-ku6 
3'. 1(disz) du-du dumu s,e2-lu-usz 
4'. im-e tak4-a-me 
5'. 1(disz) in-szi-ni-iq 
6'. a-ru-a {d}utu-sa6-ga muszen-du3 
$ blank space 
7'. a-ru-a gibil-me 
$ blank space 
8'. 1/3(disz) lu2-{d}nin-szubur 
9'. dumu a-ab-ba 
10'. 1/3(disz) ur-{d}ba-ba6 
11'. ki ur-{d}esz3-du10-nun-ta 
12'. 1/3(disz) bad3?-iri-na 
13'. dumu nin-da-nir-gal2 
14'. im-e tak4-a-me 
@column 4 
$ beginning broken 
1'. du6 AN [...] 
2'. 1(asz@c) lu2-{d}na-ru2-a 
3'. dumu ur-mes 
4'. 1(asz@c) ur-{d}nun-gal en-u2 
$ blank space 
5'. ugula da-a-ti 
$ blank space 
6'. szunigin 3(u@c) gurusz 
7'. szunigin 7(asz@c) gurusz a2 1/2(asz@c) 
8'. szunigin 3(asz) gurusz 1/3(disz) 
9'. gesz-e dab5-ba-me 
10'. giri3 lu2-e2-kar-re 
11'. iti ezem-{d}szul-gi 
```

### Tentative translation
```
Obv. i
1. 1 (full worker): Lu-Igimaše,
2. son of Barrani;
3. 1: Ka'amu,
4. son of Lugal-basa;
5. 1: Lu-Eanna,
6. son of Atu, the smith (simug);
7. 1: Lu-Narua,
8. son of Haba;
9. 1: Lu-Ninšubur,
10. from Ur-Suana, the chief gardener (šandana);
11. 1: Nin-aga,
12. votive offering (a-ru-a) of Ĝiri-nibadab;
13. 1: Narua-igidu,
14. votive offering of Ur-Ninšubur;
15. [...]
(rest broken)
Obv. ii
1. ½: Adugga,
2. son of Nin-Lisi;
3. ½: Magure x;
4. ½: Lu-Ninšubur;
5. ½: Angu x,
6. son of Lugal-azida;
7. ½: Ur-mes,
8. son of Geme-barasiga;
9. they are "left by themselves"(?) (im-e tak4-a-me).
10. 1: Lu-Suen;
11. 1: Lu-Ninšubur;
12. they are en-u2(s)(?).
13. 1: Ur-zikuma,
14. votive offering of Alla;
15. x x x-hegal
(rest broken)
Rev. i
(beginning broken)
1'. x x x
2'. votive offering of Lu-kisal, the fisherman (šu-ku6);
3'. 1: Dudu, son of Ṣeluš;
4'. they are "left by themselves"(?).
5'. 1: Inšiniq,
6'. votive offering of Utu-saga, the fowler (mušen-du3).
7'. They are new votive offerings (a-ru-a gibil-me).
8'. ⅓: Lu-Ninšubur,
9'. son of Aba;
10'. ⅓: Ur-Baba,
11'. from Ur-Ešdunun;
12'. ⅓: Bad-irina(?),
13'. son of Nin-danirĝal;
14'. they are "left by themselves"(?).
Rev. iv (columns ii-iii lost)
(beginning broken)
1'. mound(?) AN [...]
2'. 1: Lu-Narua,
3'. son of Ur-mes;
4'. 1: Ur-Nungal, en-u2(?).
5'. Overseer (ugula): Dati.
6'. Total: 30 full workers (guruš);
7'. total: 7 workers at half capacity (a2 ½);
8'. total: 3 workers at ⅓;
9'. they are those "seized by the wood"(?) (ĝeš-e dab5-ba-me).
10'. Via (ĝiri3) Lu-ekare.
11'. Month: Festival of Šulgi.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P210007/html, fetched 2026-12-14 with curl -k; refs/oracc_P210007.html): dumu 'child, son', arua 'votive offering', ŋuruš 'able-bodied male worker', šuniŋin 'total', taka 'to set aside, leave behind, abandon' (tak4-a), ni 'self' (ORACC reads the sign IM here as ni2-e), santanak 'chief gardener' (šandana), simug 'smith', šukud 'fisherman' (šu-ku6), mušendu 'fowler', lukisal 'courtyard worker' (in rev. i 2' it is part of a name/title: lu2-kisal), atu 'doorkeeper?' (ORACC lemmatizes a-tu in obv. i 6 as a noun; I take it as the father's name Atu, the smith — either is possible), ugula 'overseer', ŋiri 'via', dab 'to seize, take', gibil 'new', dud 'mound' (du6). Persons as ORACC PN lemmas.

Numbers and units: 1(aš@c) is CDLI's notation for the curved (round) AŠ used to count workers; ½(aš@c) and ⅓(diš) mark labor capacity. Line 7' 'a2 ½' = 'labor (a2) of ½' (Medium-high: standard Ur III practice of rating workers by fractional capacity; ORACC a2 'arm'). 3(u@c) = 30 (place value: u = tens). Totals check against what survives: the 3 workers at ⅓ in rev. i 8'-12' match total 3 exactly (High). The 7 at ½: 5 survive (obv. ii 1-7); 2 are in lost parts (consistent). The 30 full workers: 11 entries with 1(aš@c) plus 3 with 1(diš) (obv. ii 13; rev. i 3', 5') survive = 14; the other 16 must be in the broken parts (consistent, unverifiable). Whether the 1(diš) entries count among the 30 is not stated (Medium-low). In aggregate capacity: 30 + 7×½ + 3×⅓ = 34½ worker-units (my arithmetic; the tablet does not give this figure).

Category labels (Low): 'im-e tak4-a-me' — ORACC reads ni2-e tak4-a 'left by/to themselves'; it could mean persons who had been 'released' or 'left' (e.g. by a former owner), but I found no secure explanation this session [not verified]. 'en-u2-me': ORACC tags En-u2 as a personal name, but here it follows two names with plural -me and in rev. iv 4' stands after a name like a title, so I suspect a status or professional term; meaning [not verified]. 'ĝeš-e dab5-ba-me': literally 'they are seized by the wood' (ORACC ŋeš + dab); possibly a work-gang held for timber or in stocks — [not verified]; do not rely on either.

a-ru-a 'votive offering': in Ur III Girsu, people (often women, children, the poor) dedicated to a temple by a named person are called a-ru-a PN 'votive gift of PN' (ORACC/ePSD2 arua 'votive offering'); 'a-ru-a gibil-me' = 'they are new dedicatees'. The social reading (dedicated persons) is the standard interpretation in Ur III scholarship (e.g. Gelb's work on arua) as I recall [not verified this session].

Bad3-irina: ORACC lemmatizes it as FN (field name); here it is followed by 'dumu Nin-danirĝal' 'son of ...', so it must be a personal name in this text (Medium). 'ma2-gur8-re x' and 'an-gu x': the trailing x is unread.

Month: ezem-{d}šul-gi 'Festival of Šulgi'. CDLI gives month 07; the CDLI wiki's Girsu month list was empty when checked (sources.md), so the Girsu month number is from the CDLI date field only [not verified]. No year is preserved; date: Ur III, Šulgi's later reign or after (the month is named after the deified Šulgi; the month name could not exist before his deification — date range [not verified]).

**Scholarly disagreement (lemma vs. context).** ORACC: En-u2 = PN, Bad3-irina = FN. Context here: status term(?) and PN respectively. Our choice: follow context, flag both.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim (blank lines removed only). B: lemmas from the live ORACC lemmatization; departures (a-tu, en-u2, bad3-iri-na) stated. C: place values checked (3(u@c) = 30; fractions). D: no year on tablet; month only, number from CDLI field. E: labor-capacity units explained. F: totals compared with the surviving entries (⅓ group exact; others consistent with breaks). G: disagreement noted. H: category labels marked Low/[not verified]. Kept ĝeš-e dab5-ba-me at the literal ORACC sense rather than guessing an English category; otherwise no changes after the self-check.


## P130388 — StBibFran 4 2
- CDLI: https://cdli.earth/artifacts/130388
- One-line description: Ur III Umma balanced wool account (niĝ2-ka9-ak siki) of Šara-zame: wool received (from Lu-kalla, I-kalla, etc.; years Amar-Suen 8 and 9) totalling 6 talents 8 minas 15 shekels, spent mainly on 101 U2-cloths; expenditure exceeds receipts by 27 minas 11⅔ shekels; dated Šu-Suen 1.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: StBi 00708 (Studium Biblicum Franciscanum Archaeological Museum, Jerusalem)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.08, Amar-Suen.09, Šū-Suen.01 (accounting period AS 8 to ŠS 1)
- Publications: StBibFran 4, 2 (primary)
- Images: /workspace/sumerian-tablets/batch5/P130388/P130388.jpg, /workspace/sumerian-tablets/batch5/P130388/P130388_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214)
- **Category: Accounts & Balances; Textiles**
- **Confidence: Medium-high (arithmetic verified); Medium for the account-holder's name**

### Plain English
```
This wool account of perhaps Šara-zame is broken at the start and in the middle. Wool received totals 6 talents 8 minas 15 shekels. Most of it went into fine and middle-quality cloths. The expenditure is 6 talents 35 and 1/3 minas 6 and 2/3 shekels, a surplus of 27 minas 11 and 2/3 shekels over what was received. The year is the one in which Šu-Suen became king, his 1st year.
```

### Transliteration (CDLI ATF)
```
&P130388 = StBibFran 4 2 
#atf: lang sux 
@tablet 
@obverse 
1. [...] 
2'. [mu en eridu]{ki} ba-hun 
3'. [... ma]-na 1(u) 5(disz) gin2 siki gir2 
4'. [... ma]-na siki ge6 
5'. [mu] en kar-zi-da{ki} ba-<hun> 
6'. [ki] lu2-kal-la-ta 
7'. [x] ma-na siki ge6 
8'. [ki] i3-kal-la-ta 
9'. 6(asz) gu2 8(disz) ma-na 1(u) 5(disz) gin2 siki hi-a 
10'. sza3-bi-ta 
11'. 1(gesz2) 1(u) 5(disz) tug2 u2 kal 
12'. 2(u) 6(disz) tug2 u2 muru13 
13'. ki-la2-bi 5(asz) gu2 5(u) 5(disz) 1/3(disz) [ma-na] 
14. [...] 
$ rest broken 
@reverse 
$ beginning broken 
1'. [...] 
2'. [...] ma-na 2(disz) gin2 
3'. szunigin 6(asz) gu2 3(u) 5(disz) 1/3(disz) ma-na 6(disz) 2/3(disz) gin2 siki hi-a 
4'. zi-ga-am3 
5'. diri 2(u) 7(disz) ma-na 1(u) 1(disz) 2/3(disz) gin2 siki hi-a 
6'. [nig2]-ka9-ak siki 
7'. [{d}]szara2-za-me 
8'. [mu {d}]szu-{d}suen lugal 
```

### Tentative translation
```
Obv. 1. [...]
2'. [year: "the en-priestess of Eridu] was installed" (= Amar-Suen 8);
3'. [... mi]nas 15 shekels of ĝir2(-gul) wool(?);
4'. [... mi]nas of black wool;
5'. [year:] "the en-priestess of Karzida was <installed>" (= Amar-Suen 9);
6'. [from] Lu-kalla;
7'. [x] minas of black wool
8'. [from] I-kalla.
9'. (Total received:) 6 talents 8 minas 15 shekels of assorted wool (siki hi-a).
10'. From this:
11'. 75 U2-cloths of fine quality (kal),
12'. 26 U2-cloths of middle quality (murub),
13'. their weight: 5 talents 55⅓ [minas];
14. [...]
(rest broken)
Rev. (beginning broken)
1'. [...]
2'. [...] minas 2 shekels;
3'. total: 6 talents 35⅓ minas 6⅔ shekels of assorted wool,
4'. is the expenditure (zi-ga-am3).
5'. Surplus (diri): 27 minas 11⅔ shekels of assorted wool.
6'. Wool account
7'. of Šara-zame (?).
8'. [Year:] "Šu-Suen (became) king" (= Šu-Suen 1).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P130388/html, fetched 2026-12-14, curl -k; refs/oracc_P130388.html): siki 'wool', giggig 'black' (ge6), hi 'to mix' (siki hi-a 'assorted wool'), ŋirgul 'a qualification of wool' (for siki gir2 in obv. 3' — ORACC lemmatizes the GIR2 here as ŋir2-gul; the ATF shows only gir2, so the reading is Medium), {tug2}U2 'an article of clothing', kal 'rare, valuable' (= top quality), murub 'middle', kila 'weight' (ki-la2-bi 'its weight'), šuniŋin 'total', ziga 'expenditure', dirig 'to exceed' (diri 'surplus'), niŋkas + ak 'account' (niĝ2-ka9-ak), gun 'talent', mana 'mina', giŋ 'shekel', en 'priest(ess)', huŋ 'to hire, install' (ba-hun), Eridug (SN), Karzida (TN). Persons: Lukala, Ikala, Šara₂.za.me (ORACC PN).

Metrology (metrology.md, Ur III weight): 1 gu2 (talent) = 60 ma-na; 1 ma-na (mina) = 60 gin2 (shekels) ≈ 500 g; 1 gin2 ≈ 8.3 g. Totals: receipts 6 gu2 8 ma-na 15 gin2 = 368¼ minas ≈ 184 kg; expenditure 6 gu2 35⅓ ma-na 6⅔ gin2 = 395 minas 26⅔ shekels ≈ 197.7 kg.

Place values: 1(geš2) 1(u) 5(diš) tug2 = 60 + 10 + 5 = 75 (geš2 = 60, not 1); 2(u) 6(diš) = 26; 6(aš) gu2 = 6 talents (aš used for gu2 counts); 5(aš) gu2 5(u) 5(diš) ⅓ ma-na = 5 talents 55⅓ minas.

Arithmetic check (High): expenditure 395 ma-na 26⅔ gin2 − receipts 368 ma-na 15 gin2 = 27 ma-na 11⅔ gin2, exactly the diri of rev. 5'. So 'diri' here means the scribe spent more than he received (an overspend credited to him), and obv. 9' is the receipts total (the line before šag4-bi-ta 'from this'). Cloth: 101 cloths weigh 355⅓ minas, average ≈ 3.52 minas (≈ 1.76 kg) per cloth (my arithmetic; the tablet gives no unit weights, so I do not split kal vs murub).

Years: obv. 2' restored '[mu en eridu]{ki} ba-hun' = short form of Amar-Suen 8b ('Ennune-kiag-Amar-Suen was installed as en-priestess of (Enki in) Eridu'); obv. 5' 'mu en kar-zi-da{ki} ba-<hun>' = short form of Amar-Suen 9c ('En-Nanna-Amar-Suen-kiagra was installed ... as en of Nanna of Karzida'); rev. 8' '[mu {d}]šu-{d}suen lugal' = Šu-Suen 1 (CDLI wiki amar-suen_year-names and year_names_shu-suen, fetched 2026-12-14). The account date is the latest, Šu-Suen 1 ≈ 2035 BC (MC; Sallaberger & Schrakamp 2015 via scholarship-review.md §5); AS 8 ≈ 2037, AS 9 ≈ 2036 BC (MC). The year in obv. 2' is restored by CDLI; 'eridu' survives, so AS 8 is High-probability. The emendation ba-<hun> in 5' is CDLI's.

Account holder: '[{d}]šara2-za-me' in rev. 7' is lemmatized as a personal name by ORACC; the name form is unusual (the -me could also be the plural copula 'they are (accounts) of ...'), so the name is Medium [not verified against the StBibFran 4 edition].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas checked against live ORACC. C: place values checked (75 cloths; aš with gu2). D: three year names quoted and identified on the wiki; latest used for the account date; MC dates added. E: talent/mina/shekel with ≈ kg. F: balance checked and exact (diri = expenditure − receipts). G: no authorities found in disagreement. H: siki gir2 reading and the account-holder name marked Medium. Change from first draft: I first took diri as a surplus of wool left over; the arithmetic shows it is an overspend (expenditure exceeds receipts), so the note now says so.


## P289918 — BPOA 07, 2709
- CDLI: https://cdli.earth/artifacts/289918
- One-line description: Ur III Drehem receipt for 4 dead animals (incl. a sheep sired by a mountain sheep and a suckling kid/lamb sired by a wild goat) from Ūta-mīšaram, received by Šulgi-irimu on day 5 (Amar-Suen 8, month 10).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: NCBT 01432 (Newell Collection of Babylonian Tablets, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 22.0 x 20.0 x 13.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.08.10.05
- Publications: BPOA 7, 2709 (primary)
- Images: /workspace/sumerian-tablets/batch5/P289918/P289918.jpg, /workspace/sumerian-tablets/batch5/P289918/P289918_d.jpg  (_d = detail photo)
- Selected by: plain random draw (seed 20261214)
- **Category: Livestock; Receipts & Transactions**
- **Confidence: High (structure, date); Medium for obv. 3 (CDLI and ORACC read it differently)**

### Plain English
```
On day 5 Šulgi-irimu received 4 dead animals from Ūta-mīšaram. One line is broken. The others are a sheep born of a mountain sheep, a suckling kid or lamb, the reading differs, born of a wild goat, and a suckling male kid. The month is the Festival of An, the tenth month at Drehem. The year is the one in which the priestess of Eridu was installed, the 8th year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P289918 = BPOA 7, 2709 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) [...] 
2. 1(disz) [udu] a udu hur-sag 
3. 1(disz) [{munus}asz2]-gar3# ga a dara4 
4. 1(disz) masz2 ga 
@reverse 
1. ba-usz2 u4 5(disz)-kam 
2. ki u2-ta2-mi-szar-ra-am-ta 
3. {d}szul-gi-iri-mu 
4. szu ba-ti 
5. iti ezem-an-na 
6. mu en eridu{ki} ba-hun 
@left 
1. 4(disz) 
```

### Tentative translation
```
Obv. 1. 1 [...],
2. 1 [sheep], offspring (a) of a mountain sheep (udu hur-saĝ),
3. 1 suckling [female kid] (CDLI) / suckling lamb (ORACC), offspring of a wild goat (dara4),
4. 1 suckling male kid (maš2 ga),
Rev. 1. dead (ba-uš2), day 5;
2. from Ūta-mīšaram
3. Šulgi-irimu
4. received.
5. Month: Festival of An (ezem-an-na; Drehem month 10).
6. Year: "the en-priestess of Eridu was installed" (= Amar-Suen 8).
Left edge 1. (Total:) 4.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P289918/html, fetched 2026-12-14, curl -k; refs/oracc_P289918.html): udu 'sheep', a 'semen' (here 'offspring/sired by'), hursaŋ 'mountain' (udu hur-saĝ = mountain sheep, i.e. wild sheep/mouflon), ga 'milk' (= suckling), durah 'wild goat' (dara4), maš 'goat' (maš2, here male kid), uš 'to die', ud 'day', šu teŋ 'to receive', itud 'month', Ezemanak (MN), en 'priestess', huŋ 'to install' (ba-hun), Eridug (SN). Persons: Utamišaram, Šulgi-iriŋu (ORACC; written {d}šul-gi-iri-mu, 'Šulgi is my city').

**Scholarly disagreement (obv. 3).** CDLI's ATF: '1(diš) [{munus}aš2]-gar3# ga a dara4' (suckling female kid, partly restored). ORACC's text of the same tablet: '1(diš) sila4 ga a dara4' (suckling lamb). A lamb 'sired by a wild goat' would be odd zoologically; a female kid sired by a wild goat parallels line 2 (sheep sired by a wild sheep), so CDLI's restoration fits the pattern better. I have not seen the photo closely enough to decide (P289918_d.jpg is available) [not verified]. Our choice: CDLI's reading, ORACC's noted.

Numbers: four entries of 1(diš) = 4; left-edge total 4(diš) = 4 (High; arithmetic exact). Day 5(diš) = 5.

Year: 'mu en eridu{ki} ba-hun' = short form of Amar-Suen 8b ('Ennune-kiag-Amar-Suen was installed as en-priestess of (Enki in) Eridu'; CDLI wiki amar-suen_year-names, fetched 2026-12-14). CDLI date field agrees. AS 8 ≈ 2037 BC (MC; Sallaberger & Schrakamp 2015: Amar-Suen 2044-2036). Month ezem-an-na: Drehem month 10 per the CDLI date field (…10…); the wiki month list is alphabetical, so the number is [not verified from a month table this session].

Ūta-mīšaram is an Akkadian name, probably 'He (the god) found justice' (watûm 'to find' + mīšarum 'justice') — my etymology, [not verified]. Šulgi-irimu as a recipient of dead animals at Drehem in the Amar-Suen years is in line with the dead-animal receipts (cf. P123380, where Ur-nigar receives in Šulgi 48); his office is [not verified] this session.

Hybrid stock ('a udu hur-saĝ', 'a dara4') — sheep and goats sired by wild males — are a known Drehem category (ORACC lemma a 'semen'); the biological interpretation (crossbreeds) is the usual one but [not verified] this session.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas checked against live ORACC; ORACC's different text of obv. 3 found during this check and recorded as a disagreement. C: place values checked. D: year from the tablet's own wording; MC added. E: head counts only. F: total 4 checked. G: disagreement noted (CDLI vs ORACC obv. 3). H: unverified points marked. Change from first draft: obv. 3 originally followed CDLI without comment; now shows both readings.


## P268882 — CDLI Literary 000754, ex. 006 (Edubba'a A, "Schooldays", ms. E)
- CDLI: https://cdli.earth/artifacts/268882
- One-line description: Old Babylonian Nippur school tablet with part of the Sumerian composition Edubba'a A ("Schooldays"), lines 40-53: the schoolboy beaten for his language and handwriting, his plea to his father to give the teacher a gift, and the father inviting the teacher home.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Literary (ETCSL 5.01.01 Edubba A, witness)
- Museum no.: CBS 05903 + CBS 13865 + N 1796 + N 2990 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): none
- Publications: OIP 11, 010; OIP 15, 069 (CBS 13865); JAOS 69 (1949) 200 (Kramer, "Schooldays"); OrNS 13, pp. 312ff. (all 'history')
- Images: /workspace/sumerian-tablets/batch5/P268882/P268882.jpg, /workspace/sumerian-tablets/batch5/P268882/P268882_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214) — literary by chance
- **Category: Literary; School & Scribal Life**
- **Confidence: Medium (passage identified securely; several lines broken, and one key word disputed)**

### Plain English
```
This school tablet keeps part of the Schooldays story. The ends of four lines are unidentified. The boy is beaten over language, and the word for which language is disputed, and over handwriting that is not good. He speaks of the scribal art, of the standing of a big brother in the school, and asks that the teacher be given a gift. He wants to recite the word lists. His father takes up the matter, brings the teacher, and has him enter the house and sit in the place of honour. Lost words are supplied only as the sense of the longer text, and the rest is broken.
```

### Transliteration (CDLI ATF)
```
&P268882 = CDLI Literary 000754, ex. 006 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
$ beginning broken 
1'. [...]-x-en# 
>>Q000754 x 
2'. [...]-x-am3 
>>Q000754 x 
3'. [...]-x-ma 
>>Q000754 x 
4'. [...]-tum# 
>>Q000754 x 
@column 2 
$ beginning broken 
1'. [...] ab eme-gi7 x x 
>>Q000754 040 
2'. [...] szu-zu nu-sa6-sa6-e#-[...] 
>>Q000754 041 
3'. nam#-dub-sar gu2 bi2-in-du11#-[...] 
>>Q000754 042 
4'. um-mi-a bi-ni nu-mu-e-da-[...] 
>>Q000754 043 
5'. nam-dub-sar-sze3 usu-ni x 
>>Q000754 044 
6'. LIL KA KA-ga2 nam-dub-sar-[...] 
>>Q000754 045 
7'. LIL nam-szesz-esz3 x e2-dub-ba#-a# [...] 
>>Q000754 046 
8'. nig2-ba-ni szum2-ma-ab a-[...] 
>>Q000754 047 
@reverse 
@column 1 
1. [...] x-de3 szu [...] 
>>Q000754 048 
2. [...] dub-ba-a gal2#-[...] 
>>Q000754 049 
3-4. [...] dub-ba-a-ke4-ne ab-[...] ga2#-e hu-un#-szid#-[...] 
>>Q000754 050 
5-6. [dumu] e2#-dub#-ba#-a-ke4 nig2 bi-in#-[...] ad#-da-ni# inim#-ma i3-x-[...] 
>>Q000754 051 
7. [um]-mi-a e2-dub-ba-a-ta# [...] 
>>Q000754 052 
8. [...]-mu#-ni-in-[...] 
>>Q000754 053 
$ rest broken 
@column 2 
$ broken 
```

### Tentative translation
Square brackets give the sense of lost text from Attinger's translation of the composite (Attinger 2019, see notes), marked "A:"; everything else is from this tablet.
```
Obv. i 1'-4'. (ends of 4 lines; not identified)
Obv. ii
1'. (40) [The one in charge of ...] ... "Sumerian" (eme-gi7, CDLI) / "Akkadian" (eme-uri, Crisostomo/Attinger) ... x x [A: "... was spoken!", and he beat me.]
2'. (41) [My teacher said:] "Your hand(writing) is not good!" [A: and he beat me.]
3'. (42) The scribal art ... gu2 bi2-in-du11 ... [A: "I came to hate (or: neglected) the scribal art"].
4'. (43) The teacher ... did not ... me (nu-mu-e-da-[...]) [A: "Had the teacher not let me down?"].
5'. (44) Regarding the scribal art, his strength x [A: "he ... his strength on me"].
6'. (45) ... the scribal art [...] [A, ll. 45-46: "No one pushed me to reach the elementary word lists,]
7'. (46) ... the status of 'big brother' (nam-šeš-eš3) x of the school (e2-dub-ba-a) [...] [A: ... let alone the level of an advanced pupil of the school."]
8'. (47) "Give him his gift (niĝ2-ba-ni šum2-ma-ab), [and let him give you] the m[ultiplication tables] (a-[ra2])!
Rev. i
1. (48) [...] ... hand(?) [...] [A: "Let him give up (on me) the calculations and accounts!]
2. (49) [The word lists] that are (ĝal2) in the school,
3-4. (50) [each of] the schoolboys ... [them]; I too want to recite them (ĝa2-e hu-un-šid-[...])!"
5-6. (51) After the [pupil] of the school had [said] this, his father [took up] the matter (inim-ma i3-x-[...]).
7. (52) [The] teacher of the school [he had brought ...]
8. (53) [...] he made him [enter the house and sit in the place of honour] ...
(rest broken)
```

### Notes / uncertain words
Identification: CDLI aligns the lines to Q000754 (Edubba'a A) 040-053. Attinger lists this tablet as manuscript **E** ("+ CBS 5903 (SLT 10) + N 1796 + N 2990 (photo et translittération dans CDLI P268882)"), joined indirectly (+) to N 2376 + N 4331 (P277470), with obv. ii = ll. 35-47 and rev. i = 48-58 (P. Attinger, "Edubba'a A (5.1.1)", translation 2002, updated 2019, Zenodo https://doi.org/10.5281/zenodo.2599582, file at https://zenodo.org/records/2599583, downloaded 2026-12-14; refs/attinger_edubbaA.txt, §I.3). The preserved text of obv. ii 1'-8' and rev. i 1-8 matches his ll. 40-53, consistent with CDLI's alignment. ETCSL does not include Edubba'a A (ETCSL cgi returns "Composite text not found" for c.5.1.1 and t.5.1.1, 2026-12-14). The first edition is Kramer 1949 (JAOS 69, 199-215; cited by CDLI for this tablet); not consulted.

**Scholarly disagreement (line 40, this tablet).** CDLI's ATF reads '[...] ab eme-gi7 x x' ('Sumerian'). Attinger (note 33) gives eme-uri ('Akkadian') "in E +" — i.e. on this very manuscript — following C. Jay Crisostomo (PhD diss., UC Berkeley 2014, p. 104 n. 322), noting the photo is "de lecture difficile", and states that eme-gi7 instead of eme-uri "ne me semble être attesté sûrement dans aucun texte". Translation of the line differs accordingly: Attinger: "The one in charge of Sumerian said: 'Akkadian was spoken!', and he beat me." With CDLI's reading the word would be 'Sumerian' (sense then unclear). I have not collated the photo (P268882.jpg). Our choice: give both, follow Attinger/Crisostomo for the sense (Medium-low confidence in either). This matters: it is a well-known line about pupils being punished for speaking Akkadian in a Sumerian school.

Line-level notes:
- 41 'šu-zu nu-sa6-sa6-e' 'your hand is not good' (sa6 'to be good'; Attinger "Ta main est épouvantable"). Medium-high.
- 42 'gu2 bi2-in-du11' is this tablet's wording; I could not match it securely to Attinger's rendering ("Je pris en haine l'art du scribe", note 34 "ou 'je négligeai'"); the reading of the end of the line is discussed in his note 35. Low.
- 43 'um-mi-a bi-ni nu-mu-e-da-[...]': CDLI's 'bi-ni' is unexplained (perhaps a misreading of -ŋu10 or a variant) [not verified]. Attinger (note 36) changed his translation to first person ("Had the teacher not let me down?") because two unpublished duplicates have um-mi-a-ŋu10, while most manuscripts have nu-mu-e-da-. Low-medium.
- 45-46: the LIL KA KA-ga2 sequence on this tablet is unread by CDLI (signs given in capitals); I do not translate it. Attinger's 45-46 rendering is conjectural by his own statement (note 38).
- 47 'niĝ2-ba-ni šum2-ma-ab': Attinger (note 40) weighs "Give him his gift!" against "Give me his gift (for him)!" (Volk 2015:105); šum2-ma-ab normally means 'give me!'. a-[ra2] restored from Attinger's 'tables de multiplications' (note 41: in school dialogues a-ra2 normally = 'multiplication (table)').
- 50 'ĝa2-e hu-un-šid-[...]': 'I want to recite/count' (hu- precative/cohortative + šid 'to count, recite'). Medium-high.
- 51 'inim-ma i3-x-[...]': Attinger (note 44) discusses enim-ma ge4 'to respond to the words(?)'; his translation 'his father took the matter in hand'. Medium-low.

Date: Old Babylonian school copy, no date formula (CDLI period only).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC/ePSD2 has no lemmatized text of this tablet (epsd2/literary/Q000754 not available as HTML, 2026-12-14); lemmas checked against Attinger's translation and notes instead. C: no numbers. D: no date formula. E/F: n/a. G: major disagreement recorded (eme-gi7 vs eme-uri in line 40, on this manuscript). H: broken and unread lines marked; nothing imported from Attinger's French is presented as this tablet's text (marked "A:"). Change from first draft: initially I translated line 40 as 'Sumerian' following CDLI; Attinger's note 33 shows the reading is disputed on this tablet, so both are now given.


## P128559 — RTC 406
- CDLI: https://cdli.earth/artifacts/128559
- One-line description: Ur III Girsu account for five men of the dumu-dab5-ba workers (captain Aga-sag-keš): for each, an amount in gur with an a2 rate of 1 barig 3 ban per gur and the resulting barley (exactly 30 %); total 339 gur → 101 gur 3 barig 3 ban of barley; field Aballa; month 2 (day 8 / day 11).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: AO 02513 (Louvre Museum, Paris, France)
- Dimensions: not given by CDLI
- Date (CDLI): 00.00.02.08, 00.00.02.11 (no year)
- Publications: RTC 406 (primary); DAS 253 (history); RA 3, p. 132 no. 6 (first six lines; citation)
- Images: /workspace/sumerian-tablets/batch5/P128559/P128559.jpg, /workspace/sumerian-tablets/batch5/P128559/P128559_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214)
- **Category: Agriculture; Labor & Personnel; Accounts & Balances**
- **Confidence: High for numbers (all arithmetic exact); Low-medium for what the a2 rate pays for**

### Plain English
```
Five men are each charged a hire of 1 barig 3 ban on an amount in gur, and the barley that results is exactly 30 percent. Lu-Lisi has 94 gur and 28 gur 1 barig. Ur-niĝ has 80 gur and 24 gur. Ur-Baba has 64 gur and 19 gur 1 barig. Baddari has 57 gur and 17 gur 3 ban. Bulala has 44 gur and 13 gur 1 barig. The total is 339 gur and 101 gur 3 barig 3 ban of barley, at the household of Ur-mes the temple administrator. They are dumu-dab workers, and the captain is Aga-sag-keš. It is the 8th day, or 8 days, and 11 days of month Gudrabimumu, the second month at Girsu, had passed. The field is Aballa.
```

### Transliteration (CDLI ATF)
```
&P128559 = RTC 406 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 3(u) 4(disz) gur a2 1(barig) 3(ban2)-ta 
2. sze-bi 2(u) 8(asz) 1(barig) gur DISZ 
3. lu2-{d}li9-si4 
4. 1(gesz2) 2(u) gur a2 1(barig) 3(ban2)-ta 
5. sze-bi 2(u) 4(asz) gur DISZ 
6. ur-nig2 
7. 1(gesz2) 4(disz) gur a2 1(barig) 3(ban2)-ta 
8. sze-bi 1(u) 9(asz) 1(barig) gur 
9. ur-{d}ba-ba6 
10. 5(u) 7(disz) gur a2 1(barig) 3(ban2)-ta 
11. sze-bi 1(u) 7(asz) 3(ban2) gur 
12. ba-ad-da-ri2 
13. 4(u) 4(disz) gur a2 1(barig) 3(ban2)-ta 
@reverse 
1. sze-bi 1(u) 3(asz) 1(barig) gur DISZ 
2. bu3-la-la 
3. 5(gesz2) 3(u) 9(disz) gur a2 1(barig) 3(ban2) sze-bi 1(gesz2) 4(u) 1(asz) 3(barig) 3(ban2) gur 
4. ki ur-mes szabra 
5. dumu dab5-ba-me 
6. nu-banda3 aga-sag-kesz2 
$ 1 line blank 
7. u4 8(disz)-kam 
8. iti gu4-ra2-bi2-mu2-mu2 u4 1(u) 1(disz) ba-zal 
9. a-sza3 a-ba-al-la 
```

### Tentative translation
```
Obv. 1. 94 gur, (at) a2 ('labor/hire') of 1 barig 3 ban each:
2. its barley: 28 gur 1 barig (DIŠ);
3. Lu-Lisi.
4. 80 gur, a2 1 barig 3 ban each:
5. its barley: 24 gur (DIŠ);
6. Ur-niĝ.
7. 64 gur, a2 1 barig 3 ban each:
8. its barley: 19 gur 1 barig;
9. Ur-Baba.
10. 57 gur, a2 1 barig 3 ban each:
11. its barley: 17 gur 3 ban;
12. Baddari.
13. 44 gur, a2 1 barig 3 ban each:
Rev. 1. its barley: 13 gur 1 barig (DIŠ);
2. Bulala.
3. (Total:) 339 gur, a2 1 barig 3 ban (each): its barley 101 gur 3 barig 3 ban,
4. at (the household of) Ur-mes, the temple administrator (šabra).
5. They are dumu-dab5-ba workers;
6. captain (nu-banda3): Aga-sag-keš.
7. 8th day (or: 8 days);
8. month Gudrabimumu (Girsu month 2), 11 days having passed.
9. Field Aballa.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P128559/html, fetched 2026-12-14, curl -k; refs/oracc_P128559.html): gur 'unit of capacity', a 'arm' (a2; in accounts 'labor, wage, hire'), še 'barley' (še-bi 'its barley'), ki 'place', šabra 'chief administrator of a temple or other household', dumudaba 'a type of worker' (dumu-dab5-ba-me), nubanda 'overseer, captain', ud 'day', itud 'month', Gudrabimumu (MN), zal 'to pass (time)' (ba-zal), ašag 'field'. Persons: Lu-Lisi, Ur-niĝ, Ur-Baba, Baddari, Bulala, Ur-mes, Aga-sag-keš; ORACC lemmatizes a-ba-al-la as a PN, so 'a-ša3 a-ba-al-la' is 'field of Aballa' or a field named Aballa (Medium).

Metrology (metrology.md, Ur III capacity): 1 gur = 5 barig = 300 sila (≈ 300 l); 1 barig = 6 ban2 = 60 sila (≈ 60 l); 1 ban2 = 10 sila (≈ 10 l). Rate a2 1(barig) 3(ban2) = 60 + 30 = 90 sila per gur = 30 %.

Place values: 1(geš2) 3(u) 4(diš) = 60 + 30 + 4 = 94; 1(geš2) 2(u) = 80; 1(geš2) 4(diš) = 64; 5(u) 7(diš) = 57; 4(u) 4(diš) = 44; 5(geš2) 3(u) 9(diš) = 300 + 30 + 9 = 339; 1(geš2) 4(u) 1(aš) = 101; 2(u) 8(aš) = 28 (aš used for gur counts of barley).

Arithmetic (High; my check): 94 × 90 sila = 8,460 sila = 28 gur 60 sila = 28 gur 1 barig ✓; 80 × 90 = 24 gur ✓; 64 × 90 = 19 gur 60 sila = 19 gur 1 barig ✓; 57 × 90 = 17 gur 30 sila = 17 gur 3 ban ✓; 44 × 90 = 13 gur 60 sila = 13 gur 1 barig ✓. Totals: 94 + 80 + 64 + 57 + 44 = 339 ✓; barley 30,510 sila = 101 gur 210 sila = 101 gur 3 barig 3 ban ✓. Every figure on the tablet is exact.

What is counted (Low-medium): the tablet does not say what the 'N gur' are. The structure 'N gur a2 X-ta, še-bi Y' says that for each gur a 'labor/hire' amount of 90 sila is due, and še-bi is the resulting barley. Possibilities: (a) barley harvested or threshed by each man's team, with 30 % as the harvesters' wage or the portion owed; (b) a hire or rent rate. I found no parallel this session to decide [not verified]; RTC 406 and DAS 253 were not consulted. The trailing DIŠ after 'gur' on obv. 2, 5 and rev. 1 is left unexplained by CDLI (it is not needed for the arithmetic; perhaps a check mark) [not verified].

Date: no year. Month gu4-ra2-bi2-mu2-mu2 (ORACC MN Gudrabimumu) = Girsu month 2 per the CDLI date field (…02…); the wiki's Girsu Ur III section was empty when last checked (sources.md), so the number is [not verified from a month table]. Rev. 7-8 'u4 8(diš)-kam / iti … u4 1(u) 1(diš) ba-zal' gives two day counts; CDLI records both (accounting period 02.08 to 02.11). Whether 'u4 8-kam' means '8th day' or a span of 8 days is unclear (Medium-low).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: every number's place value checked. D: no year; month from CDLI field. E: Ur III capacity with ≈ litres. F: all five lines and both totals recomputed — exact. G: no disagreement found (none sought beyond ORACC). H: purpose of the a2 rate and the DIŠ marks marked [not verified]. Change from first draft: I first called it a 'harvest account'; the tablet never says harvest, so the description now states only what is written.


## P227474 — RIME 3/2.01.03.16, ex. 06
- CDLI: https://cdli.earth/artifacts/227474
- One-line description: Ur III royal building/dedication inscription on a stone door socket: Amar-Suen built the holy ĝipar (residence of the en-priestess) of Nanna in Karzida, where none had ever been built, and installed his beloved en-priestess there.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Uruk (mod. Warka) (excavation no. W 17715)
- Genre: Official or display (royal; witness of a votive inscription)
- Object: door socket
- Museum no.: IM 046207 (National Museum of Iraq, Baghdad)
- Dimensions: 370.0 x 385.0 mm (H x W, as given by CDLI)
- Date (CDLI): Amar-Suen.00.00.00
- Publications: RIME 3/2, 01.03.16 ex. 06 (primary); AUWE 6, Taf. 3 no. 26 (history)
- Images: /workspace/sumerian-tablets/batch5/P227474/P227474.jpg
- Selected by: royal/votive pool draw (seed 20261215)
- **Category: Royal Inscriptions; Building & Dedication**
- **Confidence: High**

### Plain English
```
For Nanna of Karzida, his beloved lord, Amar-Suen, whose name Enlil chose in Nippur, built the holy residence of the priestess in Karzida, where none had been built and no priestess had lived. He brought his beloved priestess into it. For his own life he dedicated it, so that Nanna would lengthen his days.
```

### Transliteration (CDLI ATF)
```
&P227474 = RIME 3/2.01.03.16, ex. 06
#atf: lang sux
@object door socket
@surface a
1. {d}nanna
2. kar-zi-da
3. lugal ki-ag2-ga2-ni-ir
4. {d}amar-{d}suen
5. {d}en-lil2-le
6. nibru{ki}-a
7. mu pa3-da
8. sag-us2
9. e2 {d}en-lil2-ka
10. dingir zi
11. {d}utu kalam-ma-na
12. lugal kal-ga
13. lugal uri5{ki}-ma
14. lugal an-ub-da limmu2-ba
15. kar-zi-da-a
16. u4 ul-li2-a-ta
17. ge6-par4-bi nu-du3-am3
18. en nu-un-ti-la-am3
19. {d}amar-{d}suen
20. ki-ag2 {d}nanna-ke4
21. ge6-par4 ku3-ga-ni
22. mu-na-du3
23. en ki-ag2-ga2-ni
24. mu-na-ni-kux(KWU636)?
25. {d}amar-{d}suen-ke4
26. u4 im-da-ab-su3-re6
27. nam-ti-la-ni-sze3
28. a mu-na-ru
```

### Tentative translation
```
1. For Nanna
2. of Karzida,
3. his beloved lord (lugal),
4. Amar-Suen,
5-7. whose name was chosen (mu pa3-da) by Enlil in Nippur,
8-9. the constant supporter (saĝ-us2) of the temple of Enlil,
10. the true god,
11. the Utu (sun-god) of his land,
12. the mighty king,
13. king of Ur,
14. king of the four quarters (of the world) —
15. in Karzida,
16. where since distant days
17. its ĝipar had not been built
18. and no en-priest(ess) had lived,
19. Amar-Suen,
20. beloved of Nanna,
21. built his holy ĝipar
22. for him,
23. and made his beloved en-priestess
24. enter it for him.
25-26. Amar-Suen, (so that) he (Nanna) will lengthen the days with him (u4 im-da-ab-su3-re6),
27. for his (own) life
28. dedicated (it) to him.
```

### Notes / uncertain words
Composite and lemmatization: ETCSRI Amar-Suena 16 (Q000989, RIME 3/2.01.03.16 composite; oracc.museum.upenn.edu/etcsri/Q000989/html, fetched 2026-12-14 with curl -k; refs/oracc_Q000989.html). Its morphological analysis is followed: Karzida.ak (genitive, l. 2); lugal ki aŋ2-ani-ra (dative 'for his beloved lord', l. 3); Enlil.e (ergative) … mu pad3-a 'name found/chosen' (ll. 5-7); saŋ-us2 '(to be) constant, regular' (l. 8); ŋipar.bi nu-du3-am 'its ĝipar was not built' (l. 17); en nu-n-til3-a-am 'no en lived (there)' (l. 18); mu-nn-a-ni-n-kur9 'he made (her) enter it for him' (l. 24); i-m-b-da-b-sud-e 'he will make (the days) long with it' (l. 26); nam-til3-ani-še3 'for his life' (l. 27); a … mu-nn-a-n-ru 'he dedicated (it) to him' (l. 28). ETCSRI's English (one paragraph): "In Karzida, where since the beginning of time there never had been a ĝipar built and no en priestess had dwelt, Amar-Suena … built his holy ĝipar for Nanna of Karzida, his beloved master, (and) made his beloved en priestess enter it. In so doing Amar-Suena will lengthen the days (of his life). He dedicated it for his well-being to him." My line-by-line rendering agrees in substance.

Variants of this exemplar against the ETCSRI composite (my comparison): l. 14 'limmu2-ba' (composite 'limmu2-ba-ke4', with the ergative -ke4 that marks the whole epithet chain as agent) — omitted here; l. 24 CDLI 'mu-na-ni-kux(KWU636)?' with a query, composite 'mu-na-ni-kur9' — CDLI's sign is a non-standard code (KWU636) and is uncertain on this exemplar [not verified on the photo]; ll. 2, 15 'kar-zi-da' (composite normalizes kar-zid-da), l. 12 'kal-ga', l. 13 'uri5' (composite kalag-ga, urim5) — transliteration conventions only, no difference in sense.

Lines 25-26: 'u4 im-da-ab-su3-re6' is literally 'he will make the day(s) long with it'; who lengthens whose days is not explicit. ETCSRI: 'Amar-Suena will lengthen the days (of his life)'. I keep it close to the Sumerian (Medium for the exact nuance).

History: the inscription commemorates the event that names Amar-Suen's 9th year, 'mu en-{d}nanna-{d}amar-{d}suen-ki-ag2-ra en-{d}nanna ga-eš{ki}/kar-zi-da{ki}-ka … ba-hun' ('En-Nanna-Amar-Suen-kiagra was installed as en of Nanna of Karzida'; CDLI wiki amar-suen_year-names, 9c). The short form 'mu en kar-zi-da{ki} ba-<hun>' occurs in batch-5 P130388 obv. 5'. Linking the inscription to that year is my inference from the shared event [not verified in RIME]. Karzida is the quay-sanctuary of Nanna at Ga'eš near Ur (ORACC SN Karzida; the year name equates ga-eš and kar-zi-da); this exemplar was excavated at Uruk (W 17715, AUWE 6), so the stone was found away from Karzida — why is [not verified] (RIME 3/2 and AUWE 6 not consulted). The claim 'since distant days no ĝipar had been built' is royal rhetoric; the wiki's 9c wording itself contains 'a-ra2 3(diš)-kam ba-hun' ('was installed for the third time'), which sits awkwardly with the inscription's 'no en had ever lived there'; I did not reconcile this (perhaps 'third' counts Amar-Suen's en-installations, or the en's own installations) [not verified].

Dimensions: CDLI lists only height and width (370 × 385 mm), consistent with a stone door socket.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: every word checked against the ETCSRI lemmatization and morphology. C: no numbers (except limmu2 'four' in a fixed title). D: no date formula; related year name quoted from the wiki, link marked as inference. E/F: n/a. G: no scholarly disagreement found; exemplar variants listed. H: kux(KWU636)? and the find-spot question marked [not verified]. Ll. 25-26 kept close to the Sumerian, with ETCSRI's freer English quoted for comparison; no other changes.


## P356703 — CDLI Literary 000782, ex. 036 (Instructions of Šuruppag)
- CDLI: https://cdli.earth/artifacts/356703
- One-line description: Old Babylonian Nippur fragment of the Instructions of Šuruppag, lines 163-179: the foreign slave who has no family or city, 'do not travel alone', 'fate is a wet riverbank', 'the elder brother is like a father, the elder sister like a mother', 'do not work with your eyes only'.
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar) (excavation no. 3N-T0460)
- Genre: Literary (ETCSL 5.06.01 Instructions of Shuruppak, witness)
- Museum no.: OIM A30246 (Institute for the Study of Ancient Cultures, West Asia & North Africa Museum, Chicago, Illinois, USA)
- Dimensions: not given by CDLI
- Date (CDLI): none
- Publications: Alster, Shuruppak, 027, pl. XIII-XIV (history)
- CDLI comment: "Etcsl 5.6.1 suggests quasi-join with 3N-T0543"
- Images: /workspace/sumerian-tablets/batch5/P356703/P356703.jpg
- Selected by: literary pool draw (seed 20261216)
- **Category: Literary; Wisdom & Proverbs**
- Parallel source: ETCSL composition 5.6.1, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.5.6.1

- **Confidence: Medium-high (passage securely identified with ETCSL; several line ends broken)**

### Plain English
```
This fragment of the Instructions of Šuruppag is broken at the line ends. It says the foreign slave has no city and does not want to go there. A son should not travel alone. One should not pile mountain upon mountain. Fate is a wet riverbank that makes a man's foot slip. The elder brother is a father and the elder sister a mother, so listen to the brother and treat the sister as a mother. Do not work with the eyes alone, and the mouth alone will not multiply anything. The idler perhaps brings the house down. Need for food, perhaps, makes a man go up to the mountains. Restored words come from the longer text.
```

### Transliteration (CDLI ATF)
```
&P356703 = CDLI Literary 000782, ex. 036
#atf: lang sux 
@tablet 
@obverse 
$ beginning broken 
1'. [...]-tuku# ere-a-ni-sze3# [...] 
>>Q000782 163 
2'. la-ba-e-da-hi-li la#-[...] 
>>Q000782 164 
3'. [x] dumu#-mu di {d}utu-[...] 
>>Q000782 165 
4'. dili-du3-zu-ne kaskal na-[...] 
>>Q000782 166 
5'. lu2-zu-a-zu sag-szu-U4-ba x-[...] 
>>Q000782 167 
6'. mu mu-a se3-ga sag-du lu2-[...] 
>>Q000782 168 
7'. kur-ra kur na-an-na-dub-be2 
>>Q000782 169 
8'. nam-tar pesz10 dur5-ra-am3 
>>Q000782 170 
9'. lu2-da giri3-ni im-ma-da-an-ze2-[er] 
>>Q000782 171 
@reverse 
1. szesz-gal a-a na-nam nin9 gal ama na-[x] 
>>Q000782 172 
2. szesz-gal-zu-ur2 gizzal he2-em-[...] 
>>Q000782 173 
3. nin9 gal ama-zu-gim szu he2-en-NE-[x] 
>>Q000782 174 
4. za-e igi-zu-ta kin na-an-ak-[x] 
>>Q000782 175 
5. ka-zu-ta nig2-nam nu-lu#-lu#-[x] 
>>Q000782 176 
6. ga2-la dag#-ge e2 dur2-[...] 
>>Q000782 177 
7. [...] lu2 kur-ra bi2-in#-[...] 
>>Q000782 178 
8. [...]-e lu2 [...] 
>>Q000782 179 
$ rest broken 
```

### Tentative translation
Line numbers in parentheses are ETCSL 5.6.1 lines (CDLI's alignment to Q000782). Restorations in [ ] come from the ETCSL composite and are marked as such.
```
Obv.
1'. (163) [He (the foreign slave) does not] have [a city]; to his city [he does not want to go].
2'. (164) He will not be ... (hi-li) with you, he will not [be haughty with you].
3'. (165) [x] My son, ... (to where) the sun [rises]
4'. (166) you should [not] travel on a journey alone.
5'. (167) Your acquaintance ... (sag-šu-U4-ba; obscure) x [...].
6'. (168) A name placed upon a name, a head (saĝ-du) ... a man [...];
7'. (169) you should not pile up mountain upon mountain.
8'. (170) Fate is a wet riverbank:
9'. (171) it makes a man's foot slip.
Rev.
1. (172) The elder brother is indeed a father; the elder sister is indeed a mother.
2. (173) Listen (ĝizzal …) to your elder brother;
3. (174) be ... (šu he2-en-NE-[x]) to your elder sister as to your mother.
4. (175) You should not do work with your eyes (alone);
5. (176) with your mouth (alone) you will not multiply anything.
6. (177) The idler (ĝa2-la dag-ge) [brings] the house down [to its foundations](?).
7. (178) [Need for food(?)] makes a man go up to the mountains [...].
8. (179/180?) [...] ... a man [...]
(rest broken)
```

### Notes / uncertain words
Parallel: ETCSL c.5.6.1 composite and t.5.6.1 translation (etcsl.orinst.ox.ac.uk, fetched 2026-12-14; refs/etcsl_c.5.6.1.txt, refs/etcsl_t.5.6.1.txt). ETCSL English for the block: "He will not ...... with you, he will not be presumptuous with you. My son, you should not travel alone eastwards. Your acquaintance should not ....... A name placed on another one ......; you should not pile up a mountain on another one. Fate is a wet bank; it can make one slip. The elder brother is indeed like a father; the elder sister is indeed like a mother. Listen therefore to your elder brother, and you should be obedient to your elder sister as if she were your mother. You should not work using only your eyes; you will not multiply your possessions using only your mouth. The negligent one ruins (?) his family. The need for food makes some people ascend the mountains …". I translate this tablet's wording; nothing from ETCSL's English is used where this tablet differs or is broken, except as marked.

Variants of this manuscript against the ETCSL composite (my comparison; Medium):
- 163 'ere-a-ni-še3' for composite 'iri-ni-še3' (same URU sign; CDLI transliterates ere, with an extra -a-).
- 164 'la-ba-e-da-hi-li' (composite 'la-ba-e-da-hi-li-e'): meaning of hi-li here is left open by ETCSL ("......"); hi-li usually 'attractiveness, luxuriance' — unclear in this verb form (Low).
- 165 'di {d}utu-[...]' where the composite has 'ki {d}utu e3-a-še3' ('to where the sun rises' = eastwards). DI for KI may be a CDLI misreading or a scribal error [not verified on the photo].
- 166 'dili-du3-zu-ne' (composite 'dili-zu-ne') 'when you are alone'; same sense.
- 167 'sag-šu-U4-ba': ETCSL leaves the line untranslated ("......"); obscure (Low).
- 168 'se3-ga' = composite 'sig10-ga' 'placed' (same sign SIG10/SE3; reading convention).
- 174 'šu he2-en-NE-[x]' where the composite has 'gu2 he2-em-ši-ĝal2' ('be obedient', lit. 'have the neck toward'): a different expression on this tablet, sign NE unread by CDLI. I do not translate the verb (Low).
- 177 'ĝa2-la dag-ge e2 dur2-[...]': ĝa2-la dag 'to stop (working), be idle' (ETCSL 'the negligent one'); 'e2 dur2-bi-še3 mu-un-ĝen' in the composite, literally 'brings the house to its rump/foundation' — my literal rendering, ETCSL 'ruins (?) his family'. Medium-low.
- 179: CDLI aligns '[...]-e lu2 [...]' with 179 (composite 'lu2-lul-la lu2 bar-ra bi2-in-tum2-mu'); the surviving '-e lu2' fits 180 ('ninda-e lu2 kur-ta …') better. Low; alternative noted.

Proverbial content: 170-171 'nam-tar peš10 dur5-ra-am3 / lu2-da ĝiri3-ni im-ma-da-an-ze2-er' (ETCSL 'Fate is a wet bank; it can make one slip') — lemmas peš10 'bank', dur5 'to be wet', ĝiri3 'foot', ze2-er 'to tear out / slip' as in the ETCSL lemma pop-ups (refs). High for this pair.

Edition: B. Alster, *Wisdom of Ancient Sumer* (2005) / *The Instructions of Šuruppak* (1974) — CDLI cites "Alster, Shuruppak, 027, pl. XIII-XIV"; not consulted. CDLI notes a possible quasi-join with 3N-T0543 (per ETCSL) [not verified].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from ETCSL's composite glosses (ORACC has no lemmatized text of this exemplar); C-F: no numbers, date or metrology. G: manuscript variants against ETCSL listed; no published disagreement found. H: obscure lines (164, 167, 174 verb) left untranslated or marked Low. Change from first draft: line 179 alignment questioned (fits 180 better); ETCSL's "eastwards" not imported into 165 because this tablet has DI, not KI.


## P264962 — RIME 1.14.20.01, ex. 39 (Lugal-zage-si 1, vase fragment)
- CDLI: https://cdli.earth/artifacts/264962
- One-line description: ED IIIb Nippur stone-vase fragment, exemplar 39 of Lugal-zage-si's great vase inscription; only "kingship of the Land, (which Enlil) gave to him" survives.
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Official or display (royal inscription, witness)
- Object: vase
- Museum no.: CBS 09638 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Lugalzagesi.00.00.00
- Publications: RIME 1, 14.20.01 ex. 39 (primary); FAOS 5/2, Lugalzagesi 1, A, CBS 09638 (history)
- Images: /workspace/sumerian-tablets/batch5/P264962/P264962.jpg
- Selected by: plain random draw (seed 20261214, extension beyond the first 6; see note at the top)
- **Category: Royal Inscriptions**
- **Confidence: High for the 3 legible lines (identified with the composite); nothing else readable**

### Plain English
```
Only a few words survive on this vase fragment: the kingship of the Land, which Enlil had given to him. The rest is broken, and the other column has only traces.
```

### Transliteration (CDLI ATF)
```
&P264962 = RIME 1.14.20.01, ex. 39 
#atf: lang sux 
@object vase 
@surface a 
@column 1 
$ beginning broken 
1'. nam-lugal 
>>Q001379 039 
2'. kalam-ma 
>>Q001379 040 
3'. [x]-na#-szum2#-ma#-a# 
>>Q001379 041 
$ rest broken 
@column 2 
$ beginning broken 
1'. x [...] 
>>Q001379 n 
2'. x [...] 
>>Q001379 n 
$ rest broken 
```

### Tentative translation
```
Col. i (beginning broken)
1'. (39) the kingship
2'. (40) of the Land
3'. (41) [(when Enlil)] had given to him,
(rest broken)
Col. ii (beginning broken)
1'-2'. x [...] (unidentified traces)
(rest broken)
```

### Notes / uncertain words
Composite and analysis: ETCSRI Lugal-zage-si 1 (Q001379, RIME 1.14.20.01 composite; oracc.museum.upenn.edu/etcsri/Q001379/html, fetched 2026-12-14, curl -k; refs/oracc_Q001379.html). Composite i 36-41: 'u4 {d}en-lil2 / lugal kur-kur-ra-ke4 / lugal-zag-ge-si / nam-lugal / kalam-ma / e-na-šum2-ma-a' — 'when Enlil, king of all lands, gave to Lugal-zage-si the kingship of the Land'. ETCSRI analyses e-na-šum2-ma-a as i-nn-a-n-šum-ø-SUB-'a (finite, 3sg dative 'to him', 3sg agent, subordinate + locative = 'when …') and glosses namlugal 'kingship', kalam 'the Land (of Sumer)', šum 'give'. The ATF '[x]-na#-šum2#-ma#-a#' (signs damaged) matches 'e-na-šum2-ma-a'. ETCSRI's English for the whole opening clause: "When to Lugal-zage-si, king of Uruk, king of the Land, … Enlil, the king of all lands, gave the rule over the Land, made the Land obedient to him, placed all the lands at his feet …".

The identification rests on three short, common words (nam-lugal kalam-ma … šum2); they occur in this order in the composite, and CDLI/RIME assign the piece to ex. 39 of this text; I accept that (Medium-high), though such a sequence could occur in other inscriptions [not checked against other texts].

Context: Lugal-zage-si, ruler of Umma who became king of Uruk and claimed rule 'from the Lower Sea … to the Upper Sea', dedicated many stone vases to Enlil at Nippur inscribed with this long text (CDLI's exemplar number 39 implies at least that many). He was defeated by Sargon of Akkad. Absolute date: end of ED IIIb, conventionally 24th century BC (MC) — exact years differ between chronologies and are [not verified] in our library (scholarship-review.md §5 covers Ur III only).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: words checked against the ETCSRI lemmatization. C-F: n/a. G: none. H: identification certainty and absolute date marked. No changes after the self-check (the exemplar count is stated only as implied by CDLI's 'ex. 39').


## P120545 — MVN 21, 308
- CDLI: https://cdli.earth/artifacts/120545
- One-line description: Ur III Umma sealed receipt: 2 gur 2 barig of barley (royal measure) as hire of a rented boat, issued from the mill via the granary supervisor; seal of Lugal-ebansa the scribe; via Lallumma (Amar-Suen 7, month 9).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: Erm 07607 (State Hermitage Museum, St. Petersburg, Russian Federation)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.07.09.00
- Publications: MVN 21, 308 (primary)
- Images: /workspace/sumerian-tablets/batch5/P120545/P120545.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Receipts & Transactions; Transport (boats)**
- **Confidence: High**

### Plain English
```
Two gur 2 barig of barley, royal measure, the hire of a rented boat, came from the mill and the granary supervisor, under the sealed document of Lugal-ebansa, via Lallumma. The month is Lisi, the ninth month at Umma. The year is the one in which Huhnuri was destroyed, the 7th year of King Amar-Suen. The seal names Lugal-ebansa, scribe, son of Ur-Ištaran.
```

### Transliteration (CDLI ATF)
```
&P120545 = MVN 21, 308 
#atf: lang sux 
@tablet 
@obverse 
1. 2(asz) 2(barig) sze lugal 
2. a2 ma2 hun-ga2 
3. e2-kikken-ta 
4. ki ka-guru7-ta 
5. kiszib3 lugal-e-ba-an-sa6 
@reverse 
1. giri3 lal3-lum-ma 
$ seal impression 
2. iti {d}li9-si4 
3. mu hu-hu-nu-[ri]{ki} ba-hul 
@seal 1 
1. lugal-e-ba-an-sa6 
2. dub-sar 
3. dumu ur-{d}isztaran 
```

### Tentative translation
```
Obv. 1. 2 gur 2 barig of barley, royal (measure) (še lugal),
2. hire (a2) of a rented boat (ma2 hun-ĝa2),
3. from the mill (e2-kikken),
4. from the granary supervisor (ka-guru7);
5. sealed document of Lugal-ebansa.
Rev. 1. Via (ĝiri3) Lallumma.
(seal impression)
2. Month: Lisi (Umma month 9).
3. Year: "Huhnu[ri] was destroyed" (= Amar-Suen 7).
Seal 1. Lugal-ebansa,
2. scribe,
3. son of Ur-Ištaran.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P120545/html, fetched 2026-12-14, curl -k; refs/oracc_P120545.html): še 'barley', lugal 'king' (še lugal = barley by the royal measure), a 'rent' (a2; ORACC gives the sense 'rent' here), ma 'boat', huŋ 'to hire, rent' (hun-ĝa2 'hired'), ekinkin 'mill' (e2-kikken), kaguruk 'granary supervisor' (ka-guru7), kišib 'sealed document', ŋiri 'via', dubsar 'scribe', Lisin (MN), Huhnuri (SN), hulu 'to destroy' (ba-hul). Persons: Lugal-ebansa, Lallumma, Ur-Ištaran.

Metrology (metrology.md, Ur III capacity): 1 gur = 5 barig = 300 sila (≈ 300 l); 2(aš) 2(barig) = 2 gur + 2 barig = 600 + 120 = 720 sila ≈ 720 l of barley. Place value: aš counts gur, barig a sub-unit. No total to check.

Line 3-4 'e2-kikken-ta / ki ka-guru7-ta': two ablatives — 'from (the stores of) the mill, from the granary supervisor'; ORACC lemmatizes ka-guru7 as the title (not a name). The barley was paid out as the boat's hire (Medium-high for the sense 'paid for hiring a boat'; the boat's purpose and capacity are not stated).

Year: tablet 'mu hu-hu-nu-[ri]{ki} ba-hul' = short form of Amar-Suen 7 (7b: 'Amar-Suen, the king, destroyed Bitum-rabium, Iabru, their territories and Huhnuri'; CDLI wiki amar-suen_year-names, fetched 2026-12-14); CDLI date field agrees. Spelling here hu-hu-nu-ri (wiki hu-uh2-nu-ri). AS 7 ≈ 2038 BC (MC; Sallaberger & Schrakamp 2015: Amar-Suen 2044-2036). Month {d}li9-si4 = Umma month 9: the wiki ur_iii_calendars lists the Umma months in calendar order (… šu-numun, min-eš3 / ezem-Amar-Suen, e2-iti-6, {d}li9-si4 …), with Lisi ninth (High).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: place values checked. D: year from the tablet's own wording, wiki-checked; spelling variant noted; MC added; month number from the wiki's ordered Umma list. E: ≈ litres given. F: no total. G: none. H: purpose of the boat hire left open. No changes after self-check.


## P250847 — CUSAS 35, 042
- CDLI: https://cdli.earth/artifacts/250847
- One-line description: ED IIIb / Early Sargonic Adab tag-like note: bread and 9 pots for the boat(?) of silver and lapis lazuli, (at) the house of the gudu-priest; month (or day) Šu-gar.
- Period: ED IIIb (ca. 2500-2340 BC); CDLI period comment: "Early Dynastic / Early Sargonic"
- Provenience: Adab (mod. Bismaya)
- Genre: Administrative
- Museum no.: MS 2181/07 (Schøyen Collection, Oslo, Norway)
- Dimensions: 21.0 x 24.0 mm (H x W)
- Date (CDLI): none
- Publications: CUSAS 35, 42 (primary)
- Images: /workspace/sumerian-tablets/batch5/P250847/P250847.jpg, /workspace/sumerian-tablets/batch5/P250847/P250847_d.jpg  (_d = detail photo)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Offerings & Cult; Food & Provisions**
- **Confidence: Medium (very short; two readings disputed between CDLI and ORACC)**

### Plain English
```
Bread and 9 pots, for a boat of silver and lapis lazuli, that boat reading uncertain, are noted at the house of the gudu priest. The date is Šu-gar, which may be a month or a day. The back is blank.
```

### Transliteration (CDLI ATF)
```
&P250847 = CUSAS 35, 042 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. ($ blank space $) ninda 
2. 1(u@c) la2 1(asz@c) dug 
3. ma2 ku3 za:gin3 
@column 2 
1. e2 gudux(AH) 
2. iti szu-gar 
$ blank space 
@reverse 
$ blank space 
```

### Tentative translation
```
Obv. i
1. (blank space) bread (ninda),
2. 10 less 1 (= 9) pots (dug),
3. (for) the boat(?) of silver (and) lapis lazuli (ma2 ku3 za-gin3);
Obv. ii
1. house of the gudu-priest (e2 gudu4).
2. Month (CDLI iti) / day (ORACC u4) Šu-gar.
(reverse blank)
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 ED IIIb lemmatization (oracc.museum.upenn.edu/epsd2/admin/ed3b/P250847/html, fetched 2026-12-14, curl -k; refs/oracc_P250847.html): ninda 'bread', lal 'less (minus sign)', dug '(clay) pot', ma 'boat', kug 'metal, silver', zagin 'lapis lazuli', e 'house', gudug 'a priest', Šuŋargal (MN, for šu-gar).

Numbers: 1(u@c) la2 1(aš@c) = 10 − 1 = 9 (curved ED numerals; la2 subtraction). Bread has no number (the space before 'ninda' is blank on the tablet, so the quantity may never have been written — CDLI marks a blank space) (Medium).

**Scholarly disagreement (readings, CDLI vs ORACC):**
- obv. i 3: CDLI 'ma2 ku3 za:gin3' (certain); ORACC '⸢ma2?⸣ ku3 za-gin3' (damaged, queried). If ma2 is right, 'boat of silver and lapis' is most likely a cult object (a precious processional or votive boat of a deity); if not, the line may describe only precious materials. [not verified; CUSAS 35 not consulted] (Low-medium for 'boat').
- obv. ii 1: CDLI writes the priest-sign as gudux(AH); ORACC as gudux(HI×NUN). Both mean the gudu4 (gudug) priest; the difference is in how the sign is analysed graphically, not in meaning.
- obv. ii 2: CDLI 'iti šu-gar' (month), ORACC 'u4 šu-gar' (day/time). ORACC still lemmatizes šu-gar as a month name. Our choice: show both; the sense 'in (the month/at the time of) Šu-gar' is the same either way.

Context: Adab tablets of the Schøyen Collection published in CUSAS 35 (Early Dynastic / Early Sargonic administrative texts from Adab); the text is a short delivery note. The month Šu-gar (Šuŋargal) is an ED Adab month name per ORACC's MN lemma; its place in the calendar is [not verified].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC (ED IIIb corpus); ORACC's text differs in three places, all recorded. C: 10 − 1 = 9 checked. D: no year (ED: no year names in this archive). E: no metrology. F: no total. G: CDLI vs ORACC disagreements listed. H: 'boat' and calendar place marked uncertain. Kept the literal 'boat(?) of silver (and) lapis lazuli' rather than an interpretive rendering; no other changes.


## P290246 — BPOA 07, 2415
- CDLI: https://cdli.earth/artifacts/290246
- One-line description: Ur III Umma labor receipt: 26 workers for 1 day, from the field Gaba-kiak to the reservoir of the Salla canal, carrying grass; foreman Lu-duga; sealed by Aši-an/Uši-an, servant of Šara (Amar-Suen 9, the year the en of Ga'eš was installed).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 04169 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: 43.0 x 44.0 x 17.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.09.00.00
- Publications: BPOA 7, 2415 (primary); CBCY 3, p. 167, NBC 04169 (citation)
- Images: /workspace/sumerian-tablets/batch5/P290246/P290246.jpg, /workspace/sumerian-tablets/batch5/P290246/P290246_d.jpg  (_d = detail photo)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Labor & Personnel; Agriculture & Irrigation**
- **Confidence: High (structure, date); Medium for the field name and the sealer's name**

### Plain English
```
Twenty-six workmen for 1 day carried grass from the field Gaba-kiak, that name uncertain, to the reservoir of the Salla canal. The foreman was Lu-duga. Aši-an sealed the tablet. The year is the one in which the priestess of Ga'eš was installed, the 9th year of King Amar-Suen. The seal names Uši-an, servant of Šara, son of Lugal-saga.
```

### Transliteration (CDLI ATF)
```
&P290246 = BPOA 7, 2415 
#atf: lang sux 
@tablet 
@obverse 
1. 2(u) 6(disz) gurusz u4 1(disz)-sze3 
2. a-sza3 gaba ki-ak-ta 
3. kab2-ku5 i7 sal4-la-sze3 
4. u2 ga6 
5. ugula lu2-du10-ga 
@reverse 
1. kiszib3 a-szi-an 
2. mu en ga-esz{ki} ba hun-ga2 
@seal 1 
1. u2-szi-an 
2. ARAD2 {d}szara2 
3. dumu lugal-sa6-ga 
```

### Tentative translation
```
Obv. 1. 26 workmen (guruš) for 1 day,
2. from the field Gaba-kiak(?)
3. to the reservoir (kab2-ku5) of the Salla canal,
4. carrying grass (u2 ga6);
5. foreman (ugula): Lu-duga.
Rev. 1. Sealed document of Aši-an.
2. Year: "the en-priestess of Ga'eš was installed" (= Amar-Suen 9).
Seal 1. Uši-an,
2. servant of Šara,
3. son of Lugal-saga.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P290246/html, fetched 2026-12-14, curl -k; refs/oracc_P290246.html): ŋuruš 'able-bodied male worker', ud 'day', ašag 'field', gaba 'breast' (part of the field name), kabkud 'a reservoir for flood control' (kab2-ku5), id 'canal' (i7), Sal4-la (SN, + terminative -še3), u 'grass, herb' (u2), gaŋ 'to carry' (ga6 = IL2), ugula 'foreman', kišib 'sealed document', en 'priestess', Gaeš (SN), arad 'servant', Šara (DN). ORACC leaves 'ki-ak' unlemmatized; I take 'gaba ki-ak' as a field name (Medium).

Numbers: 2(u) 6(diš) = 26; u4 1(diš)-še3 'for 1 day' → 26 workdays (my arithmetic). No total.

Year: 'mu en ga-eš{ki} ba hun-ga2' = short form of Amar-Suen 9c ('En-Nanna-Amar-Suen-kiagra was installed for the third time as en-priestess of Nanna of Ga'eš / of Karzida'; CDLI wiki amar-suen_year-names, fetched 2026-12-14). CDLI date field: AS 9 (agrees). AS 9 ≈ 2036 BC (MC; Sallaberger & Schrakamp 2015). The same event is commemorated by Amar-Suen's door-socket inscription in this batch (P227474: the ĝipar of Nanna of Karzida) and named by the Karzida form of the year in P130388 obv. 5' — Ga'eš and Karzida are equated in the year name itself. No month on the tablet.

Two small transliteration points: (1) CDLI writes 'ba hun-ga2' with a space; ORACC accordingly lemmatized 'ba' separately as the verb ba 'to allot', which is clearly wrong here — the form is ba-hun-ĝa2 'was installed' (cf. 9b 'ba-hun-ga2' on the wiki) (High). (2) The tablet has 'kišib3 a-ši-an' but the seal 'u2-ši-an'. Probably the same man, with one of the two first signs misread or a scribal variant (A vs U2 are not similar signs, so a variant spelling is likelier) [not verified on the photo]. (Medium.)

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC; one ORACC mis-lemmatization (ba 'allot') identified and corrected in the note. C: 26 checked. D: tablet's year wording identified (AS 9c, Ga'eš form); MC added. E/F: workdays only. G: none beyond the ORACC slip. H: field name and name discrepancy marked Medium. Change from first draft: added the link to P227474 and P130388 after checking the 9c wording names both Ga'eš and Karzida.


## P136015 — UCP 09-02-2, 011
- CDLI: https://cdli.earth/artifacts/136015
- One-line description: Ur III Drehem record of 3 newborn suckling lambs (2 male, 1 female) taken over by Šulgi-ayamu on day 28 (Amar-Suen 2, month 11).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative (CDLI genre comment: "receipt of barley" — this does not fit the text, which is about lambs)
- Museum no.: HMA 9-02772 (Hearst Museum of Anthropology, University of California at Berkeley, USA)
- Dimensions: 23.0 x 21.0 x 11.0 mm (H x W x T)
- Date (CDLI): Amar-Suen.02.11.28
- Publications: UCP 9/2, Part II, 11 (primary)
- Images: /workspace/sumerian-tablets/batch5/P136015/P136015.jpg, /workspace/sumerian-tablets/batch5/P136015/P136015_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Livestock; Receipts & Transactions**
- **Confidence: High**

### Plain English
```
On day 28 Šulgi-ayamu took charge of 2 newborn suckling male lambs and 1 newborn suckling female lamb. The month is the Festival of Mekigal, the eleventh month at Drehem. The year is the one in which King Amar-Suen destroyed Urbilum, his 2nd year. The edge counts 3.
```

### Transliteration (CDLI ATF)
```
&P136015 = UCP 9-2-2, 011 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) sila4 ga 
2. 1(disz) kir11 ga 
3. u3-tu-da 
4. u4 2(u) 8(disz)-kam 
@reverse 
1. {d}szul-gi-a-a-mu i3-dab5 
2. iti ezem-me-ki-gal2 
3. mu {d}amar-{d}suen lugal-e ur-bi2-lum{ki} mu-hul 
@left 
1. 3(disz) 
```

### Tentative translation
```
Obv. 1. 2 suckling male lambs (sila4 ga),
2. 1 suckling female lamb (kir11 ga),
3. newborn (u3-tu-da),
4. day 28.
Rev. 1. Šulgi-ayamu took charge (i3-dab5).
2. Month: Festival of Mekigal (Drehem month 11).
3. Year: "Amar-Suen the king destroyed Urbilum" (= Amar-Suen 2).
Left edge 1. (Total:) 3.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P136015/html, fetched 2026-12-14, curl -k; refs/oracc_P136015.html): sila 'lamb' (sila4 — not the capacity unit sila3; sign-readings.md), kir 'female lamb' (kir11), ga 'milk' (= suckling), utuda 'a newborn, offspring' (u3-tu-da), ud 'day', dab 'to take, hold' (i3-dab5 'took over, took charge'), Ezemmekiŋalak (MN), Urbilum (SN), hulu 'to destroy' (mu-hul). Person: Šulgi-ayamu ({d}šul-gi-a-a-mu, 'Šulgi is my father').

Numbers: 2 + 1 = 3; left-edge total 3(diš) = 3 (High, exact). Day 2(u) 8(diš) = 28.

Year: 'mu {d}amar-{d}suen lugal-e ur-bi2-lum{ki} mu-hul' = Amar-Suen 2 ('Amar-Suen the king destroyed Urbilum'; CDLI wiki amar-suen_year-names, fetched 2026-12-14). CDLI date field agrees. AS 2 ≈ 2043 BC (MC; Sallaberger & Schrakamp 2015). Urbilum = later Arbela (modern Erbil) — standard identification [not verified this session]. Month ezem-me-ki-gal2 'Festival of Mekigal' (ORACC MN): Drehem month 11 per the CDLI date field; not checked against an ordered month table this session [not verified] (Medium-high).

Context: records of newborn animals 'taken over' (i3-dab5) are a regular Drehem genre; the official Šulgi-ayamu receiving newborn animals in the Amar-Suen years is [not verified] beyond this tablet. CDLI's genre comment "receipt of barley" is an evident catalogue slip (nothing about barley in the text).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: place values checked; sila4 (lamb) not sila3. D: year from the tablet's own wording; MC added. E: head count. F: total 3 checked. G: none. H: month number and Urbilum identification marked. Change from first draft: flagged CDLI's 'receipt of barley' comment as a catalogue error.


## P109346 — Fs Jones 216
- CDLI: https://cdli.earth/artifacts/109346
- One-line description: Ur III Umma balanced silver account (niĝ2-ka9-ak) of the merchant Ur-Dumuzida for Amar-Suen 3: silver received (balance, silver of other merchants, proceeds of wool, barley and dates) totals 15⅓ minas 7⅓ shekels 23 grains; spent on gold bought at 7, 16 and 17 shekels of silver per shekel of gold, a standard (šu-nir) for the governor and other payments; deficit 4½ minas 1⅔ shekels 15 grains. Every figure checks.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: FLP 0558 (Free Library of Philadelphia, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.03.01, Amar-Suen.03.11 (accounting period AS 3, month 1 to month 11)
- Publications: Fs Jones 216 (primary)
- Images: /workspace/sumerian-tablets/batch5/P109346/P109346.jpg, /workspace/sumerian-tablets/batch5/P109346/P109346_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Accounts & Balances; Trade & Merchants**
- **Confidence: High (all arithmetic exact); Medium for a few phrases (še siki, šu-nir ensi2-ka, ku3-sig17-ta gur-ra)**

### Plain English
```
This is the silver account of the merchant Ur-Dumuzida. Silver brought forward, silver of other merchants, and the silver value of wool, barley, and dates total 15 and 1/3 minas 7 and 1/3 shekels 23 grains. From that, gold was bought at 7, 16, and 17 shekels of silver, silver went for the governor’s emblem, and Lu-kalla received 1 mina returned from the gold. The expenditure is 10 and 5/6 minas 5 and 2/3 shekels 8 grains. The deficit is 4 and 1/2 minas 1 and 2/3 shekels 15 grains. The month is Še-sag-ku, the first month at Umma. The year is the one in which the throne of Enlil was made, the 3rd year of King Amar-Suen.
```

### Transliteration (CDLI ATF)
```
&P109346 = Fs Jones 216 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 3(disz) 1/2(disz) ma-na 1(disz) gin2 igi-4(disz)-gal2 1(u) 1(disz) sze ku3-babbar 
2. si-i3-tum 
3. 2(disz) ma-na ku3-babbar 
4. ku3 ur-{d}nin-su dam-gar3 
5. 1(disz) ma-na ku3-babbar 
6. ku3 lu2-kal-la 
7. 2/3(disz) ma-na ku3-babbar 
8. ku3 ur-e11-e 
9. 1(u) gu2 siki 
10. ku3-bi 1(disz) ma-na 
11. giri3 ensi2-ka 
12. 3(gesz2) sze gur 
13. ki-su7 ka-ma-ri2{ki}-ta 
14. ku3-bi 3(disz) 2/3(disz) ma-na 5(disz) gin2 
15. 7(asz) 4(barig) sze gur 
16. sze siki 
17. ku3-bi 9(disz) 2/3(disz) gin2 1(u) 5(disz) sze 
18. iti pa4-u2-e 
19. 3(u) 2(asz) gu2 siki 
@column 2 
1. ku3-bi 3(disz) ma-na 1(u) 2(disz) gin2 
2. a-ra2 2(disz)-kam 
3. 9(disz) 1/3(disz) gin2 1(u) 2(disz) sze ku3 zu2-lum-ma ur-pa4-u2-e 
$ blank space 
4. ki lu2-kal-la-ta 
$ blank space 
5. szunigin 1(u) 5(disz) 1/3(disz) ma-na 7(disz) 1/3(disz) gin2 2(u) 3(disz) sze ku3-babbar 
6. sza3-bi-ta 
7. 1(disz) gin2 ku3-sig17 7(disz)-ta 
8. ku3-bi 7(disz) gin2 
9. 1(u) 1(disz) gin2 ku3-babbar 
10. szu-nir ensi2-ka 
11. 2(disz) ma-na ku3-babbar 
12. a-ra2 1(disz)-kam 
13. 1(disz) ma-na ku3-babbar 
14. a-ra2 2(disz)-kam 
15. 4(disz) gin2 la2 7(disz) sze ku3-sig17 1(u) 6(disz)-ta 
@reverse 
@column 1 
1. ku3-bi 1(disz) ma-na 3(disz) 1/3(disz) gin2 8(disz) sze 
2. 1/3(disz) ma-na la2 igi-3(disz)-gal2 ku3-sig17 1(u) 7(disz)-ta 
3. ku3-bi 5(disz) 1/2(disz) ma-na 4(disz) 1/3(disz) gin2 
4. 1(disz) ma-na ku3-babbar 
5. ku3-sig17-ta gur-ra 
6. lu2-kal-la szu ba-ti 
$ blank space 
@column 2 
$ blank space 
1. szunigin 1(u) 5/6(disz) ma-na 5(disz) 2/3(disz) gin2 8(disz) sze ku3-babbar 
2. zi-ga-am3 
3. la2-ia3 4(disz) 1/2(disz) ma-na 
4. 1(disz) 2/3(disz) gin2 1(u) 5(disz) sze ku3-babbar 
$ blank space 
5. nig2-ka9-ak 
6. ur-{d}dumu-zi-da dam-gar3 
7. iti sze-sag11-ku5 
8. mu {gesz}gu-za {d}en-lil2-la2 ba-dim2 
```

### Tentative translation
```
Obv. i
1. 3½ minas 1¼ shekels 11 grains of silver:
2. balance brought forward (si-i3-tum);
3. 2 minas of silver,
4. silver of Ur-Ninsu, the merchant;
5. 1 mina of silver,
6. silver of Lu-kalla;
7. ⅔ mina of silver,
8. silver of Ur-e'e;
9. 10 talents of wool,
10. its silver: 1 mina,
11. via the governor (ensi2);
12. 180 gur of barley
13. from the threshing floor (ki-su7) of Kamari,
14. its silver: 3⅔ minas 5 shekels;
15. 7 gur 4 barig of barley,
16. barley (for/of) wool (še siki),
17. its silver: 9⅔ shekels 15 grains;
18. month Pa'u'e;
19. 32 talents of wool,
Obv. ii
1. its silver: 3 minas 12 shekels,
2. second time (a-ra2 2-kam);
3. 9⅓ shekels 12 grains, silver of the dates of Ur-Pa'u'e;
4. from Lu-kalla.
5. Total: 15⅓ minas 7⅓ shekels 23 grains of silver.
6. From this:
7. 1 shekel of gold at 7 (shekels of silver) each,
8. its silver: 7 shekels;
9. 11 shekels of silver
10. (for) the standard/emblem (šu-nir) of the governor;
11. 2 minas of silver,
12. first time;
13. 1 mina of silver,
14. second time;
15. 4 shekels less 7 grains of gold at 16 each,
Rev. i
1. its silver: 1 mina 3⅓ shekels 8 grains;
2. ⅓ mina less ⅓ shekel of gold at 17 each,
3. its silver: 5½ minas 4⅓ shekels;
4. 1 mina of silver
5. returned from the gold (ku3-sig17-ta gur-ra) —
6. Lu-kalla received (it).
Rev. ii
1. Total: 10⅚ minas 5⅔ shekels 8 grains of silver
2. is the expenditure.
3. Deficit (la2-ia3): 4½ minas
4. 1⅔ shekels 15 grains of silver.
5. Account
6. of Ur-Dumuzida, the merchant.
7. Month: Še-sag-ku (Umma month 1);
8. Year: "the throne of Enlil was made" (= Amar-Suen 3).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P109346/html, fetched 2026-12-14, curl -k; refs/oracc_P109346.html): situm 'balance (of a settled account)' (si-i3-tum), kugbabbar 'silver', kugsig 'gold' (ku3-sig17), damgar 'merchant', siki 'wool', gun 'talent', ensik 'governor' (ensi2-ka 'of the governor'), še 'barley', gur 'unit of capacity', kisur 'barren land' (ORACC's lemma for ki-su7; in Umma accounts ki-su7 is usually understood as 'threshing floor' — ORACC's gloss seems off here; Medium), ara 'times' (a-ra2 N-kam 'N-th time'), zulum 'dates', šunir 'emblem' (šu-nir), gur 'to return' (gur-ra), lal 'less', laʾu 'arrears' (la2-ia3), niŋkas 'account', Paʾuʾe (DN in Ur-Pa'u'e; also the month name), Ezemšesagkud (MN), guza 'chair, throne', dim 'to make'. Persons: Ur-Ninsu, Lu-kalla, Ur-e'e, Ur-Pa'u'e, Ur-Dumuzida; Kamari (SN).

Metrology (metrology.md, Ur III): 1 mina (ma-na) = 60 shekels (gin2) ≈ 500 g; 1 shekel = 180 grains (še) ≈ 8.3 g; 1 talent (gu2) = 60 minas ≈ 30 kg; 1 gur = 300 sila ≈ 300 l; 1 barig = 60 sila. igi-4(diš)-gal2 = ¼.

Arithmetic (all checked by script in grains, 1 mina = 10,800 grains; High):
- Receipts: 37,991 + 21,600 + 10,800 + 7,200 + 10,800 + 40,500 + 1,755 + 34,560 + 1,692 = 166,943 grains = 15 minas 27⅓ shekels 23 grains = 15⅓ minas 7⅓ shekels 23 grains ✓ (obv. ii 5).
- Expenditure: 7 sh. + 11 sh. + 2 minas + 1 mina + (713 grains of gold × 16 = 1 mina 3⅓ sh. 8 gr. ✓) + (19⅔ sh. of gold × 17 = 334⅓ sh. = 5½ minas 4⅓ sh. ✓) + 1 mina = 118,028 grains = 10⅚ minas 5⅔ shekels 8 grains ✓ (rev. ii 1).
- Deficit: 166,943 − 118,028 = 48,915 grains = 4½ minas 1¾ shekels = 4½ minas 1⅔ shekels 15 grains ✓ (rev. ii 3-4). The merchant still owes this.
- Wool price: 10 talents (600 minas) for 1 mina of silver, and 32 talents for 192 shekels: both = 10 minas of wool per shekel (consistent).
- Barley price: 180 gur for 225 shekels and 7 gur 4 barig (2,340 sila) for 9¾ shekels: both = 240 sila (0.8 gur) per shekel (consistent; the tablet does not state the rate).

Gold prices (High that the figures are on the tablet; interpretation Medium): 'ku3-sig17 N-ta' = 'gold at N (shekels of silver) each', so the merchant bought gold at ratios of 1:7, 1:16 and 1:17 within one year. The 1:7 purchase is unusually cheap; it may be lower-grade gold, or 7 may mean something else — [not verified]; I found no parallel this session. This is the most interesting feature of the tablet.

Phrases (Medium): 'še siki' (obv. i 16) 'barley (for/of) wool' — perhaps barley received in exchange for wool [not verified]; 'šu-nir ensi2-ka' (obv. ii 10) 'the emblem/standard of the governor' — 11 shekels of silver, probably for making or decorating it [not verified]; 'ku3-sig17-ta gur-ra' (rev. i 5) 'returned from the gold', received by Lu-kalla — perhaps silver refunded on the gold transactions (Medium-low). 'a-ra2 1/2-kam' marks first and second payments.

Year: 'mu {ĝeš}gu-za {d}en-lil2-la2 ba-dim2' = short form of Amar-Suen 3 (3b: 'Amar-Suen, the king, made joyfully a magnificent throne for Enlil'; CDLI wiki amar-suen_year-names, fetched 2026-12-14). CDLI date field: AS 3 (agrees). AS 3 ≈ 2042 BC (MC). Month še-sag11-ku5 = Umma month 1 and pa4-u2-e (obv. i 18) = Umma month 11, both from the wiki's ordered Umma list (še-sag11-ku5 first; … {d}li9-si4, UR, pa4-u2-e, {d}dumu-zi, diri). This fits CDLI's accounting period AS 3.01–3.11 (High-medium). Note: an account dated month 1 that includes month 11 events may close the year's account at the start of the next fiscal cycle — [not verified].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC; ki-su7 gloss questioned. C: every number's place value checked (3(geš2) gur = 180 gur, not 3). D: tablet's own year wording identified; MC added; month numbers from the ordered Umma list. E: mina/shekel/grain and gur/barig with modern values. F: receipts, expenditures, deficit, and two price rates all recomputed exactly. G: no published disagreement found. H: gold-ratio interpretation and three phrases marked. The arithmetic check confirms 3(geš2) = 180 gur (only 180 balances the receipts total). No changes after the self-check.


## P130644 — Syracuse 093
- CDLI: https://cdli.earth/artifacts/130644
- One-line description: Ur III Umma sealed receipt: 1 goat hide (kuš maš2 ka-la2) for the zigum (ORACC: 'messenger hostel'), from Ayakalla, received by Lu-Ninšubur the šuš3 official; seal of Lu-duga the scribe (Šu-Suen 1, month 1).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: SUL 017 (Syracuse University Library, Syracuse, New York, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.01.01.00
- Publications: TENUS 93 (primary)
- Images: /workspace/sumerian-tablets/batch5/P130644/P130644.jpg, /workspace/sumerian-tablets/batch5/P130644/P130644_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Receipts & Transactions; Leather**
- **Confidence: High for structure and date; Low-medium for ka-la2 and zi-gu5-um-ma**

### Plain English
```
Lu-Ninšubur, the šuš official, received 1 goat hide of an uncertain kind, for the zigum, perhaps a messenger hostel, from Ayakalla, under the sealed document of Lu-duga. The month is Še-sag-ku, the first month at Umma. The year is the one in which Šu-Suen became king, his 1st year. The seal names Lu-duga, scribe, son of someone whose name is broken.
```

### Transliteration (CDLI ATF)
```
&P130644 = Syracuse 093 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) kusz masz2 ka-la2 
2. zi-gu5-um-ma-sze3 
3. ki a-kal-la-ta 
4. lu2-{d}nin-szubur 
5. szusz3 szu ba-ti 
@reverse 
1. kiszib3 lu2-du10-ga 
$ blank space 
2. iti sze-sag-ku5 
3. mu {d}szu-{d}suen lugal 
@seal 1 
1. lu2-du10-ga 
2. dub-sar 
3. dumu [...] 
```

### Tentative translation
```
Obv. 1. 1 goat hide, ka-la2(?),
2. for the zigum(?) (zi-gu5-um-ma-še3),
3. from Ayakalla;
4. Lu-Ninšubur,
5. the šuš3 official, received (it).
Rev. 1. Sealed document of Lu-duga.
2. Month: Še-sag-ku (Umma month 1).
3. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
Seal 1. Lu-duga,
2. scribe,
3. son of [...].
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P130644/html, fetched 2026-12-14, curl -k; refs/oracc_P130644.html): kuš 'skin, hide', maš 'goat' (maš2), kalak 'excavation, trench' (for ka-la2), zikum 'messenger hostel' (zi-gu5-um-ma-še3 analysed as zikum-ak-eše), ki … -ta 'from', kuš 'a high official' (šuš3 = kuš7), šu teŋ 'to receive', kišib 'sealed document', dubsar 'scribe', Ezemšesagkud (MN), Šusuen (RN). Persons: Ayakala (aya2-kal-la, written a-kal-la), Lu-Ninšubur, Lu-duga.

Uncertain terms (Low-medium): ORACC's 'trench' for ka-la2 makes little sense after 'goat hide'; ka-la2 might qualify the hide (e.g. 'stretched'?) or name a use — [not verified]. ORACC's 'messenger hostel' for zi-gu5-um-ma is likewise only ORACC's lemma; I keep the Sumerian word with a query. The šuš3 (kuš7) is a high official associated with animals (often rendered 'equerry, chief herdsman') — gloss from ORACC 'a high official' only; the narrower sense is [not verified].

Year: 'mu {d}šu-{d}suen lugal' = Šu-Suen 1 (CDLI wiki year_names_shu-suen, fetched 2026-12-14). CDLI date field agrees. ŠS 1 ≈ 2035 BC (MC; Sallaberger & Schrakamp 2015). Month še-sag-ku5 (spelled without 11) = Umma month 1 (wiki's ordered Umma list begins with še-sag11-ku5) (High).

Ayakalla (aya2-kal-la) as a giver of hides in early Šu-Suen Umma: an Ayakala was governor (ensi2) of Umma in the same year — the seal on P210437 (this batch, ŠS 1, month 12) reads 'Šu-Suen … a-a-kal-la, ensi2 of Umma, (is) your servant'. Whether the Ayakalla of this receipt is the governor is still [not verified] (the tablet gives him no title; the name is common).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC; two ORACC glosses (kalak 'trench', zikum 'messenger hostel') treated as unconfirmed. C: single item. D: tablet's own year wording; MC added. E/F: n/a. G: none found. H: uncertain words and Ayakalla's identity marked. No other changes after the self-check.


## P105191 — BCT 1, 089
- CDLI: https://cdli.earth/artifacts/105191
- One-line description: Ur III Drehem disbursement (ba-zi) of fattened oxen, cows, sheep and goats from Nalu, Aradmu as commissioner (maškim), via Addakalla the scribe; day 19 of month 12, Amar-Suen 8. Left edge: 8 cattle, [x] sheep.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: A.0655_1982 (Birmingham Museums and Art Gallery, Birmingham, UK)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.08.12.19
- Publications: BCT 1, 89 (primary)
- Images: /workspace/sumerian-tablets/batch5/P105191/P105191.jpg, /workspace/sumerian-tablets/batch5/P105191/P105191_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Livestock; Expenditures**
- **Confidence: Medium-high (date, structure; the purpose/destination lines are broken)**

### Plain English
```
On day 19, fattened oxen, cows, sheep, and goats were disbursed from Nalu, with Aradmu as commissioner, via the scribe Addakalla. Several lines are broken, including the purpose. The month is Še-sag-ku, the twelfth month at Drehem. The year is the one in which the priestess of Eridu was installed, the 8th year of King Amar-Suen. The edge counts 8 cattle and a broken number of sheep.
```

### Transliteration (CDLI ATF)
```
&P105191 = BCT 1, 089 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) gu4 niga 
2. 5(disz) ab2 
3. 1(u) udu niga 3(disz)-kam us2 
4. 1(u) udu#? niga# 
5. 1(u) masz2-gal niga 
6. 1(u) 5(disz) udu 
7. 1(u) masz2 [niga] 
8. [...] 
@reverse 
1. [...] 
2. ARAD2-[mu maszkim] 
3. iti u4 2(u) la2 1(disz) ba-zal 
4. ki na-[lu5-ta ba-zi?] 
5. [giri3] ad-da-kal-la dub-sar 
6. iti sze-sag11-ku5 
7. mu en eridu{ki} ba-hun 
@left 
1. 8(disz) gu4 [x] udu 
```

### Tentative translation
```
Obv. 1. 3 fattened oxen (gu4 niga),
2. 5 cows (ab2),
3. 10 fattened sheep, 3rd grade (3-kam us2),
4. 10 fattened sheep(?),
5. 10 fattened billy goats (maš2-gal niga),
6. 15 sheep,
7. 10 [fattened] goats (maš2),
8. [...]
Rev. 1. [...]
2. Arad[mu was the commissioner (maškim)].
3. In the month, 19 days having passed (iti u4 20-1 ba-zal),
4. from Na[lu] [disbursed(?)];
5. [via] Addakalla, the scribe.
6. Month: Še-sag-ku (Drehem month 12).
7. Year: "the en-priestess of Eridu was installed" (= Amar-Suen 8).
Left edge 1. 8 oxen/cows, [x] sheep.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P105191/html, fetched 2026-12-14, curl -k; refs/oracc_P105191.html): gud 'ox', niga 'fattened', ab 'cow' (ab2), udu 'sheep', us 'to be of lesser quality' (N-kam us2 'N-th grade, following'), mašgal 'billy goat', maš 'goat', maškim 'administrator, bailiff' (commissioner), lal 'less' (u4 2(u) la2 1(diš) = day 19), zal 'to pass', zig 'to rise' (ba-zi 'disbursed' — restored), ŋiri 'via', dubsar 'scribe', en, huŋ 'install', Eridug. Persons: Aradmu (arad2-mu, restored), Nalu (na-lu5, restored), Addakalla.

Numbers: 3 + 5 = 8 cattle = left-edge '8(diš) gu4' ✓ (High). Small cattle visible: 10 + 10 + 10 + 15 + 10 = 55, plus the lost line(s) obv. 8 / rev. 1; the left-edge sheep number is lost, so it cannot be checked. 2(u) la2 1(diš) = 20 − 1 = 19.

Year: 'mu en eridu{ki} ba-hun' = Amar-Suen 8 (short form of 8b; CDLI wiki amar-suen_year-names, fetched 2026-12-14); CDLI date field agrees. AS 8 ≈ 2037 BC (MC). Month še-sag11-ku5 = Drehem month 12 before Šu-Suen 3 (year-names.md calendar note; CDLI date field .12) (High).

Restorations (CDLI's): ARAD2-[mu maškim], ki na-[lu5-ta ba-zi?] (CDLI queries ba-zi), [ĝiri3]. Nalu as a Drehem official issuing animals and Aradmu as maškim are standard in Drehem expenditure texts of this period — consistent with the restorations, but each restoration is CDLI's and partly queried (Medium). The recipient/purpose line(s) (obv. 8 – rev. 1) are lost, so the destination of these animals is unknown.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: place values checked (1(u) = 10; 20 − 1 = 19). D: tablet's own year; MC; month from the library calendar note. E: head counts. F: cattle total checked; sheep total not checkable. G: none. H: restorations and lost destination marked. No other changes after the self-check.


## P270058 — FAOS 09/2, Ur 02 (bowl fragment)
- CDLI: https://cdli.earth/artifacts/270058
- One-line description: Ur III votive bowl fragment from Ur with only the last line of its dedication: "The name of this bowl is '... in the temple'."
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Ur (mod. Tell Muqayyar) (excavation no. U 06156)
- Genre: Votive (CDLI comment: "votive Royal Inscription; dedication of the bowl")
- Object: bowl
- Museum no.: CBS 16211 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): --.00.00.00 (ruler unknown)
- Publications: FAOS 9/2, Ur 02 (primary); UET 1, 66 (history); ETCSRI Unattributed Ur III 1047add (history)
- Images: /workspace/sumerian-tablets/batch5/P270058/P270058.jpg, /workspace/sumerian-tablets/batch5/P270058/P270058_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Royal Inscriptions / Votive**
- **Confidence: High for the formula; the name itself is lost**

### Plain English
```
Only the last line of this bowl survives. The name of the bowl is a phrase that begins In the temple, and the rest of the name is broken.
```

### Transliteration (CDLI ATF)
```
&P270058 = FAOS 09/2, Ur 02 
#atf: lang sux 
@object bowl 
@surface a 
$ beginning broken 
1. [bur]-ba# e2#-a ma#-an-[... mu-bi-im] 
```

### Tentative translation
```
(beginning broken)
1. The name of [this bo]wl is: "In the temple (e2-a) ... ma-an-[...]."
```

### Notes / uncertain words
ETCSRI 'Unattributed Ur III 1047add' (Q005029, primary publication FAOS 09/2, Ur 02; oracc.museum.upenn.edu/etcsri/Q005029/html, fetched 2026-12-14, curl -k; refs/oracc_Q005029.html) analyses the preserved words as bur-bi-ak 'of this bowl' (bur 'bowl' + demonstrative -bi + genitive), e2-a 'in the house/temple' (locative), mu-bi-im 'is its name' (mu + -bi + copula -am), and translates: "The name of this bowl is '... in the temple.'" The verb beginning ma-an-[...] (a finite form with a 1st-person or ventive-dative element, 'he ... for me'?) is broken and not analysed by ETCSRI; I do not translate it. 'mu-bi-im' is restored in the CDLI ATF (in brackets) from the standard formula.

Formula: Ur III (and earlier) dedicated vessels and objects are often given a name ending '… mu-bi-im' ('… is its name'), as here (ETCSRI's analysis). The donor (a king, per CDLI's 'votive Royal Inscription', or another person) and deity are lost; ETCSRI files it as 'Unattributed Ur III', so the ruler is unknown (date: Ur III, CDLI period only).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: words checked against the ETCSRI lemmatization/morphology. C-F: n/a. G: none. H: broken verb not translated; 'royal' attribution left to CDLI. No changes after the self-check.


## P210437 — BPOA 06, 0657
- CDLI: https://cdli.earth/artifacts/210437
- One-line description: Ur III Umma receipt of barley grits (dabin) for days 9 and 10, from Lu-dingira, sealed with the governor's seal — a royal-dedication seal of Ayakalla, governor (ensi2) of Umma, servant of Šu-Suen (Šu-Suen 1, month 12).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 14376 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.01.12.09, Šū-Suen.01.12.10
- Publications: BPOA 6, 657 (primary)
- Images: /workspace/sumerian-tablets/batch5/P210437/P210437.jpg, /workspace/sumerian-tablets/batch5/P210437/P210437_d.jpg  (_d = detail photo)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Receipts & Transactions; Food & Provisions; Seals**
- **Confidence: High**

### Plain English
```
Barley grits were received from Lu-dingira under the governor’s seal: 1 barig 1 ban 2 sila on day 9, and 4 ban 4 and 1/2 sila on day 10. The month is Dumuzi, the twelfth month at Umma. The year is the one in which Šu-Suen became king, his 1st year. The seal names Ayakalla, governor of Umma, servant of Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P210437 = BPOA 6, 0657
#atf: lang sux
@tablet
@obverse
1. 1(barig) 1(ban2) 2(disz) sila3 dabin
2. u4 1(u) la2 1(disz)-kam
3. 4(ban2) 4(disz) 1/2(disz) sila3 dabin
4. u4 1(u)-kam
@reverse
1. ki lu2-dingir-ra-ta
2. kiszib3 ensi2-ka
3. iti {d}dumu-zi
4. mu {d}szu-{d}suen lugal
@seal 1
@column 1
1. {d}szu-{d}suen
2. lugal kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
@column 2
1. a-a-kal-la
2. ensi2
3. umma{ki}
4. ARAD2-zu
```

### Tentative translation
```
Obv. 1. 1 barig 1 ban 2 sila of barley grits (dabin),
2. 9th day;
3. 4 ban 4½ sila of barley grits,
4. 10th day;
Rev. 1. from Lu-dingira;
2. sealed document of the governor (ensi2).
3. Month: Dumuzi (Umma month 12).
4. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
Seal i 1. Šu-Suen,
2. mighty king,
3. king of Ur,
4. king of the four quarters:
Seal ii 1. Ayakalla,
2. governor
3. of Umma,
4. (is) your servant.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P210437/html, fetched 2026-12-14, curl -k; refs/oracc_P210437.html): dabin 'semolina, barley grits', sila 'unit of capacity' (sila3), ud 'day', lal 'less', ki … -ta 'from', kišib 'sealed document', ensik 'governor' (ensi2-ka 'of the governor'), Dumuzid (MN), Šusuen (RN), kalag 'mighty', Urim (SN), anubda 'quarter', limmu 'four', arad 'servant' (ARAD2-zu 'your servant'), Umma (SN). Persons: Lu-dingira, Ayakala (a-a-kal-la).

Metrology (metrology.md, Ur III capacity): 1 barig = 6 ban2 = 60 sila; 1 ban2 = 10 sila; 1 sila ≈ 1 l. Line 1: 60 + 10 + 2 = 72 sila ≈ 72 l; line 3: 40 + 4½ = 44½ sila ≈ 44.5 l; together 116½ sila (my sum; the tablet gives no total). Day 1(u) la2 1(diš) = 10 − 1 = 9.

Seal: an 'in-na-ba'-type royal servant seal: the king's titles in col. i and 'Ayakalla, governor of Umma, your servant' in col. ii (ARAD2-zu 'your servant', addressed to the king). This gives a firm attestation of Ayakalla as ensi2 of Umma in Šu-Suen 1 (High, from the seal text). The 'kišib3 ensi2-ka' line shows the governor's seal used on a routine receipt, presumably by an office acting for him (Medium; usual Umma practice as I understand it [not verified]). Cross-reference: Ayakalla in P130644 (this batch, ŠS 1, month 1).

Year: 'mu {d}šu-{d}suen lugal' = Šu-Suen 1 (CDLI wiki year_names_shu-suen); CDLI date field agrees. ŠS 1 ≈ 2035 BC (MC). Month {d}dumu-zi = Umma month 12 (wiki's ordered Umma list: … pa4-u2-e, {d}dumu-zi, diri) (High).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: place values checked (barig/ban/sila; 10 − 1 = 9). D: tablet's year; MC; month number from the ordered list. E: capacity with ≈ litres. F: no total on tablet; my sum labelled. G: none. H: seal-use practice marked. Change after self-check: the Ayakalla note in P130644 was updated with this seal's evidence.


## P135119 — TRU 355
- CDLI: https://cdli.earth/artifacts/135119
- One-line description: Ur III Drehem disbursement (ba-zi) of 18 sheep from Lugal-ezem via several conveyors (NI-tamma, Ur-Baba son of Lu-Ĝešbare, Kurbilak, Duga); seal of Duga, scribe, son of Lu-Ninĝirsu, shepherd of the nagabtum (Šu-Suen 2, month 1).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: ICP 0355 (Institut Catholique, Paris, France)
- Dimensions: 45.0 x 40.0 x 16.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.02.01.00 (us2 year)
- Publications: TRU 355 (primary)
- Images: /workspace/sumerian-tablets/batch5/P135119/P135119.jpg, /workspace/sumerian-tablets/batch5/P135119/P135119_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Livestock; Expenditures**
- **Confidence: High (Medium for the first name NI-tamma)**

### Plain English
```
Eighteen sheep were disbursed from Lugal-ezem: 8 via perhaps NI-tamma, 6 via Ur-Baba son of Lu-Ĝešbare, 2 perhaps via Kurbilak, and 2 via Duga. The month is the Gazelle feast, the first month at Drehem. The year is the year after Šu-Suen became king, his 2nd year. The seal names Duga, scribe, son of Lu-Ninĝirsu, shepherd of the nagabtum.
```

### Transliteration (CDLI ATF)
```
&P135119 = TRU 355 
#atf: lang sux 
@tablet 
@obverse 
1. 8(disz) udu giri3 NI-tam-ma 
2. 6(disz) udu giri3 ur-{d}ba-ba6 
3. dumu lu2-{d}gesz-bar-e3 
4. 2(disz) udu kur-bi-la-ak 
5. 2(disz) udu giri3 du11-ga 
@reverse 
1. ki lugal-ezem-ta 
2. ba-zi 
3. iti masz-da3-gu7 
4. mu us2-sa {d}szu-{d}suen lugal 
@seal 1 
1. du11-ga dub-sar 
2. dumu lu2-{d}nin-gir2-su 
3. sipa na-gab2-tum 
```

### Tentative translation
```
Obv. 1. 8 sheep, via NI-tamma;
2. 6 sheep, via Ur-Baba,
3. son of Lu-Ĝešbare;
4. 2 sheep, (via?) Kurbilak;
5. 2 sheep, via Duga;
Rev. 1. from Lugal-ezem
2. disbursed (ba-zi).
3. Month: Gazelle-feast (maš-da3-gu7; Drehem month 1).
4. Year: "after Šu-Suen (became) king" (= Šu-Suen 2).
Seal 1. Duga, scribe,
2. son of Lu-Ninĝirsu,
3. shepherd of the nagabtum.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P135119/html, fetched 2026-12-14, curl -k; refs/oracc_P135119.html): udu 'sheep', ŋiri 'via, under the authority of', dumu 'son', ki … -ta 'from', zig 'to rise' (ba-zi 'disbursed'), itud, Ezemmaškugguk (MN for maš-da3-gu7), us 'to follow' (us2-sa 'following'), dubsar 'scribe', sipad 'shepherd', nagabtum 'stockyard?, a place for fattening livestock?' (ORACC's queried gloss). Persons: Ur-Baba, Lu-Ĝešbare, Kurbilak, Duga, Lugal-ezem, Lu-Ninĝirsu. 'NI-tam-ma' in line 1 is not lemmatized by ORACC (the first sign NI has several readings: i3-, ni-, ili-); I leave it as NI-tamma (Medium).

Line 4 has no 'giri3' before Kurbilak; it may be omitted by the scribe, or Kurbilak may be a recipient rather than a conveyor (Medium-low).

Numbers: 8 + 6 + 2 + 2 = 18 sheep (no total on the tablet; my sum).

Year: 'mu us2-sa {d}šu-{d}suen lugal' = Šu-Suen 2 ('year after: Šu-Suen became king'; CDLI wiki year_names_shu-suen). CDLI date field: ŠS 2 (us2 year) — agrees. ŠS 2 ≈ 2034 BC (MC). Month maš-da3-gu7 'gazelle feast' = Drehem month 1 (the CDLI date field gives .01; the wiki's Drehem list is alphabetical, but maš-da3-gu7 as Drehem month 1 is the standard order as I understand it [month table not re-checked this session]) (Medium-high).

nagabtum: ORACC's gloss is itself queried ('stockyard?, a place for fattening livestock?'); I keep the word untranslated. The same seal (Duga, scribe, son of Lu-Ninĝirsu, shepherd of the nagabtum) is rolled on P145781 (this batch, ŠS 1 month 8), a letter-receipt in which Duga takes over 4 sheep and goats.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: numbers checked. D: tablet's year wording; MC; month number source stated. E/F: head counts; my total labelled. G: none. H: NI-tamma, line 4 and nagabtum marked. No changes after the self-check.


## P201438 — Princeton 2, 439
- CDLI: https://cdli.earth/artifacts/201438
- One-line description: Ur III Drehem disbursement (ba-zi) of fattened oxen and graded fattened sheep from En-dingirmu (Šu-Suen 1, month 8), sealed by Ur-Šulpa'e, scribe, son of Ur-Haya — with a seal still dedicated to the previous king, Amar-Suen.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: PTS 1362 (Princeton Theological Seminary, Princeton, New Jersey, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.01.08.00
- Publications: Princeton 2, 439 (primary)
- Images: /workspace/sumerian-tablets/batch5/P201438/P201438.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Livestock; Expenditures; Seals**
- **Confidence: High (Medium for the grade terms)**

### Plain English
```
Fattened oxen and sheep of several grades were disbursed from En-dingirmu, and one line is broken. The day of the month is broken. The month is Šu-ešša, the eighth month at Drehem. The year is the one in which Šu-Suen became king, his 1st year. The seal still names Amar-Suen, and Ur-Šulpa'e, scribe, son of Ur-Haya, as his servant.
```

### Transliteration (CDLI ATF)
```
&P201438 = Princeton 2, 439
#atf: lang sux
@tablet
@obverse
1. 2(disz) gu4 niga 3(disz)-kam us2
2. 2(disz) udu niga saga
3. 1(disz) udu niga saga us2
4. 1(disz) udu niga 3(disz)-kam us2
5. 1(disz) udu niga 4(disz)-kam us2
6. 1(disz) udu niga
7. 1(disz) udu niga 3(disz)-kam us2
8. [...]
@reverse
1. iti u4 [...] ba-zal
2. ki en-dingir-mu-ta
3. ba-zi
4. iti szu-esz-sza
5. mu {d}szu-{d}suen lugal
@seal 1
1. {d}amar-{d}suen
2. lugal kal-ga
3. lugal uri5{ki}-ma
4. lugal an-ub-da limmu2-ba
5. ur-{d}szul-pa-e3
6. dub-sar
7. dumu ur-{d}ha-ia3
8. ARAD2-zu
```

### Tentative translation
```
Obv. 1. 2 fattened oxen, 3rd grade;
2. 2 fattened sheep, top quality (saga);
3. 1 fattened sheep, top quality, following (saga us2);
4. 1 fattened sheep, 3rd grade;
5. 1 fattened sheep, 4th grade;
6. 1 fattened sheep;
7. 1 fattened sheep, 3rd grade;
8. [...]
Rev. 1. In the month, [x] days having passed,
2. from En-dingirmu
3. disbursed (ba-zi).
4. Month: Šu-ešša (Drehem month 8).
5. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
Seal 1. Amar-Suen,
2. mighty king,
3. king of Ur,
4. king of the four quarters:
5. Ur-Šulpa'e,
6. scribe,
7. son of Ur-Haya,
8. (is) your servant.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P201438/html, fetched 2026-12-14, curl -k; refs/oracc_P201438.html): gud 'ox', udu 'sheep', niga 'fattened', sag 'rare, precious' (saga = top quality), us 'to be of lesser quality' (us2 'following, second'; N-kam us2 'N-th grade'), zal 'to pass', zig (ba-zi 'disbursed'), Šueša (MN), Šusuen, Amarsuenak, dubsar, arad 'servant'. Persons: En-dingirmu, Ur-Šulpa'e, Ur-Haya.

Grades (Medium): the fattening grades saga, saga us2, 3-kam us2, 4-kam us2 form the usual Drehem quality scale for fattened animals ('best', 'best-following', 'third-following', 'fourth-following'); ORACC's glosses ('rare, precious', 'of lesser quality') support the ordering; the exact feeding regime each grade implies is [not verified].

Numbers: visible 2 oxen; 2 + 1 + 1 + 1 + 1 + 1 = 7 sheep; line 8 lost, no total preserved.

Year: 'mu {d}šu-{d}suen lugal' = Šu-Suen 1 (CDLI wiki); date field agrees; ŠS 1 ≈ 2035 BC (MC). Month šu-eš5-ša (written šu-eš-ša) = Drehem month 8 per CDLI date field (.08) [not re-checked against a numbered table] (Medium-high).

Seal: the seal is dedicated to Amar-Suen, although the tablet is dated in the first year of his successor Šu-Suen. So the scribe Ur-Šulpa'e kept using his old royal-servant seal after the change of reign (High that the text says this; it is a known phenomenon, but how common is [not verified]). En-dingirmu also appears in P123380 (this batch, Šulgi 48) as the source of a dead sheep at Tummal — about 10 years earlier (Š48 → ŠS 1); same man or namesake [not verified].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: numbers checked. D: tablet's year; MC; month source stated. E/F: head counts; no total. G: none. H: grade meaning and identity of En-dingirmu marked. No changes after the self-check.


## P120719 — NATN 024
- CDLI: https://cdli.earth/artifacts/120719
- One-line description: Ur III Nippur receipt (tablet and envelope) of 9 gur 2 barig of dates as wages for hired men, at a stated worker's wage, received from Lugal-hegal by the estate overseer (ugula-e2) of Inanna; seal of Ur-Šulpa'e, scribe, son of Lu-Inanna (Amar-Suen 1, month 9, day 22).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Administrative (CDLI: "Receipt; wages in dates for hired worker")
- Museum no.: CBS 07938 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.01.09.24 (the tablet reads day 22 — see notes)
- Publications: NATN 24 (primary); BiMes 6, p. 42 (history); JCS 39, 222f n. 39 (history)
- Images: /workspace/sumerian-tablets/batch5/P120719/P120719.jpg, /workspace/sumerian-tablets/batch5/P120719/P120719_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Labor & Wages; Receipts & Transactions**
- **Confidence: High for the receipt and date; Low for how the wage line (obv. 3) relates to the total**

### Plain English
```
On day 22 the estate overseer of Inanna received from Lugal-hegal 9 gur 2 barig of dates as wages for hired men. The wage of a worker is written as 13 barig 1 ban each, that reading uncertain. The month is Gan-gan-e, the ninth month at Nippur. The year is the one in which Amar-Suen is king, his 1st year. The envelope repeats the receipt, and its back is broken. The seal names Ur-Šulpa'e, scribe, son of Lu-Inanna.
```

### Transliteration (CDLI ATF)
```
&P120719 = NATN 024 
#atf: lang sux 
@tablet 
@obverse 
1. 9(asz) 2(barig) gur zu2-lum 
2. a2 lu2 hun-ga2-sze3 
3. a2 gurusz 1(u) 3(barig) 1(ban2)-ta 
4. ki lugal-he2-gal2-ta 
@reverse 
1. ugula e2# [{d}]inanna# 
2. [szu ba]-ti# 
3. iti gan-gan-e3 
4. u4 2(u) 2(disz) [zal]-la 
5. mu {d}amar-{d}suen lugal-am3 
@envelope 
@obverse 
1. 9(asz) 2(barig) gur zu2-lum 
$ blank space 
2. a2# lu2 hun-ga2-sze3 a2 gurusz 1(u) [3(barig)] 1(ban2)-ta 
3. ki lugal-he2-gal2-ta 
4. ugula e2 {d}inanna-ke4 
5. szu ba-ti 
@reverse 
$ broken 
@seal 1 
1. ur-{d}szul-pa-e3 
2. dub-sar 
3. dumu lu2-{d}inanna 
```

### Tentative translation
```
Tablet
Obv. 1. 9 gur 2 barig of dates,
2. for the wages (a2) of hired men (lu2 hun-ĝa2),
3. wage of a worker (a2 guruš): 1(u) 3 barig 1 ban each(?);
4. from Lugal-hegal
Rev. 1. the estate overseer (ugula-e2) of Inanna
2. [rec]eived.
3. Month: Gan-gan-e (Nippur month 9);
4. day 22 having passed.
5. Year: "Amar-Suen is king" (= Amar-Suen 1).
Envelope
Obv. 1. 9 gur 2 barig of dates,
2. for the wages of hired men, wage of a worker 1(u) [3 barig] 1 ban each;
3. from Lugal-hegal
4. the estate overseer of Inanna
5. received.
(reverse broken)
Seal 1. Ur-Šulpa'e,
2. scribe,
3. son of Lu-Inanna.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P120719/html, fetched 2026-12-14, curl -k; refs/oracc_P120719.html): zulum 'dried date', a 'wage, wages' (a2), luhuŋa 'hireling' (lu2 hun-ĝa2, + terminative -še3 'for'), ŋuruš 'male worker', ki … -ta 'from', ugulaʾek 'estate overseer' (ugula-e2; ORACC reads ugula e2 {d}inanna as 'estate overseer of Inanna', genitive + ergative -ke4 on the envelope), šu teŋ 'to receive', Gangane (MN), zal 'to pass' (zal-la), lugal-am3 'is king'. Persons: Lugal-hegal, Ur-Šulpa'e, Lu-Inanna.

Metrology (metrology.md, Ur III capacity): 9(aš) 2(barig) gur = 9 × 300 + 2 × 60 = 2,820 sila ≈ 2,820 l of dates. 3(barig) 1(ban2) = 180 + 10 = 190 sila.

**Unresolved arithmetic (obv. 3; Low).** Read as '10 workers at 3 barig 1 ban each', the wages would be 10 × 190 = 1,900 sila (6 gur 1 barig 4 ban), not 2,820. 2,820 / 190 = 14.84 — not a whole number of workers. So either 1(u) is not a count of workers (perhaps a period, e.g. 10 days/months [not verified]), or the rate refers to something else. JCS 39, 222f n. 39 discusses this tablet; not consulted. I do not force a reading.

Day: the tablet has 'u4 2(u) 2(diš) [zal]-la' = 22 days elapsed; CDLI's date field gives day 24, which does not match the ATF (catalogue slip or a different reading of the photo [not verified]). Our choice: the tablet's 22.

Year: 'mu {d}amar-{d}suen lugal-am3' = Amar-Suen 1 ('Amar-Suen is king'; CDLI wiki amar-suen_year-names). CDLI date field agrees. AS 1 ≈ 2044 BC (MC). Month gan-gan-e3 = Nippur month 9 per the CDLI date field (.09) [not re-checked against the wiki's Nippur list] (Medium-high).

Envelope: the envelope repeats the tablet text (with the -ke4 ergative on 'ugula e2 {d}inanna-ke4'), as usual for sealed envelopes; the seal is rolled on the envelope.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim (tablet and envelope). B: lemmas from live ORACC. C: place values checked; the wage line does not multiply out, recorded as unresolved. D: tablet's year; MC; day discrepancy with CDLI recorded. E: capacity with ≈ litres. F: arithmetic attempted, mismatch stated. G: CDLI date field vs ATF day noted. H: obv. 3 marked Low. No other changes.


## P209527 — Ontario 2, 404
- CDLI: https://cdli.earth/artifacts/209527
- One-line description: Ur III Umma sealed receipt of 1 sheepskin from Lu-Zabala, sealed by Nabasa the scribe, son of Ugudu (Šulgi 45, month 7).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: ROM 925.062.125 (Royal Ontario Museum, Toronto, Ontario, Canada)
- Dimensions: not given by CDLI
- Date (CDLI): Šulgi.45.07.00 (us2 year)
- Publications: Ontario 2, 404 (primary)
- Images: /workspace/sumerian-tablets/batch5/P209527/P209527.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Receipts & Transactions; Leather**
- **Confidence: High**

### Plain English
```
One sheepskin came from Lu-Zabala under the sealed document of Nabasa. The month is Min-eš, the seventh month at Umma. The year is the year after Simurrum and Lulubum were destroyed for the ninth time, the 45th year of King Šulgi. The seal names Nabasa, scribe, son of Ugudu.
```

### Transliteration (CDLI ATF)
```
&P209527 = Ontario 2, 404 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) kusz udu 
2. ki lu2-zabala{ki}-ta 
3. kiszib3 na-ba-sa2 
4. iti min-esz3 
@reverse 
$ blank space 
# seal impression 
1. mu us2-sa si-mu-ru-um{ki} lu-lu-bu{ki} a-ra2 1(u) la2 1(disz@t)-kam-asz ba-hul 
@seal 1 
1. na-ba-sa2 
2. dub-sar 
3. dumu ugu2-du6 
```

### Tentative translation
```
Obv. 1. 1 sheepskin (kuš udu),
2. from Lu-Zabala;
3. sealed document of Nabasa.
4. Month: Min-eš (Umma month 7).
Rev. (seal impression)
1. Year after: "Simurrum and Lulubum were destroyed for the 9th time" (= Šulgi 45).
Seal 1. Nabasa,
2. scribe,
3. son of Ugudu.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P209527/html, fetched 2026-12-14, curl -k; refs/oracc_P209527.html): kuš 'skin, hide', udu 'sheep', ki … -ta 'from', kišib 'sealed document', Mineš (MN), us 'to follow' (us2-sa 'year after'), ara 'times' (a-ra2 N-kam-aš 'for the N-th time'), lal 'less', hulu 'to destroy', Simurrum, Lulubum (SN), dubsar. Persons: Lu-Zabala (lu2-zabala{ki} 'man of Zabala(m)'), Nabasa, Ugudu (ugu2-du6).

Numbers: 1(u) la2 1(diš@t) = 10 − 1 = 9 (the subtractive writing of 9 in the year name; @t = the 'pointed' variant numeral sign in CDLI's notation). 

Year: 'mu us2-sa si-mu-ru-um{ki} lu-lu-bu{ki} a-ra2 1(u) la2 1-kam-aš ba-hul' = Šulgi 45 (45a, 'year after Simurrum and Lulubum were destroyed for the 9th time'; year-names.md and CDLI wiki year_names_shulgi). CDLI date field agrees. Š45 ≈ 2048 BC (MC; Šulgi 2092-2045). Month min-eš3 = Umma month 7 (wiki: 'the seventh month before Amar-Suen's 7th year') (High).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: 10 − 1 = 9 checked. D: tablet's year; MC; month number from the wiki note. E/F: single item. G: none. H: none needed. No changes after the self-check.


## P127126 — Princeton 1, 437
- CDLI: https://cdli.earth/artifacts/127126
- One-line description: Ur III Umma labor receipt: 2 workmen for 25 days carrying ER2-plants to the house of the field Lamah; foreman Lugal-kuzu; sealed by Ušmu, scribe, son of Lugal-saga (Šu-Suen 1).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: PTS 0846 (Princeton Theological Seminary, Princeton, New Jersey, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.01.00.00
- Publications: Princeton 1, 437 (primary)
- Images: /workspace/sumerian-tablets/batch5/P127126/P127126.jpg, /workspace/sumerian-tablets/batch5/P127126/P127126_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Labor & Personnel; Agriculture**
- **Confidence: High (Medium for the plant {u2}er2)**

### Plain English
```
Two workmen for 25 days carried er plants, a weed, to the house of the field Lamah. The foreman was Lugal-kuzu, and Ušmu sealed the tablet. The year is the one in which Šu-Suen became king, his 1st year. The seal names Ušmu, scribe, son of Lugal-saga.
```

### Transliteration (CDLI ATF)
```
&P127126 = Princeton 1, 437 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) gurusz u4 2(u) 5(disz)-sze3 
2. e2 a-sza3 la2-mah-sze3 
3. {u2}er2 ga6-ga2 
4. ugula lugal-ku3-zu 
5. kiszib3 usz-mu 
@reverse 
$ seal impression 
1. mu {d}szu-{d}suen lugal 
@seal 1 
1. usz-mu 
2. dub-sar 
3. dumu lugal-sa6-ga 
```

### Tentative translation
```
Obv. 1. 2 workmen (guruš) for 25 days,
2. to the house of the field Lamah,
3. carrying {u2}er2-plants (a weed);
4. foreman: Lugal-kuzu;
5. sealed document of Ušmu.
Rev. (seal impression)
1. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
Seal 1. Ušmu,
2. scribe,
3. son of Lugal-saga.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P127126/html, fetched 2026-12-14, curl -k; refs/oracc_P127126.html): ŋuruš 'male worker', ud 'day', e 'house', ašag 'field', La2-mah (tagged PN by ORACC, + terminative; here part of a field name 'field Lamah'), er 'a weed' ({u2}er2), gaŋ 'to carry' (ga6-ĝa2), ugula 'foreman', kišib, dubsar. Persons: Lugal-kuzu, Ušmu (uš-mu), Lugal-saga.

Numbers: 2 workers × 25 days (2(u) 5(diš) = 25) = 50 workdays (my arithmetic).

{u2}er2: ORACC glosses only 'a weed'; what the plant was used for (fodder, fuel, building?) is not stated [not verified] (Medium for the gloss, Low for its use).

Year: 'mu {d}šu-{d}suen lugal' = Šu-Suen 1 (CDLI wiki); date field agrees; ŠS 1 ≈ 2035 BC (MC). No month.

Prosopography (Low): the seal's father's name Lugal-saga also appears on the seal in P290246 (this batch, Umma, AS 9: Uši-an, servant of Šara, son of Lugal-saga). Lugal-saga is a common name; that Ušmu and Uši-an are brothers is only a possibility [not verified].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: 25 checked. D: tablet's year; MC. E/F: workdays; my product labelled. G: none. H: plant gloss and prosopography marked. No changes after the self-check.


## P234802 — KM 89009
- CDLI: https://cdli.earth/artifacts/234802
- One-line description: Ur III Girsu sealed receipt: 10 gur 2 barig of barley from the available stock (še niĝ2-ĝal2-la) for KA-flour, from En-ilu (ORACC: En-nelu), sealed by Guzani the scribe (Ibbi-Suen 1, month 8).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative (CDLI: "Grain received.")
- Museum no.: KM 89009 (Kelsey Museum of Archaeology, University of Michigan, Ann Arbor, USA)
- Dimensions: 41.0 x 39.0 x 15.0 mm (H x W x T)
- Date (CDLI): Ibbi-Suen.01.08.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch5/P234802/P234802.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Receipts & Transactions; Grain & Flour**
- **Confidence: Medium-high (year partly restored; flour type uncertain)**

### Plain English
```
Ten gur 2 barig of barley from the available stock, for KA flour, came from En-ilu under the sealed document of Guzani. The month is the Festival of Baba, the eighth month at Girsu. The year is the one in which Ibbi-Suen became king, his 1st year, the name partly restored. The seal names Guzani, scribe, son of a broken name.
```

### Transliteration (CDLI ATF)
```
&P234802 = KM 89009 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) 2(barig) sze gur 
2. sze nig2 gal2-la 
3. zi3 KA-sze3 
@reverse 
1. ki en-i3-lu-ta 
2. kiszib3 gu-za-ni 
$ seal impression 
3. iti ezem-{d}ba-ba6 
4. mu {d}i-bi2-[{d}suen lugal] 
@seal 1 
1. gu-za#-ni# 
2. dub-sar 
3. dumu lu2-x x 
```

### Tentative translation
```
Obv. 1. 10 gur 2 barig of barley,
2. barley of the available stock (niĝ2-ĝal2-la),
3. for KA-flour (zi3 KA);
Rev. 1. from En-ilu;
2. sealed document of Guzani.
(seal impression)
3. Month: Festival of Baba (Girsu month 8).
4. Year: "Ibbi-[Suen (became) king]" (= Ibbi-Suen 1).
Seal 1. Guzani,
2. scribe,
3. son of Lu-x x.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P234802/html, fetched 2026-12-14, curl -k; refs/oracc_P234802.html): še 'barley', gur 'unit of capacity', niŋŋala 'possessions' (niĝ2-ĝal2-la; in grain accounts 'what is on hand, available stock' — my contextual rendering, Medium), zid2.KA 'a type of flour' (+ terminative -še3 'for'), ki … -ta 'from', kišib, Ezembaba (MN), Ibbisuen (RN), dubsar. Persons: Guzani; the supplier is read en-i3-lu by CDLI and en-ne2-lu by ORACC — the same signs (NI = i3 or ne2), different readings; En-ilu vs En-nelu (Medium; I give CDLI's).

Metrology (metrology.md, Ur III capacity): 1(u) 2(barig) gur = 10 × 300 + 2 × 60 = 3,120 sila ≈ 3,120 l of barley.

zi3 KA: a flour named with the sign KA (reading undetermined; ORACC leaves it as zid2.KA 'a type of flour'). [not verified] what KA designates.

Year: 'mu {d}i-bi2-[{d}suen lugal]' — only 'mu {d}i-bi2-' survives; restored by CDLI as Ibbi-Suen 1 ('Ibbi-Suen (became) king'). The wiki lists 'mu {d}i-bi2-{d}suen lugal' as Ibbi-Suen 1b ('Ibbi-Suen is king'; year_names_ibbi-suen, fetched 2026-12-14), which fits the restoration and CDLI's date; but other year names also begin 'mu {d}i-bi2-{d}suen lugal …', so IS 1 is likely but not certain (Medium). IS 1 ≈ 2026 BC (MC; Sallaberger & Schrakamp 2015: Ibbi-Suen from 2026). Month ezem-{d}ba-ba6 'Festival of Baba' = Girsu month 8 per the CDLI date field (.08) [Girsu month table not checked; the wiki section was empty] (Medium-high).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC; CDLI/ORACC reading difference of the supplier's name noted. C: place values checked. D: year restoration discussed; MC; month source stated. E: ≈ litres. F: single item. G: name reading difference recorded. H: flour type and year restoration marked. No other changes.


## P210042 — LB 2441
- CDLI: https://cdli.earth/artifacts/210042
- One-line description: Ur III Umma debit note: ghee, lard, 94 talents of gypsum and about 10.9 gur of naga (alkali-plant) received from Ur-Šulpa'e and booked to the debit side of Ikalla's account; sealed by Ur-Šara the archivist (Amar-Suen 1).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: LB 2441 (de Liagre Böhl Collection, Netherlands Institute for the Near East, Leiden, The Netherlands)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.01.00.00
- Publications: none listed by CDLI
- Images: /workspace/sumerian-tablets/batch5/P210042/P210042.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Accounts & Balances; Raw Materials**
- **Confidence: High for quantities and booking formula; Medium for the plant naga si-e3**

### Plain English
```
Ghee, lard, 94 talents of gypsum, and 10 gur 4 barig 4 ban 5 sila of naga, an alkali plant, perhaps as grain, came from Ur-Šulpa'e and were placed on the debit of Ikalla. Ur-Šara the archivist sealed the tablet. The year is the one in which Amar-Suen became king, his 1st year.
```

### Transliteration (CDLI ATF)
```
&P210042 = LB 2441 
#atf: lang sux 
@tablet 
@obverse 
1. 1(ban2) 2(disz) i3-nun 
2. 3(barig) 1(ban2) 6(disz) 1(u) 3(disz) gin2 i3-szah2 
3. 1(gesz2) 3(u) 4(asz) gu2 im-babbar2 
4. 1(u) 4(barig) 4(ban2) 5(disz) sze naga si-e3 gur 
5. ki ur-{d}szul-pa-e3-ta 
@reverse 
1. ugu2 i3-kal-la ba-a-gar 
2. kiszib3 ur-{d}szara2 sza13-dub-ba 
$ blank space 
3. mu {d}amar-{d}suen lugal
```

### Tentative translation
```
Obv. 1. 1 ban 2 sila of ghee (i3-nun),
2. 3 barig 1 ban 6 sila 13 (capacity) shekels of lard (i3-šah2),
3. 94 talents of gypsum (im-babbar2),
4. 10 gur 4 barig 4 ban 5 sila of naga si-e3 (alkali plant) grain(?),
5. from Ur-Šulpa'e,
Rev. 1. were placed on the debit (ugu2) of Ikalla.
2. Sealed document of Ur-Šara, the archivist (ša13-dub-ba).
3. Year: "Amar-Suen (became) king" (= Amar-Suen 1).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P210042/html, fetched 2026-12-14, curl -k; refs/oracc_P210042.html): inun 'ghee, clarified butter' (i3-nun), išah 'lard' (i3-šah2), giŋ 'shekel', gun 'talent', imbabbar 'gypsum' (im-babbar2), naŋasiʾe 'a plant' (naga si-e3), še 'barley/grain', gur, ugu 'first section of a balanced account, capital' (ugu2 PN ba-a-ĝar 'placed on PN's debit'), ŋar 'to place', kišib, bisaŋdubak 'archivist' (ša13-dub-ba). Persons: Ur-Šulpa'e, Ikalla, Ur-Šara.

Metrology (metrology.md, Ur III): capacity 1 gur = 5 barig = 300 sila; 1 barig = 6 ban2 = 60 sila; 1 ban2 = 10 sila; 1 sila ≈ 1 l; capacity shekel gin2 = 1/60 sila. Weight 1 talent (gu2) ≈ 30 kg.
- Ghee: 10 + 2 = 12 sila ≈ 12 l.
- Lard: 180 + 10 + 6 = 196 sila + 13/60 sila ≈ 196.2 l.
- Gypsum: 1(geš2) 3(u) 4(aš) gu2 = 60 + 30 + 4 = 94 talents ≈ 2,820 kg (place value: geš2 = 60).
- naga: 10 × 300 + 4 × 60 + 4 × 10 + 5 = 3,285 sila ≈ 3,285 l.

naga si-e3 (Medium): ORACC 'a plant'; naga is the alkali plant (saltwort) used for soap/cleaning and in tanning and textile work — general knowledge, the specific 'si-e3' qualifier is [not verified]; 'še' before it may mean the plant's seeds/grain or a grain-measure context (Low).

ugu2 PN ba-a-ĝar: the standard Umma booking phrase: goods supplied 'were placed on the debit (capital) of PN' — i.e. Ikalla is charged with them in his balanced account (ORACC ugu 'first section of a balanced account, capital') (High).

Year: 'mu {d}amar-{d}suen lugal' = Amar-Suen 1 (CDLI wiki amar-suen_year-names: 'Amar-Suen (became) king'); CDLI date agrees; AS 1 ≈ 2044 BC (MC). No month.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: place values checked (1(geš2) 3(u) 4(aš) = 94). D: tablet's year; MC. E: capacity and weight with modern values. F: no total. G: none. H: naga si-e3 marked. No changes after the self-check.


## P115676 — MVN 09, 033
- CDLI: https://cdli.earth/artifacts/115676
- One-line description: Ur III Girsu inventory of the plow cattle and donkeys "standing" (on duty) with four plow teams of the goddess Ninmar's temple (team leaders Lu-Ĝešpa'e, Ur-Ištaran, Lu-Ninsun, Ur-niĝ; foreman Lugal-engar; supervisor the sanga of Ninmar), with animals replaced by the farmers noted (Amar-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: EAH 00034 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.02.00.00 (us2 year)
- Publications: MVN 9, 33 (primary); EBH p. 376: EAH 34 (history)
- Images: /workspace/sumerian-tablets/batch5/P115676/P115676.jpg, /workspace/sumerian-tablets/batch5/P115676/P115676_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Livestock; Agriculture (plow teams); Temple administration**
- **Confidence: Medium (counts and structure High; the 'su-ga engar' and 'sag X-še3' notations Low-medium)**

### Plain English
```
Plow cattle and donkeys standing on duty are listed for four teams of Ninmar’s temple: Lu-Ĝešpa'e, Ur-Ištaran, Lu-Ninsun, and Ur-niĝ. Some animals were replaced by the farmers, and a few countings as heads are uncertain. The foreman was Lugal-engar, and the supervisor was the temple administrator of Ninmar. The year is the year after Amar-Suen became king, his 2nd year.
```

### Transliteration (CDLI ATF)
```
&P115676 = MVN 09, 033 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) ab2-mah2 3(disz) gu4-gesz 
2. 2(disz) gu4 amar ga 
3. 1(disz) gu4-gesz su-ga engar sag ab2-mah2-sze3 
4. 1(disz) gu4 1(disz) su-ga engar 
5. gub-ba-am3 
6. lu2-{d}gesz-pa-e3 
7. 4(disz) gu4-gesz 
8. 1(disz) gu4-gesz su-ga engar 
9. gub-ba-am3 
10. ur-{d}isztaran 
11. 5(disz) ansze 1(disz) dur3 
12. 2(disz) ansze sag dur3 1(disz)-sze3 
13. 1(disz) dur3 amar ga 1(disz) 
14. 1(disz) dur3 szu-gi4 1(disz) 
15. 1(disz) ansze sag dur3-sze3 
16. 1(disz) ansze su-ga engar sag dur3 1(disz)-sze3 
$ blank space 
17. gub-ba-am3 
@reverse 
1. lu2-{d}nin-sun2 
2. 1(disz) ab2-mah2 2(disz) gu4-gesz 
3. 1(disz) gu4 amar ga 
4. 2(disz) gu4-gesz su-ga engar 
5. 1(disz) gu4-gesz su-ga engar nu-banda3-gu4 
6. u3 dub-sar gu4 1(disz) sag-gu4 2(disz)-sze3 
7. gub-ba-am3 
8. ur-nig2 
$ blank space 
9. ugula lugal-engar 
$ blank space 
10. gu4 apin gub-ba 
11. {d}nin-mar{ki}-ka 
12. ugula sanga {d}nin-mar{ki} 
$ blank space 
13. mu us2-sa {d}amar-{d}suen lugal 
@left 
1. lugal-engar 
```

### Tentative translation
```
Obv. 1. 2 mature (milk) cows (ab2-mah2), 3 adult (plow) oxen (gu4-ĝeš),
2. 2 suckling calves (gu4 amar ga),
3. 1 adult ox, replaced by the farmer (su-ga engar), (counted) as a head of mature cow(?),
4. 1 ox, 1 replaced by the farmer:
5. they are standing (on duty) (gub-ba-am3) —
6. Lu-Ĝešpa'e.
7. 4 adult oxen,
8. 1 adult ox, replaced by the farmer:
9. standing —
10. Ur-Ištaran.
11. 5 donkeys (anše), 1 young male donkey (dur3),
12. 2 donkeys (counted) as head(s) of 1 young male donkey(?),
13. 1 suckling young donkey: 1;
14. 1 old (šu-gi4) young male donkey: 1;
15. 1 donkey as a head of young male donkey(?);
16. 1 donkey replaced by the farmer, as head of 1 young male donkey(?):
17. standing —
Rev. 1. Lu-Ninsun.
2. 1 mature cow, 2 adult oxen,
3. 1 suckling calf,
4. 2 adult oxen replaced by the farmer,
5. 1 adult ox replaced by the farmer, the ox-captain (nu-banda3-gu4)
6. and the scribe; ox: 1, (counted) as 2 head of oxen(?):
7. standing —
8. Ur-niĝ.
9. Foreman (ugula): Lugal-engar.
10. Plow oxen (gu4 apin) standing (on duty)
11. of Ninmar;
12. supervisor (ugula): the sanga (temple administrator) of Ninmar.
13. Year after: "Amar-Suen (became) king" (= Amar-Suen 2).
Left edge 1. Lugal-engar.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P115676/html, fetched 2026-12-14, curl -k; refs/oracc_P115676.html): ab 'cow' + mah 'mature, milk-producing (of cows)' (ab2-mah2), gud 'ox', gudapin 'plow ox' (gu4 apin), ŋeš 'tree' (in gu4-ĝeš, conventionally 'adult/yoke ox'), amar 'young', ga 'milk', sug 'to replace' (su-ga), engar 'farmer', saŋ 'head', anše 'equid, donkey', dur 'young male donkey' (dur3), šugi 'senior, old' (šu-gi4), gub 'to stand' (gub-ba-am3 'they are standing/assigned'), nubanda 'overseer' (nu-banda3-gu4 'ox-captain'), dubsar 'scribe', ugula 'foreman, supervisor', saŋŋa 'chief administrator of a temple household' (sanga), Ninmar (DN), us 'to follow' (us2-sa). Persons: Lu-Ĝešpa'e, Ur-Ištaran, Lu-Ninsun, Ur-niĝ, Lugal-engar.

Notations (Low-medium): 'su-ga engar' = 'replaced by the farmer' (ORACC sug 'to replace'): animals the plowman supplied to replace lost ones [interpretation not verified]. 'sag X N-še3' = literally 'to/as N head(s) of X' — I take it as 'counted as (equivalent to) N head of X' (e.g. two donkeys counted as one young male donkey); this is a guess from the wording [not verified]. Rev. 5-6 ('the ox-captain and the scribe') are ambiguous: the replacement may have been made by the ox-captain and the scribe, or they may be the users of the ox (Low).

Counts (my sums; no totals on the tablet): cattle — team 1: 2 + 3 + 2 + 1 + 1 (+1 replaced?) ; team 2: 4 + 1; team 4: 1 + 2 + 1 + 2 + 1 (+1?). Because line 4 ('1 gu4 1 su-ga engar') and rev. 6 ('gu4 1 sag-gu4 2-še3') can be read as one or two animals, I do not give firm totals.

Year: 'mu us2-sa {d}amar-{d}suen lugal' = Amar-Suen 2 (CDLI wiki amar-suen_year-names 2b, 'year after: Amar-Suen (became) king'); CDLI date field agrees. AS 2 ≈ 2043 BC (MC). No month.

Ninmar: goddess of the Lagaš state (temple at Gu'aba); 'gu4 apin … {d}nin-mar{ki}-ka' = plow oxen of (the household of) Ninmar, under her sanga (High for the reading; Ninmar's temple location [not verified this session]).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: numbers checked line by line; totals not asserted because two lines are ambiguous. D: tablet's year (AS 2b, us2-sa form) identified; MC. E: head counts. F: no tablet totals; my partial sums qualified. G: none found. H: replacement and 'sag … -še3' notations marked Low-medium. No other changes.


## P112477 — L'uomo 58
- CDLI: https://cdli.earth/artifacts/112477
- One-line description: Ur III Umma one-day list of barley-grits (dabin) allotments to about 35 named persons, grouped under supervisors (ki PN), with a total of 3 gur 1 barig [x] 9 sila; day 6, month 12, Ibbi-Suen 2 (year the en of Inanna was chosen by omen). The preserved entries do not add up to the total.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: Michail — (private collection of Louise Michail, Milan, Italy)
- Dimensions: not given by CDLI
- Date (CDLI): Ibbi-Suen.02.12.06
- Publications: L'uomo 58 (primary)
- Images: /workspace/sumerian-tablets/batch5/P112477/P112477.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Rations & Allotments**
- **Confidence: Medium (entries and date High; the total does not match — see notes)**

### Plain English
```
On day 6, barley grits were allotted to named people, grouped under supervisors. Many amounts are 3 sila. The written total is 3 gur 1 barig, with the ban broken, and 9 sila, and the preserved entries do not add up to it. The month is Dumuzi, the twelfth month at Umma. The year is the one in which the priest of Inanna was chosen by the omen kid, the 2nd year of King Ibbi-Suen.
```

### Transliteration (CDLI ATF)
```
&P112477 = L’uomo 58 
#atf: lang sux 
@tablet 
@obverse 
1. 2(disz) zi3 gu2-na inim-{d}utu 
2. 2(ban2) 6(disz) 1/2(disz) sila3 lu2-{d}utu 
3. 1(u) 1(disz) a-a-kal-la 
4. 3(ban2) 6(disz) sila3 sza3-e2-nig2-di-du10 
5. ki mu-ni 
6. 7(disz) sila3 lugal-inim-du10-ga 
7. 9(disz) sila3 lugal-e2-mah 
8. ki lugal-a2-zi-da 
9. 3(disz) nin-mu-uszurx(|LAL2.TUG2|)?-mu 
10. 2(ban2) 9(disz) sila3 ARAD2-{d}szul-pa-e3 
11. 3(disz) nin-da-ge-si 
12. 3(disz) nam-tur 
13. 3(disz) mu#-[...] 
14. 3(disz) ARAD2-{d}[...] 
15. 3(disz) i-ku-[x]-ra# 
16. 3(disz) nin-[x]-kal 
17. 3(disz) nin-e2#-gal-e 
18. 3(disz) nin-[x?]-ezem 
19. 3(disz) ARAD2-{d}utu 
20. 2(ban2) 9(disz) sila3 ARAD2-{d}suen 
21. 3(disz) ARAD2-ge6-par4 
22. 3(disz) ARAD2-{d}dumu-zi 
23. 2(ban2) 9(disz) sila3 szu-esz18-dar 
24. 3(disz) masz2-da3 
25. ki a-gu 
26. 2(barig) 1(ban2) 6(disz) sila3 ab-ba-gi-na 
@reverse 
1. ki ni2-a-ni 
2. 1(u) ur-{d}ma-mi 
3. ki usz-mu 
4. 3(disz) a2-[...] 
5. 3(disz) a-gu-gu 
6. ki {d}ama?-i3-zu 
7. 1(disz) szesz-a-ni 
8. 3(ban2) 8(disz) sila3 ur-ge6-par4 
9. 9(disz) sila3 lu2-dingir-ra 
10. 3(ban2) 9(disz) sila3 lugal-e2-mah# 
11. ki nam#-x 
12. 3(disz) {d}szara2-[...] 
13. ki lugal-za3-mu#? 
$ blank space 
14. szunigin 3(asz) 1(barig) [x] 9(disz) sila3 dabin gur 
15. u4 6(disz)-kam 
16. iti {d}dumu-zi 
17. mu en {d}inanna masz2-e i3-pa3 
```

### Tentative translation
Numbers without a unit are sila of barley grits (the unit is written only on some lines).
```
Obv. 1. 2 (sila) of gu2-na flour(?): Inim-Utu;
2. 2 ban 6½ sila: Lu-Utu;
3. 10: Ayakalla;
4. 3 ban 6 sila: Šag-e-niĝdidu;
5. at (the charge of) Muni.
6. 7 sila: Lugal-inimduga;
7. 9 sila: Lugal-emah;
8. at Lugal-azida.
9. 3: Nin-mu-ušur-mu(?);
10. 2 ban 9 sila: Arad-Šulpa'e;
11. 3: Nin-dagesi;
12. 3: Namtur;
13. 3: Mu-[...];
14. 3: Arad-[...];
15. 3: Iku-[x]-ra;
16. 3: Nin-[x]-kal;
17. 3: Nin-egale;
18. 3: Nin-[x]-ezem;
19. 3: Arad-Utu;
20. 2 ban 9 sila: Arad-Suen;
21. 3: Arad-ĝipar;
22. 3: Arad-Dumuzi;
23. 2 ban 9 sila: Šu-Eštar;
24. 3: Mašda;
25. at Agu.
26. 2 barig 1 ban 6 sila: Abba-gina,
Rev. 1. at Ni'ani.
2. 10: Ur-Mami,
3. at Ušmu.
4. 3: A-[...];
5. 3: Agugu,
6. at Ama-izu(?).
7. 1: Šešani;
8. 3 ban 8 sila: Ur-ĝipar;
9. 9 sila: Lu-dingira;
10. 3 ban 9 sila: Lugal-emah,
11. at Nam-x.
12. 3: Šara-[...],
13. at Lugal-zamu(?).
14. Total: 3 gur 1 barig [x ban] 9 sila of barley grits.
15. 6th day.
16. Month: Dumuzi (Umma month 12).
17. Year: "the en of Inanna was chosen by the omen kid" (= Ibbi-Suen 2).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P112477/html, fetched 2026-12-14, curl -k; refs/oracc_P112477.html): dabin 'semolina, barley grits', zid 'flour' + gun 'load' (zi3 gu2-na in line 1 — perhaps 'flour of the (tribute) load'; Low), sila, gur, ki 'place' (ki PN 'at/with PN', closing each group), šuniŋin 'total', ud 'day', itud, Dumuzid (MN), en 'priest(ess)', Inanak (DN), maš 'goat' (maš2-e 'by the (omen) kid'), pad 'to choose' (i3-pa3), mašda 'gazelle' (ORACC lemmatizes maš2-da3 in obv. 24 as the noun 'gazelle'; here it is a personal name in a name list, Mašda — Medium). About 35 personal names as ORACC PN lemmas; several are damaged.

Metrology (metrology.md, Ur III capacity): 1 gur = 5 barig = 300 sila; 1 barig = 6 ban2 = 60 sila; 1 ban2 = 10 sila; 1 sila ≈ 1 l.

**Total does not match (my arithmetic; High that it does not).** Adding every preserved entry (taking bare numbers as sila): 2 + 26½ + 11 + 36 + 7 + 9 + 3 + 29 + 9×3 + 29 + 3 + 3 + 29 + 3 + 136 + 10 + 3 + 3 + 1 + 38 + 9 + 39 + 3 = 459½ sila (≈ 1 gur 2 barig 3 ban 9½ sila). The stated total is 3 gur 1 barig [x ban] 9 sila = 969-1,019 sila — about twice as much. Possibilities: entries lost from the edges or not transliterated by CDLI; bare numbers meaning a larger unit on some lines (unlikely); or the total covering more than this list. Not resolved [not verified on the photo]. Line 1 (zi3 gu2-na) may be a different commodity and should perhaps be excluded (which does not fix the mismatch).

Year: 'mu en {d}inanna maš2-e i3-pa3' = short form of Ibbi-Suen 2b ('mu en-{d}inanna unu{ki} maš2-e i3-pa3', '(Ibbi-Suen) chose by means of the omens the en-priest of Inanna in Uruk'; CDLI wiki year_names_ibbi-suen, fetched 2026-12-14). CDLI date field agrees. IS 2 ≈ 2025 BC (MC; Ibbi-Suen from 2026). Month {d}dumu-zi = Umma month 12 (wiki's ordered Umma list) (High).

Ayakalla (obv. 3) receives only 10 sila here — not the governor of P210437 (a common name) (Medium-high).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC; mašda as PN noted. C: place values checked. D: tablet's year wording identified (IS 2b short form); MC; month from ordered list. E: capacity units explained. F: total recomputed — mismatch documented, not explained away. G: none. H: zi3 gu2-na and the mismatch marked. No other changes.


## P145781 — TCS 1, 346
- CDLI: https://cdli.earth/artifacts/145781
- One-line description: Ur III Drehem letter-receipt: 4 assorted sheep and goats from Wawati and Lalum taken over by Duga, with the epistolary clause "who, like my brother, would turn (it) back?"; sealed by Duga, scribe, son of Lu-Ninĝirsu, shepherd of the nagabtum — the same seal as on P135119 in this batch (Šu-Suen 1, month 8).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Letter
- Museum no.: YBC 01726 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.01.08.00
- Publications: TCS 1, 346 (primary); Michalowski, Letters (from Early Mesopotamia) 217 (history)
- Images: /workspace/sumerian-tablets/batch5/P145781/P145781.jpg, /workspace/sumerian-tablets/batch5/P145781/P145781_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Letters; Livestock**
- **Confidence: High for the transaction and date; Medium for the sense of the 'a-ba šeš-mu-gin7' clause**

### Plain English
```
Duga took over 4 mixed sheep and goats from Wawati and Lalum. The tablet adds: who, like my brother, would turn it back? The month is Šu-ešša, the eighth month at Drehem. The year is the one in which Šu-Suen became king, his 1st year. The seal names Duga, scribe, son of Lu-Ninĝirsu, shepherd of the nagabtum.
```

### Transliteration (CDLI ATF)
```
&P145781 = TCS 1, 346 
#atf: lang sux 
@tablet 
@obverse 
1. 4(disz) udu masz2 hi-a 
2. ki wa-wa-ti 
3. u3 la-lum-ta 
4. du11-ga i3-dab5 
5. a-ba szesz-mu-gin7 
6. na-mi-gur-re 
7. iti szu-esz5-sza 
8. mu {d}szu-{d}suen lugal 
@seal 1 
1. du11-ga dub-sar 
2. dumu lu2-{d}nin-gir2-su 
3. sipa na-gab2-tum 
```

### Tentative translation
```
Obv. 1. 4 sheep and goats, assorted (udu maš2 hi-a),
2. from Wawati
3. and Lalum
4. Duga took over (i3-dab5).
5. Who, like my brother,
6. would turn it back (na-mi-gur-re)?
7. Month: Šu-ešša (Drehem month 8).
8. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
Seal 1. Duga, scribe,
2. son of Lu-Ninĝirsu,
3. shepherd of the nagabtum.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P145781/html, fetched 2026-12-14, curl -k; refs/oracc_P145781.html): udu 'sheep', maš 'goat' (maš2), hi 'to mix' (hi-a 'assorted'), ki … -ta 'from', u 'and', dab 'to take, hold' (i3-dab5 'took over'), aba 'who?', šeš 'brother' (šeš-mu-gin7 'like my brother'), gur 'to turn, return' (na-mi-gur-re, analysed by ORACC as na-mu-i-gur-e: negative/affirmative modal na- + ventive + 3sg), Šueša (MN), Šusuen, dubsar, sipad 'shepherd', nagabtum (queried by ORACC: 'stockyard?, a place for fattening livestock?'). Persons: Wawati, Lalum, Duga, Lu-Ninĝirsu.

The 'a-ba šeš-mu-gin7 na-mi-gur-re' clause (Medium): this formula closes a group of Drehem documents that look like receipts but are framed as letters (hence CDLI genre 'Letter' and inclusion in Michalowski's Letters, no. 217). Literally 'Who, like my brother, will (not) turn (it) back?' — the modal na- can be negative or affirmative, so the clause may mean 'no one will contest/reverse this (transfer)' or 'who would refuse it, as my brother (does not)?'. I have not consulted Michalowski's discussion [not verified]; I give the literal sense only.

Same seal as P135119: the seal legend 'du11-ga dub-sar / dumu lu2-{d}nin-gir2-su / sipa na-gab2-tum' is identical in P135119 (TRU 355, Drehem, ŠS 2 month 1), where Duga also appears as a conveyor. Two months later in the cycle, the same scribe is active (High from the texts).

Number: 4(diš) = 4.

Year: 'mu {d}šu-{d}suen lugal' = Šu-Suen 1 (CDLI wiki); date agrees; ŠS 1 ≈ 2035 BC (MC). Month šu-eš5-ša = Drehem month 8 per CDLI date field (.08) (Medium-high; numbered table not re-checked).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: 4 checked. D: tablet's year; MC; month source stated. E/F: n/a. G: two possible senses of the modal na- recorded. H: clause meaning marked Medium/[not verified]. Change after self-check: cross-reference to P135119 (same seal) added to both.


## P135897 — TUT 303
- CDLI: https://cdli.earth/artifacts/135897
- One-line description: Ur III Girsu sealed receipt: 1 royal gur of E2-A bitumen from Aki the merchant, for caulking boats, sealed by Lu-girizal, chief lamentation-priest (gala-mah) of Baba, to be booked to Ur-DUN's debit (Amar-Suen 3).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: VAT 02591 (Vorderasiatisches Museum, Berlin, Germany)
- Dimensions: not given by CDLI
- Date (CDLI): Amar-Suen.03.00.00
- Publications: TUT 303 (primary); SVS 1/1, 303 (history); OrAnt 13, p. 210 (collation)
- Images: /workspace/sumerian-tablets/batch5/P135897/P135897.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Receipts & Transactions; Raw Materials; Boats**
- **Confidence: High (Medium for the bitumen qualifier E2-A)**

### Plain English
```
One royal gur of E-A bitumen, the qualifier uncertain, came from Aki the merchant, under the seal of Lu-girizal, chief lamentation priest of Baba, for caulking boats, to be placed on the debit of Ur-DUN. The year is the one in which the throne of Enlil was made, the 3rd year of King Amar-Suen. The seal names Lu-girizal, son of Alla.
```

### Transliteration (CDLI ATF)
```
&P135897 = TUT 303 
#atf: lang sux 
@tablet 
@obverse 
1. 1(asz) esir2 E2-A gur lugal 
2. ki# a-ki dam-gar3-ta 
3. kiszib3 lu2-giri17-zal gala-mah 
@reverse 
1. ma2 du8-a 
2. ugu2 ur-dun ga2-ga2-dam 
3. mu {gesz}gu-za {d}en-lil2-la2 ba-dim2 
@seal 1 
1. lu2-giri17-zal
2. gala-mah 
3. {d}ba-ba6
4. dumu al-la 
```

### Tentative translation
```
Obv. 1. 1 gur, royal (measure), of E2-A bitumen (esir2 E2-A),
2. from Aki, the merchant;
3. sealed document of Lu-girizal, the chief lamentation-priest (gala-mah).
Rev. 1. (For) caulking (du8-a) boats;
2. to be placed on the debit (ugu2) of Ur-DUN.
3. Year: "the throne of Enlil was made" (= Amar-Suen 3).
Seal 1. Lu-girizal,
2. chief lamentation-priest
3. of Baba,
4. son of Alla.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P135897/html, fetched 2026-12-14, curl -k; refs/oracc_P135897.html): esir 'bitumen, pitch' (esir2), eʾa 'a qualification of bitumen' (E2-A; ORACC gives no more), gur, lugal (gur lugal 'royal gur'), damgar 'merchant', kišib, galamah 'chief lament singer' (gala-mah), ma 'boat', du 'to caulk' (du8-a), ugu 'first section of a balanced account' (ugu2 PN 'debit of PN'), ŋar 'to place' (ĝa2-ĝa2-dam 'is to be placed'), guza 'throne', dim 'to make', Baʾu (DN, Baba). Persons: Aki, Lu-girizal, Alla, Ur-DUN (DUN unread).

Metrology: 1 gur (royal) = 300 sila ≈ 300 l (metrology.md; 'gur lugal' is the standard Ur III gur). Bitumen measured by capacity — so it is liquid/soft bitumen for caulking (Medium).

Grammar: ĝa2-ĝa2-dam = ĝar (marû reduplicated ĝa2-ĝa2) + -ed- + copula: 'it is to be placed' (prospective; grammar.md) (Medium-high).

Notable: a high temple cult official (the gala-mah of Baba, Girsu's chief goddess) seals for a bitumen purchase from a merchant, showing temple officials acting in economic transactions (as the text says; broader conclusions [not verified]).

Year: 'mu {ĝeš}gu-za {d}en-lil2-la2 ba-dim2' = Amar-Suen 3 (short form of 3b; CDLI wiki); CDLI date agrees; AS 3 ≈ 2042 BC (MC). No month. The tablet was collated (OrAnt 13, p. 210, per CDLI); the collation was not consulted.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: 1 gur. D: tablet's year; MC. E: royal gur ≈ 300 l. F: n/a. G: none. H: E2-A and Ur-DUN marked. No changes after the self-check.


## P117414 — MVN 13, 641
- CDLI: https://cdli.earth/artifacts/117414
- One-line description: Ur III Drehem balanced account (niĝ2-ka9-ak) of Ur-Baba for cattle: oxen and cows driven from the remainder of the nagabtum, at Girsu, etc., each with the sealed document of the receiver (incl. Ahuni son of the grand vizier, Lu-Nanna the general, Bak-iliya the musician); expended (zi-ga) and 16 animals still on hand (Šulgi 47, month 5).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: FLP 0518 (Free Library of Philadelphia, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šulgi.46.12.-- ?, Šulgi.47.05.00 (us2 year)
- Publications: MVN 13, 641 (primary)
- Images: /workspace/sumerian-tablets/batch5/P117414/P117414.jpg, /workspace/sumerian-tablets/batch5/P117414/P117414_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Livestock; Accounts & Balances**
- **Confidence: Medium (numbers partly restored; the expenditure line is an editorial supplement)**

### Plain English
```
This cattle account of Ur-Baba is partly broken. Forty-seven oxen and 20 cows were driven from the remainder at the nagabtum, and 18 cows and 13 oxen came in Girsu from Namhani, a subtotal of 98. Another broken group totals 65. The expended numbers, 81 oxen and 82 cows, are supplied where the tablet is broken. Sixteen animals are still on hand: 3 two-year-old cows and 13 three-year-old oxen. The month is the Festival of Ninazu, the fifth month at Drehem. The year is the year after Kimaš was destroyed, the 47th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P117414 = MVN 13, 641 
#atf: lang sux 
@tablet 
@obverse 
1. 4(u) 7(disz) gu4 
2. 2(u) ab2 
3. ib2-tak4-ta na-gab2-tum-ta ra-a 
4. kiszib3 ur-{d}ba-ba6 
5. 1(u) 8(disz) ab2 
6. 1(u) 3(disz) gu4 
7. sza3 gir2-su{ki} 
8. ki nam-ha-ni dub-sar-ta 
9. kiszib3 ARAD2-dam dumu-na 
10. 1(gesz2) 3(u) 8(disz) 
11. [...]-ta 
12. [4(u) 4(disz)] ab2 
13. [2(u) 1(disz)] gu4 
14. 1(gesz2) 5(disz) 
15. [iti sze]-sag11-ku5 
16. [...]-kam 
@reverse 
1. [kiszib3 a]-hu-ni dumu sukkal-mah 
2. [x] lu2-{d}nanna szagina 
3. [...] ba-ak-i3-li2-a nar 
4. [...] {d}szara2-kam 
5. <1(gesz2) 2(u) 1(disz)> gu4 1(gesz2) 2(u) 2(disz) ab2 
6. zi-ga 
7. 3(disz) ab2 mu 2(disz) 
8. 1(u) 3(disz) gu4 mu 3(disz) 
9. 1(u) 6(disz) 
10. gub-ba-am3 
$ 1 line blank 
11. nig2-ka9-ak ur-{d}ba-ba6 
12. iti ezem-{d}nin-a-zu 
13. mu us2-sa ki-masz{ki} ba-hul 
```

### Tentative translation
```
Obv. 1. 47 oxen,
2. 20 cows,
3. driven (ra-a) from the remainder (ib2-tak4), from the nagabtum;
4. sealed document of Ur-Baba.
5. 18 cows,
6. 13 oxen,
7. in Girsu,
8. from Namhani the scribe;
9. sealed document of Aradam, his son.
10. (Subtotal:) 98.
11. [...] from [...]:
12. [44] cows,
13. [21] oxen,
14. (subtotal:) 65;
15. [month Še]-sag-ku (Drehem month 12),
16. [... day x];
Rev. 1. [sealed document of A]huni, son of the grand vizier (sukkal-mah);
2. [x] Lu-Nanna, the general (šagina);
3. [...] Bak-iliya, the musician (nar);
4. [...] of Šarakam (?).
5. <81> oxen, <82> cows (numbers supplied by the editor)
6. expended (zi-ga).
7. 3 cows, 2 years old (mu 2),
8. 13 oxen, 3 years old (mu 3):
9. 16
10. are standing (on hand) (gub-ba-am3).
11. Account of Ur-Baba.
12. Month: Festival of Ninazu (Drehem month 5).
13. Year after: "Kimaš was destroyed" (= Šulgi 47).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P117414/html, fetched 2026-12-14, curl -k; refs/oracc_P117414.html): gud 'ox', ab 'cow', ibtag 'remainder' (ib2-tak4), nagabtum (queried 'stockyard?'), rah 'to beat, (drive)' (ra-a), kišib, šag 'in' (ša3 Ĝirsu), dubsar, dumu, sukkalmah 'an official' (grand vizier), šakkanak 'general, governor-general' (šagina), nar 'musician', ziga 'expenditure', gub 'to stand' (gub-ba-am3), niŋkas 'account', Ezemšesagkud and Ezemninazuk (MNs), Kimaš. Persons: Ur-Baba, Namhani, Aradam, Ahuni (restored), Lu-Nanna, Iliya (in ba-ak-i3-li2-a, Bak-iliya — reading Medium), Šarakam (ORACC PN; '{d}šara2-kam' could also be 'of Šara').

Numbers and place values: 4(u) 7(diš) = 47; 2(u) = 20; 1(u) 8(diš) = 18; 1(u) 3(diš) = 13; 1(geš2) 3(u) 8(diš) = 60 + 30 + 8 = 98 = 47 + 20 + 18 + 13 ✓ (High). 1(geš2) 5(diš) = 65 = [44] + [21] (both restored, so this only shows the restorations are consistent). Oxen 47 + 13 + 21 = 81; cows 20 + 18 + 44 = 82 — exactly CDLI's supplied rev. 5 '<1(geš2) 2(u) 1(diš)> gu4 1(geš2) 2(u) 2(diš) ab2'. The angle brackets mean these figures are not on the tablet; they were evidently computed by the editor from the entries (and depend on the restored 44/21). So they do not independently confirm anything (Medium).

Structure (Low-medium): whether obv. 1 – rev. 4 are receipts or expenditures is not clear from the surviving text; rev. 5-6 call the summed animals 'expended', and 16 more (3 cows 'mu 2', 13 oxen 'mu 3') remain 'standing'. 'mu 2 / mu 3' I take as the animals' age (2-year-old, 3-year-old) — standard in cattle accounts [not verified].

Notable people: the sealing officials include a son of the sukkal-mah (grand vizier) and a šagina (general), i.e. high-ranking recipients of cattle (High that the text names them; their roles in the transaction [not verified]).

Year: 'mu us2-sa ki-maš{ki} ba-hul' = Šulgi 47 (47a; year-names.md; CDLI wiki year_names_shulgi). Month ezem-{d}nin-a-zu = Drehem month 5 (CDLI field .05). The month še-sag11-ku5 in obv. 15 (month 12) belongs to the previous year (CDLI: Š46.12?), so the account spans Š46.12 – Š47.05. Š47 ≈ 2046 BC (MC).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: place values checked (geš2 = 60). D: tablet's year; both months placed; MC. E: head counts and ages. F: subtotal 98 exact; the 65 and the rev. 5 totals shown to depend on restorations/editorial supplement. G: none. H: structure and ages marked. Change after self-check: noted that rev. 5's figures are an editorial supplement equal to the entry sums, not an independent check.


## P128834 — SACT 1, 079
- CDLI: https://cdli.earth/artifacts/128834
- One-line description: Ur III Drehem receipt for dead wild and hybrid animals — a mountain sheep, a she-goat sired by a wild goat, hybrid suckling lamb and kid, a gazelle, 3 gazelle fawns and a bear — from Lu-dingira, received by Ur-nigar on day 25 (Šulgi 48, month 12).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: SMUI 1913.14.0593 (Spurlock Museum, University of Illinois, Urbana-Champaign, Illinois, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šulgi.48.12.25
- Publications: SACT 1, 79 (primary)
- Images: /workspace/sumerian-tablets/batch5/P128834/P128834.jpg, /workspace/sumerian-tablets/batch5/P128834/P128834_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Livestock; Wild animals; Receipts & Transactions**
- **Confidence: High (Medium for the restored obv. 4)**

### Plain English
```
On day 25 Ur-nigar received dead animals from Lu-dingira: 1 mountain sheep, 1 she-goat born of a wild goat, 1 suckling lamb born of a mountain sheep, 1 suckling kid whose sire is broken, 1 gazelle, 3 gazelle fawns, and 1 bear. The month is Še-sag-ku, the twelfth month at Drehem. The year is the one in which Harši and Kimaš were destroyed, the 48th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P128834 = SACT 1, 079 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) udu hur-sag 
2. 1(disz) ud5 a-dara4 
3. 1(disz) sila4 ga a udu hur-sag 
4. 1(disz) masz2 ga a [dara4 hur-sag?] 
5. 1(disz) masz-da3 
6. 3(disz) amar masz-da3 
@reverse 
1. 1(disz) az 
2. ba-usz2 u4 2(u) 5(disz)-kam 
3. ki lu2-dingir-ra-ta 
4. ur-nigar{gar} 
5. szu ba-ti 
6. iti sze-sag11-ku5 
7. mu ha-ar-szi{ki} ki-masz{ki} ba-hul 
```

### Tentative translation
```
Obv. 1. 1 mountain sheep (udu hur-saĝ),
2. 1 she-goat (ud5), offspring of a wild goat (a dara4),
3. 1 suckling lamb, offspring of a mountain sheep,
4. 1 suckling kid, offspring of [a mountain wild goat?],
5. 1 gazelle (maš-da3),
6. 3 gazelle fawns (amar maš-da3),
Rev. 1. 1 bear (az),
2. dead (ba-uš2), day 25;
3. from Lu-dingira
4. Ur-nigar
5. received.
6. Month: Še-sag-ku (Drehem month 12).
7. Year: "Harši (and) Kimaš were destroyed" (= Šulgi 48).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P128834/html, fetched 2026-12-14, curl -k; refs/oracc_P128834.html): udu 'sheep' + hursaŋ 'mountain' (mountain/wild sheep), uzud '(female) goat' (ud5), a 'semen' (= offspring of), durah 'wild goat' (dara4), sila 'lamb' (sila4), ga 'milk' (suckling), maš 'goat' (maš2), mašda 'gazelle' (maš-da3), amar 'young', az 'bear', uš 'to die', ud 'day', ki … -ta, šu teŋ 'to receive', Ezemšesagkud (MN), Harši, Kimaš. Persons: Lu-dingira, Ur-nigar (Urniŋarak).

Numbers: 1 + 1 + 1 + 1 + 1 + 3 + 1 = 9 animals (my sum; no total on the tablet). Day 2(u) 5(diš) = 25.

Bear (az): ORACC lemmatizes az as 'bear' (High for the lemma). A dead bear among wild animals recorded at Drehem suggests that wild animals (bears, gazelles, wild sheep/goats) were kept there (often understood as a royal animal park or menagerie — general interpretation [not verified this session]).

Obv. 4 is restored by CDLI with a query ('a [dara4 hur-sag?]'); Medium.

Year: 'mu ha-ar-ši{ki} ki-maš{ki} ba-hul' — the Š48 short form, this time without u3 'and' (cf. P123380 'ha-ar-ši{ki} u3 ki-maš{ki}'); CDLI date field Š48 agrees (wiki 48b). Š48 ≈ 2045 BC (MC). Month še-sag11-ku5 = Drehem month 12 before Šu-Suen 3 (year-names.md calendar note) (High).

Cross-reference: Ur-nigar receives dead animals here (month 12, day 25) and in P123380 (this batch; Š48, month 7, day 28) — the same office in the same year (High that the name and function match; identity of person [not verified] but very likely).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: numbers checked. D: tablet's year (Š48 short form, u3-less variant); MC; month from library note. E/F: head count; my sum labelled. G: none. H: restoration and menagerie interpretation marked. No changes after the self-check.


## P201153 — Princeton 2, 155
- CDLI: https://cdli.earth/artifacts/201153
- One-line description: Ur III Umma labor receipt: 30 workmen for 1 day (moving) old barley and emmer from the threshing floor (ki-su7) of Ukunuti to Umma, charged as expenditure of old barley and emmer; foreman Lu-bala-saga; sealed by Šeškalla the scribe, son of Tirgu (Šu-Suen 1).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: PTS 0933 (Princeton Theological Seminary, Princeton, New Jersey, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.01.00.00
- Publications: Princeton 2, 155 (primary)
- Images: /workspace/sumerian-tablets/batch5/P201153/P201153.jpg
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Labor & Personnel; Agriculture (grain transport)**
- **Confidence: Medium-high (line 4 syntax Medium)**

### Plain English
```
Thirty workmen for 1 day moved old barley and emmer from the threshing floor of Ukunuti to Umma, charged as an expenditure of that grain. The foreman was Lu-bala-saga, and Šeškalla sealed the tablet. The year is the one in which Šu-Suen became king, his 1st year. The seal names Šeškalla, scribe, son of Tirgu.
```

### Transliteration (CDLI ATF)
```
&P201153 = Princeton 2, 155 
#atf: lang sux 
@tablet 
@obverse 
1. 3(u) gurusz u4 1(disz)-sze3 
2. ki-su7 uku2-nu-ti-ta 
3. sze ziz2 sumun 
4. ki umma{ki} sze ziz2 sumun zi-ga 
5. ugula lu2-bala-saga 
@reverse 
1. kiszib3 szesz-kal-la 
2. mu {d}szu-{d}suen lugal 
@seal 1 
1. szesz-kal-la 
2. dub-sar 
3. dumu tir-gu 
```

### Tentative translation
```
Obv. 1. 30 workmen for 1 day,
2. from the threshing floor (ki-su7) of Ukunuti,
3. old barley (and) emmer (še ziz2 sumun)
4. to Umma — (charged as) expenditure (zi-ga) of old barley and emmer;
5. foreman: Lu-bala-saga.
Rev. 1. Sealed document of Šeškalla.
2. Year: "Šu-Suen (became) king" (= Šu-Suen 1).
Seal 1. Šeškalla,
2. scribe,
3. son of Tirgu.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P201153/html, fetched 2026-12-14, curl -k; refs/oracc_P201153.html): ŋuruš 'male worker', ud 'day', kisur (ORACC's lemma for ki-su7, glossed 'barren land'; here clearly the place grain comes from, so 'threshing floor' as usually understood — cf. P109346; Medium), še 'barley', ziz 'emmer wheat' (ziz2), sumun '(to be) old' (old = last year's crop), ki 'place' (ki Umma 'to/at Umma'), ziga 'expenditure', ugula, kišib, dubsar, Umma (SN). Persons: Ukunuti (ORACC tags as PN; 'ki-su7 of Ukunuti' could be a field/place name), Lu-bala-saga, Šeškalla, Tirgu.

Numbers: 3(u) = 30 workmen × 1 day = 30 workdays (my product).

Line 4 (Medium): 'ki umma{ki} še ziz2 sumun zi-ga' — I take ki umma{ki} as the destination ('to Umma') and 'še ziz2 sumun zi-ga' as the accounting heading ('expenditure: old barley and emmer'), i.e. the labor was charged to the old-grain account. Other parsings are possible.

Year: 'mu {d}šu-{d}suen lugal' = Šu-Suen 1 (CDLI wiki); CDLI date agrees; ŠS 1 ≈ 2035 BC (MC). No month.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC; ki-su7 gloss questioned (as in P109346). C: 30 checked. D: tablet's year; MC. E/F: workdays. G: none. H: line-4 parsing marked. No changes after the self-check.


## P142229 — YOS 04, 165
- CDLI: https://cdli.earth/artifacts/142229
- One-line description: Ur III Umma transfer of a worker: Lu-Šara son of Dada, from month Dal, taken over from Ur-mes by Lugal-ukkene, with the cancellation clause "when he brings Lugal-ukkene's sealed document, Ur-mes's sealed document is to be broken"; seal of Ur-mes, scribe, son of Ur-Ašnan (Šu-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 01745 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.02.05.00
- Publications: YOS 4, 165 (primary)
- Images: /workspace/sumerian-tablets/batch5/P142229/P142229.jpg, /workspace/sumerian-tablets/batch5/P142229/P142229_l.jpg  (_l = lineart)
- Selected by: plain random draw (seed 20261214, extension)
- **Category: Labor & Personnel; Legal/Administrative procedure**
- **Confidence: High (year short form: conventional ŠS 2, ŠS 3 not excluded)**

### Plain English
```
From month Dal, the fifth month at Umma, Lugal-ukkene took over Lu-Šara, son of Dada, from Ur-mes. When Lugal-ukkene’s sealed document is brought, Ur-mes’s sealed document is to be broken. The year is the one in which the boat of Enki was caulked, the 2nd year of King Šu-Suen. The seal names Ur-mes, scribe, son of Ur-Ašnan.
```

### Transliteration (CDLI ATF)
```
&P142229 = YOS 04, 165 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) lu2-{d}szara2 
2. dumu da-da 
3. iti dal-ta 
4. ki ur-mes-ta 
5. lugal-ukken-ne2 i3-dab5 
@reverse 
1. kiszib3 lugal-ukken-ne2 
2. u3-de6 
3. kiszib3 ur-mes zi-re-dam 
$ 1 line blank 
4. mu ma2 {d}en-ki ba-ab-du8 
@seal 1 
1. ur-mes 
2. dub-sar 
3. dumu ur-{d}asznan# 
```

### Tentative translation
```
Obv. 1. 1 (man): Lu-Šara,
2. son of Dada,
3. from the month Dal (Umma month 5),
4. from Ur-mes
5. Lugal-ukkene took over (i3-dab5).
Rev. 1. The sealed document of Lugal-ukkene,
2. when he brings it (u3-de6),
3. the sealed document of Ur-mes is to be broken (zi-re-dam).
4. Year: "the boat of Enki was caulked" (= Šu-Suen 2).
Seal 1. Ur-mes,
2. scribe,
3. son of Ur-Ašnan.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P142229/html, fetched 2026-12-14, curl -k; refs/oracc_P142229.html): dumu 'son', itud 'month', Dal (MN), ki … -ta 'from', dab 'to take (over)' (i3-dab5), kišib 'sealed document', de 'to carry, bring' (u3-de6 'when he has brought'), zir 'to break' (zi-re-dam = zir + -ed- + copula 'is to be broken'), ma 'boat', Enkik (DN), du 'to caulk' (ba-ab-du8), dubsar. Persons: Lu-Šara, Dada, Ur-mes (tablet and seal), Lugal-ukkene, Ur-Ašnan.

Clause (High): 'kišib3 PN1 u3-de6 kišib3 PN2 zi-re-dam' is the standard Ur III cancellation clause: once the new responsible party's sealed receipt is produced, the earlier sealed document is to be destroyed (ORACC zir 'to break'; u3- prospective 'when', -ed- prospective in zi-re-dam; grammar.md). Here responsibility for the worker Lu-Šara passes from Ur-mes to Lugal-ukkene, effective from month Dal.

Number: 1(diš) = 1 person.

Year: 'mu ma2 {d}en-ki ba-ab-du8' — the same short form as batch-4 P122896. Conventionally Šu-Suen 2 (2b 'Šu-Suen … caulked the boat of Enki'), as in CDLI's date field; a dropped us2-sa would give ŠS 3 (3a 'mu us2-sa ma2 dara3-abzu {d}en-ki ba-ab-du8'). **Scholarly disagreement** as recorded in scholarship-review.md (disagreement 11): our choice ŠS 2 ≈ 2034 BC (MC), alternative ŠS 3 noted. Month dal = Umma month 5 (wiki ordered Umma list; batch4 P122896 note) — here as the starting point 'from month Dal'; CDLI records it as the date month (.05) (High).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC. C: 1. D: short year form handled per disagreement 11; MC; month = start of responsibility, not necessarily the writing date. E/F: n/a. G: ŠS 2 vs ŠS 3 recorded. H: none further. Change after self-check: noted that 'iti dal-ta' marks the start of the transfer, so CDLI's month 5 is the effective month, not necessarily when the tablet was written.


## P134790 — TRU 026
- CDLI: https://cdli.earth/artifacts/134790
- One-line description: Ur III Drehem delivery (mu-kux) of lambs from officials and notables — including the governor of Girsu, the temple administrator Šeš-Dada and the granary chief Ur-nigar — day 28 of month Šeš-da-gu7, year "Simurrum and Lullubum destroyed for the 9th time" (Šulgi 44).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: ICP 0026 (Institut Catholique, Paris, France)
- Dimensions: 40.0 x 33.0 x 18.0 mm (H x W x T)
- Date (CDLI): Šulgi.44.02.18
- Publications: TRU 26 (primary)
- Images: /workspace/sumerian-tablets/batch5/P134790/P134790.jpg, /workspace/sumerian-tablets/batch5/P134790/P134790_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Livestock; Deliveries (mu-kux); Prosopography**
- **Confidence: High (some counts broken)**

### Plain English
```
On day 28, lambs were delivered by officials: Šeš-kala the chief herdsman, Šeš-Dada the temple administrator, the governor of Girsu, Inim-Nanna-zu, Lu-Damu the overseer of oxen, and, with broken counts, Idda, Ur-Enlila, and Ur-nigar the granary supervisor. The month is Šeš-da-gu, the second month at Drehem. The year is the one in which Simurrum and Lullubum were destroyed for the ninth time, the 44th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P134790 = TRU 026 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) sila4 szesz-kal-la u2-du-lu 
2. 2(disz) sila4 szesz-da-da sanga 
3. 1(disz) sila4 ensi2 gir2-su{ki} 
4. 2(disz) sila4 inim-{d}nanna-zu 
5. 1(disz) sila4 lu2-{d}da-mu nu-banda3-gu4 
6. [x sila4] id-da-a 
@reverse 
1. [x sila4] ur-{d}en-lil2-la2 
2. [x] sila4 ur-nigar{gar} ka-guru7 
3. mu-kux(DU) 
4. iti ses-da-gu7 
5. mu si-mu-ru-um{ki} u3 lu-lu-bu{ki} a-ra2 1(u) la2 1(disz)-kam-asz ba-hul 
@left 
1. u4 2(u) 8(disz)-kam 
```

### Tentative translation
```
Obv. 1. 1 lamb: Šeš-kala, the chief herdsman;
2. 2 lambs: Šeš-Dada, the temple administrator (saĝĝa);
3. 1 lamb: the governor of Girsu;
4. 2 lambs: Inim-Nanna-zu;
5. 1 lamb: Lu-Damu, overseer of the oxen;
6. [x lamb(s)]: Idda;
Rev. 1. [x lamb(s)]: Ur-Enlila;
2. [x] lamb(s): Ur-nigar, granary supervisor:
3. delivery (mu-kux).
4. Month: Šeš-da-gu7 (Drehem month 2).
5. Year: "Simurrum and Lullubum were destroyed for the 9th time" (= Šulgi 44).
Left edge 1. Day 28.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P134790/html, fetched 2026-12-14): sila 'lamb', udul 'chief herdsman' (u2-du-lu), saŋŋa 'chief administrator of a temple household', ensik 'governor', nubanda 'overseer, captain' (nu-banda3-gu4 'overseer of oxen'), kaguruk 'granary supervisor' (ka-guru7), mu.DU 'delivery', Ŋirsu, Simurrum, Lulubum, ara, lal, hulu. Persons: Šeš-kala, Šeš-Dada, Inim-Nanna-zu, Lu-Damu, Idda, Ur-Enlila, Ur-nigar.

Count: preserved 1 + 2 + 1 + 2 + 1 = 7 lambs plus three broken entries (at least 10 if each broken entry had ≥1). No total on the tablet.

**Date discrepancy.** The left edge reads 'u4 2(u) 8(diš)-kam' = day 28, but CDLI's date field gives Šulgi.44.02.18 (day 18). Either the CDLI date field has a typo or the edition reads differently; the ATF itself says 28 (Medium; photo not checked closely at this resolution). Year: Šulgi 44b (CDLI wiki year_names_shulgi; same year as P130654 in this batch, here with the full -kam-aš ending). Š44 ≈ 2049 BC (MC). Month ses-da-gu7 = Drehem month 2 per CDLI.

Ur-nigar ka-guru7 is a well-attested Drehem-era granary official; whether he is the Ur-nigar of P123380/P128834 cannot be decided from these tablets [not verified].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: 2(u) 8 = 28 vs CDLI 18 flagged. D: tablet's year wiki-checked; MC. E/F: counts only. G: day 28 (ATF) vs 18 (CDLI date field). H: broken counts not restored. No changes after the self-check.


## P390176 — LB 3112
- CDLI: https://cdli.earth/artifacts/390176
- One-line description: Ur III Drehem expenditure: 1 lamb for the e2-uz-ga (cultic kitchen?) at the cook Ur-šu's, day 30, booked out from Inta'e'a, via the scribes Nur-Suen and Pumwaqar; month Ezem-Mekiĝal, year "the en of Inanna of Uruk was chosen by omen" (Ibbi-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: LB 3112 (de Liagre Böhl Collection, Netherlands Institute for the Near East, Leiden, The Netherlands)
- Dimensions: not given by CDLI
- Date (CDLI): Ibbi-Suen.02.12.30
- Publications: none listed in CDLI
- Images: /workspace/sumerian-tablets/batch5/P390176/P390176.jpg
- Selected by: second random draw (seed 20261217)
- **Category: Livestock; Expenditures; Religion & Cult**
- **Confidence: High (Medium for e2-uz-ga)**

### Plain English
```
On day 30, 1 lamb for the e-uz-ga, perhaps a cult kitchen, at the cook Ur-šu’s, was booked out from Inta'e'a, via the scribes Nur-Suen and Pumwaqar. The month is Ezem-Mekiĝal, the twelfth month at Drehem. The year is the one in which the priest of Inanna of Uruk was chosen by the omen kid, the 2nd year of King Ibbi-Suen. The seal names Pumwaqar, scribe, son of a broken name.
```

### Transliteration (CDLI ATF)
```
&P390176 = LB 3112 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) sila4 e2-uz-ga 
2. ki ur-szu muhaldim 
3. u4 3(u)-kam 
4. ki in-ta-e3-a-ta ba-zi 
5. giri3 nu-ur2-{d}suen dub-sar 
@reverse 
1. u3 pu5-um-wa-gar3 dub-sar 
2. [iti] ezem {d}me-ki-gal2 
3. [mu] en {d}inanna unu{ki}-ga? masz2-e i3-pa3 
@seal 1 
1. pu5-um-wa-gar3 
2. dub-sar 
3. dumu ARAD2-[...] 
```

### Tentative translation
```
Obv. 1. 1 lamb for the e2-uz-ga,
2. at (the place of) Ur-šu, the cook;
3. day 30.
4. From Inta'e'a booked out;
5. via Nur-Suen, the scribe,
Rev. 1. and Pumwaqar, the scribe.
2. [Month]: Ezem-Mekiĝal (Drehem month 12).
3. [Year]: "the en-priest(ess) of Inanna of Uruk was chosen by the omen kid" (= Ibbi-Suen 2).
Seal 1. Pumwaqar,
2. scribe,
3. son of ARAD-[...].
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P390176/html, fetched 2026-12-14): sila 'lamb', eʾuzga 'a building' (e2-uz-ga; often taken as a cultic kitchen/slaughter house at the royal court [interpretation Medium, not verified]), muhaldim 'cook', ud 'day', ki … -ta, zig (ba-zi), ŋiri 'via', dubsar, Ezemmekiŋal (MN), en, Inana, Unug, maš (maš2-e), pad. Persons: Ur-šu, Inta'e'a, Nur-Suen, Pumwaqar (Akkadian name, sealing as scribe).

Year: 'mu en {d}inanna unu{ki}-ga? maš2-e i3-pa3' = Ibbi-Suen 2 (same formula as P112477 in this batch, which has the wiki IS 2b form; year-names.md). CDLI date field agrees (IS 2, month 12, day 30). IS 2 ≈ 2025 BC (MC). Note the near-identical Šulgi 43 formula for the en of Nanna (P290864) — the deity distinguishes them. Inta'e'a is the well-known Drehem official of the late Šu-Suen/early Ibbi-Suen years [general prosopography, not verified this session].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: day 3(u) = 30 matches CDLI. D: tablet's year checked against year-names.md; MC. E/F: one lamb. G: none. H: e2-uz-ga Medium. No changes after the self-check.


## P461837 — RIME 4.04.01.02, ex. add161
- CDLI: https://cdli.earth/artifacts/461837
- One-line description: Building inscription of Sîn-kašid, king of Uruk and of (the tribe) Amnanum: he built the palace of his kingship.
- Period: Early Old Babylonian (ca. 2000-1900 BC)
- Provenience: not given by CDLI (Sîn-kašid's palace inscriptions are from Uruk in general [not verified for this exemplar])
- Genre: Official or display (royal building inscription; CDLI subgenre "witness"); object designated "tablet" in the ATF
- Museum no.: UM 51-44-001 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Sin-kashid.00.00.00
- Publications: none listed in CDLI for this exemplar; composite = RIME 4.04.01.02 (Frayne 1990) [edition not consulted]
- Images: /workspace/sumerian-tablets/batch5/P461837/P461837.jpg
- Selected by: second random draw (seed 20261217) — a third royal inscription (Early Old Babylonian)
- **Category: Royal Inscriptions; Building**
- **Confidence: High**

### Plain English
```
Sîn-kašid, the mighty man, king of Uruk and king of Amnanum, built the palace of his kingship.
```

### Transliteration (CDLI ATF)
```
&P461837 = RIME 4.04.01.02, ex. add161
#atf: lang sux
@object tablet
@surface a
1. {d}suen-ga-szi-id
2. nita kal-ga
3. lugal unu{ki}-ga
4. lugal am-na-nu-um
5. e2-gal
@reverse
1. nam-lugal-la-ka-ni
2. mu-du3
$ blank space
```

### Tentative translation
```
Obv. 1. Sîn-kašid,
2. mighty man,
3. king of Uruk,
4. king of Amnanum,
5. the palace
Rev. 1. of his kingship
2. built.
```

### Notes / uncertain words
ORACC had no lemmatization for this exemplar (the epsd2 page returned no lemmas; not checked in ETCSRI). Lemmas below are from ePSD2 citation forms known from the other tablets in this batch, not from a lemmatized edition of this text: nita 'male, man', kalag 'mighty', lugal 'king', Unug (Uruk), e2-gal 'palace', nam-lugal 'kingship' (-la-ka-ni = genitive + 'his'), du3 'to build' [lemmatization of this exemplar not verified].

Amnanum: an Amorite tribal group; Sîn-kašid styles himself king of both the city (Uruk) and the tribe — the typical dual title of the Amorite dynasties of the early Old Babylonian period (general interpretation [not verified this session]). This contrasts with the Ur III titles in this batch (lugal uri5-ma, lugal an-ub-da limmu2-ba).

Date: Sîn-kašid of Uruk, early 19th century BC (MC) [exact regnal years not verified]. Grammar: e2-gal nam-lugal-la-ka-ni = e2-gal nam-lugal-ak-ani 'the palace of his kingship'; mu-du3 without explicit ergative marking on the king's name is normal in these short texts.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: no ORACC lemmas available — marked. C/E/F: no numbers. D: no year name; reign date marked [not verified]. G: none. H: provenance and lemmas marked. No changes after the self-check.


## P390871 — BPOA 06, 0308
- CDLI: https://cdli.earth/artifacts/390871
- One-line description: Ur III Umma labor account: workdays of hired men (guruš hun-ga2) and ox drivers (ša3-gu4) doing field work on the fields Lamah(-gula) and Dusa in months Šu-numun and Dal; foreman Id-pa'e; sealed by Ur-amma, scribe, son of Nasilim; year after Simanum was destroyed (Šu-Suen 4).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: YBC 13951 (Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.04.05.00 (us2 year), Šū-Suen.04.06.00 (us2 year)
- Publications: BPOA 6, 308 (primary)
- Images: /workspace/sumerian-tablets/batch5/P390871/P390871.jpg, /workspace/sumerian-tablets/batch5/P390871/P390871_d.jpg  (_d = detail photo)
- Selected by: second random draw (seed 20261217)
- **Category: Labor; Agriculture; Seals**
- **Confidence: High for the numbers; Medium for how the three groups map onto months and fields**

### Plain English
```
Hired men and ox drivers worked the fields Lamah and perhaps Dusa, in months Šu-numun and Dal. The workdays are 177 and 8, then 11 and 2/3 and 35 on the field Lamah-gula, then 79 and 10. The foreman was Id-pa'e, and Ur-amma sealed the tablet. The year is the year after Simanum was destroyed, the 4th year of King Šu-Suen. The seal names Ur-amma, scribe, son of Nasilim.
```

### Transliteration (CDLI ATF)
```
&P390871 = BPOA 6, 0308 
#atf: lang sux 
@tablet 
@obverse 
1. 2(gesz2) 5(u) 7(disz) gurusz hun-ga2 
2. 8(disz) gurusz sza3-gu4 
3. iti szu-numun 
4. 1(u) 1(disz) 2/3(disz) gurusz hun-ga2 
5. 3(u) 5(disz) gurusz sza3-gu4 
6. a-sza3 la2-mah gu-la 
7. 1(gesz2) 2(u) la2 1(disz) gurusz hun-ga2 
8. 1(u) gurusz sza3-gu4 
@reverse 
1. iti dal 
2. a-sza3-ge kin ak 
3. a-sza3 la2-mah u3 a-sza3 du6-sa#? 
4. ugula i7-pa-e3 
5. kiszib3 ur-am3-ma 
6. mu us2-sa si-ma-num2{ki} ba-hul 
@seal 1 
1. ur-am3-ma 
2. dub-sar 
3. dumu na-silim 
```

### Tentative translation
```
Obv. 1. 177 (workdays of) hired men,
2. 8 (workdays of) ox drivers:
3. month Šu-numun (Umma month 6);
4. 11⅔ (workdays of) hired men,
5. 35 (workdays of) ox drivers:
6. field Lamah-gula;
7. 79 (workdays of) hired men,
8. 10 (workdays of) ox drivers:
Rev. 1. month Dal (Umma month 5).
2. Work done on the fields:
3. field Lamah and field Dusa (?);
4. foreman: Id-pa'e;
5. sealed document of Ur-amma.
6. Year after: "Simanum was destroyed" (= Šu-Suen 4).
Seal 1. Ur-amma,
2. scribe,
3. son of Nasilim.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P390871/html, fetched 2026-12-14): ŋuruš 'able-bodied male worker', huŋ 'to hire' (hun-ga2 'hired'), šagud 'ox driver' (ša3-gu4), šunumun (month Šu-numun), ašag 'field', gal (gu-la 'big'), kiŋ 'work' + ak 'to do', ugula 'foreman', kišib, us (us2-sa), Simanum, hulu, lal, dubsar, dumu. ORACC takes La2-mah and I7-pa-e3 as names (field name; PN), Du6-sa as a place name. Persons: Id-pa'e, Ur-amma, Nasilim.

Numbers (place values, checked by script): 2(geš2) 5(u) 7(diš) = 120 + 50 + 7 = 177; 1(u) 1(diš) 2/3 = 11⅔; 1(geš2) 2(u) la2 1(diš) = 60 + 20 − 1 = 79. Totals (not on the tablet): hired men 177 + 11⅔ + 79 = 267⅔ workdays; ox drivers 8 + 35 + 10 = 53 workdays. The ⅔ shows that the unit is man-days (a fraction of a day's work), not persons (High).

Structure: the first group is dated month Šu-numun and the third month Dal; the middle group is labelled only with the field Lamah-gula. CDLI dates the tablet to months 5 and 6, matching the two months. Whether the middle group belongs to Šu-numun or Dal is not stated (Medium).

Year: 'mu us2-sa si-ma-num2{ki} ba-hul' = Šu-Suen 4 ('year after Simanum was destroyed'; CDLI wiki year_names_shu-suen 4a 'mu us2-sa {d}šu-{d}suen lugal uri5-ma-ke4 si-ma-num2{ki} mu-hul' — our tablet uses the short passive form). CDLI date field agrees. ŠS 4 ≈ 2032 BC (MC). Months dal = 5, šu-numun = 6 (Umma, wiki ordered list).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: place values and totals checked by script. D: tablet's year wiki-checked; MC. E: man-days explained. F: totals computed (none on the tablet). G: none. H: month assignment of the middle group Medium. No changes after the self-check.


## P409506 — Nisaba 32, 045
- CDLI: https://cdli.earth/artifacts/409506
- One-line description: Ur III (Umma per CDLI) receipt of barley for the regular offerings (sa2-du11) of the deified Amar-Suen, months 12 and intercalary, from the granary supervisor; sealed documents of Aša and of Lu-Ninura, brewer, son of Ur-Enlil; year "the boat of Suen (?) was made" (CDLI: Šu-Suen 2).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: CUNES 48-06-515 (Department of Near Eastern Studies, Cornell University, Ithaca, New York, USA)
- Dimensions: 43.0 x 41.0 x 15.0 mm (H x W x T)
- Date (CDLI): Šū-Suen.02.13.00 (intercalated)
- Publications: Nisaba 32, 45 (primary)
- Images: /workspace/sumerian-tablets/batch5/P409506/P409506.jpg
- Selected by: second random draw (seed 20261217)
- **Category: Religion & Cult (royal ancestor cult); Food & Provisions (barley); Seals**
- **Confidence: Medium (amounts partly broken; year formula unusual)**

### Plain English
```
Barley for the regular offerings of the deified Amar-Suen came from the granary supervisor: 36 gur, the rest of the number broken, for month 12, and 3 gur and a broken number of sila for the extra month. The seals are those of perhaps Aša, and of Lu-Ninura. The year is perhaps the one in which the boat of Suen was made, and the reading is uncertain. The seal names Lu-Ninura, brewer, son of Ur-Enlil.
```

### Transliteration (CDLI ATF)
```
&P409506 = Nisaba 32, 045 
#atf: lang sux 
@tablet 
@obverse 
1. 3(u) 6(asz)# [n] sze# gur 
2. iti 1(u) 2(disz)-kam 
3. 3(asz) 7(disz) [x] sila3# gur# 
4. iti diri# 
5. sa2-du11 {d}[amar-{d}]suen# 
6. ki ka#-guru7#-ta 
@reverse 
7. kiszib3 asz-[a] 
8. kiszib3 lu2-{d}nin-ur4-ra 
$ blank space 
# seal impression 
9. mu ma2 {d}suen ba-[dim2] 
@seal 1 
1. lu2-{d}nin-ur4-ra 
2. lu2 lunga 
3. dumu ur-{d}en-[lil2]
```

### Tentative translation
```
Obv. 1. 36 [n] gur of barley:
2. month 12;
3. 3 gur 7[x] sila:
4. intercalary month;
5. regular offerings of (the deified) [Amar]-Suen,
6. from the granary supervisor.
Rev. 7. Sealed document of Aš[a];
8. sealed document of Lu-Ninura.
9. Year: "the boat of Suen was [made]" (?; CDLI: Šu-Suen 2).
Seal 1. Lu-Ninura,
2. brewer,
3. son of Ur-En[lil].
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P409506/html, fetched 2026-12-14): še 'barley', gur 'unit of capacity', sila, itud, dirig (iti diri), sadug 'regular temple offerings' (sa2-du11), Amarsuen (RN), kaguruk 'granary supervisor', kišib, lungak 'brewer' (lu2 lunga), ma 'boat', Suen 'moon-god', dim 'to make'. Persons: Aša, Lu-Ninura, Ur-Enlil (ORACC's lemma list also shows 'Ursuen' — probably from a variant seal reading; not on our ATF).

Metrology: 36 gur = 36 × 300 = 10,800 sila (≈ 10,800 L; 1 sila ≈ 1 L, metrology.md) plus a broken number; the second entry reads 3(aš) gur + 7[x] sila (the ATF '3(aš) 7(diš) [x] sila3 gur' = 3 gur 7x sila, the gur written at the end — Medium). The amounts are monthly barley for offerings to the dead and deified Amar-Suen, received by a brewer — probably for beer offerings (interpretation Medium).

Royal cult: Amar-Suen died in AS 9; in Šu-Suen 2 (per CDLI) his regular offerings continue — evidence for the cult of the deceased king at Umma [general interpretation; not verified in the Nisaba 32 edition].

**Year (Low-medium).** 'mu ma2 {d}suen ba-[dim2]' 'year the boat of Suen was [made]' does not match any Šu-Suen year in the CDLI wiki list I checked: ŠS 2 is 'the boat of Enki, ibex of the Abzu, was made/caulked' (2b, '… ma2 dara3-abzu {d}en-ki in-dim2 mu-du8'), ŠS 3a 'year after the boat of Enki …'. CDLI nevertheless dates the tablet ŠS 2 (month 13). Possibilities: (a) a local Umma variant naming the boat differently; (b) {d}suen is a misreading for {d}en-ki or for (Šu-)Suen ('the boat of Šu-Suen'); (c) a different year [not verified; the Nisaba 32 edition and photo were not checked closely]. Our choice: follow CDLI (ŠS 2 ≈ 2034 BC, MC) but mark it Low-medium.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: 36 gur = 10,800 sila checked; second amount partly broken. D: year formula compared with the wiki ŠS list; mismatch recorded; MC. E: gur/sila ≈ L. F: no total on the tablet. G: year identification uncertain (CDLI ŠS 2 vs the wiki's Enki boat). H: year and broken amounts marked. No changes after the self-check.


## P121308 — NATN 610
- CDLI: https://cdli.earth/artifacts/121308
- One-line description: Ur III Nippur slave-sale contract: Lugal-ezem bought a female slave named Nizatia for [...] 4½ shekels of silver from Peruru (her mother?); Suen-illat is the guarantor; Waruru swore by the king not to contest; silver weighed by the smith Lu-girgilu; witnesses; year Ibbi-Suen 2; seals of Waruru (wife of Ur-Lisina) and Suen-illat (cup-bearer).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Legal (slave sale; seal)
- Museum no.: UM 29-13-972 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Ibbi-Suen.02.00.00
- Publications: NATN 610 (primary); FAOS 17, no. 42 (history; Steinkeller's sale-document corpus)
- Images: /workspace/sumerian-tablets/batch5/P121308/P121308.jpg, /workspace/sumerian-tablets/batch5/P121308/P121308_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Legal Texts (sale); Slavery; Seals; Oaths**
- **Confidence: Medium (price partly broken; roles of Peruru and Waruru uncertain)**

### Plain English
```
Lugal-ezem bought a female slave named Nizatia for a price that is broken except for 4 and 1/2 shekels of silver, from Peruru, perhaps her mother. Suen-illat is the guarantor. Waruru swore by the king that they would not contest it. Lu-girgilu the smith weighed the silver. The witnesses were Alala, Ur-Suen, and a broken name. The year is the one in which the priest of Inanna of Uruk was chosen by the omen kid, the 2nd year of King Ibbi-Suen. The seals name Waruru, wife of Ur-Lisina, and Suen-illat, cup-bearer, son of perhaps Baldu.
```

### Transliteration (CDLI ATF)
```
&P121308 = NATN 610 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) sag munus ni-za-ti-a mu-ni-im 
2. nig2-sa10-ma-ga-ni [...] 4(disz) 1/2(disz) gin2 ku3-babbar [ki] pe-ru-ru ama!-na-ta 
3. lugal-ezem-e 
4. in-szi-sa10 
5. {d}suen-illat 
@reverse 
1. lu2 szutumx(|KI.NA.AB.DAM|)-bi-im 
2. wa-<ru>-ru 
3. lugal-ezem-ra 
4. tesz2-bi nu-ub-gi4-gi4-da 
5. mu lugal-bi in-pa3 
6. lu2-gir-gi4-lu{muszen} simug ku3-la2-bi-im 
7. igi a-la-la-sze3 
8. 1(disz) ur-{d}suen 
9. 1(disz) ur?-x-x-x-ma 
10. lu2-inim-ma-bi-me 
11. mu en {d}inanna unu{ki}-ga masz2-e i3-pa3 
@seal 1 
1. wa-ru-ru 
2. dam ur-{d}li9-si4-na 
@seal 2 
1. {d}suen-[illat] 
2. sagi 
3. dumu ba-al-du8? 
```

### Tentative translation
```
Obv. 1. 1 female slave, Nizatia by name —
2. her purchase price [...] 4½ shekels of silver — [from] Peruru, her mother (?),
3. Lugal-ezem
4. bought.
5. Suen-illat
Rev. 1. is its guarantor.
2. Waruru
3. to Lugal-ezem
4. — that they will not contest it together —
5. swore by the name of the king.
6. Lu-girgilu, the smith, was its silver weigher.
7. Before Alala;
8. 1. Ur-Suen;
9. 1. Ur-…-ma:
10. are its witnesses.
11. Year: "the en of Inanna of Uruk was chosen by the omen kid" (= Ibbi-Suen 2).
Seal 1 1. Waruru,
2. wife of Ur-Lisina.
Seal 2 1. Suen-[illat],
2. cup-bearer,
3. son of Baldu (?).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P121308/html, fetched 2026-12-14): saŋmunus 'female slave' (sag munus), mu 'name' (mu-ni-im 'is her name'), niŋšama 'purchase (price)' (nig2-sa10-ma), giŋ 'shekel', kugbabbar 'silver', sa 'to buy' (in-ši-sa10), luginabtum 'guarantee' (lu2 šutumx(KI.NA.AB.DAM) 'guarantor'), teš 'unity' + gi4 'to turn back' (teš2-bi nu-ub-gi4-gi4-da 'that they will not contest/revoke it'), mu lugal … pad 'to swear by the king', simug 'smith', kugla 'silver weigher' (ku3-la2), igi 'before', luʾinimak 'witness' (lu2-inim-ma), dam 'wife', šagia 'cup-bearer'. Persons: Nizatia, Peruru, Lugal-ezem, Suen-illat, Waruru, Lu-girgilu, Alala, Ur-Suen, Ur-Lisina, Baldu(?).

**Reading disagreement (obv. 2).** CDLI reads 'ama!-na-ta' with an emendation ('from Peruru, her mother' — ama-a-na 'her mother' written ama-na); ORACC lemmatizes Ama.na as a personal name ('from Peruru (and?) Amana'). If 'her mother', a mother sold her daughter into slavery — attested in Ur III sales but not certain here. Our choice: 'her mother (?)', Medium-low. Waruru (wife of Ur-Lisina) both swears and seals, which normally marks the seller; her relation to Peruru is not stated on the tablet (perhaps Peruru = Waruru variant? [speculative; not verified]). FAOS 17 no. 42 was not consulted.

Metrology: [...] 4½ shekels: the tens figure (if any) is broken, so the price is ≥ 4½ shekels (≈ 37.5 g silver; 1 shekel ≈ 8.33 g, metrology.md). Typical Ur III slave prices are higher (around 10–20 shekels [general, not verified]), so a lost number is likely.

Formulary: buyer + in-ši-sa10; guarantor (lu2 šutum); non-contest oath by the king; silver weigher (ku3-la2); witnesses — the standard Ur III sale structure (formulae.md entry added below).

Year: 'mu en {d}inanna unu{ki}-ga maš2-e i3-pa3' = Ibbi-Suen 2 (as P112477, P390176 in this batch). IS 2 ≈ 2025 BC (MC). CDLI date field agrees.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: 4½ shekels; tens lost. D: tablet's year checked; MC. E: shekel ≈ 8.33 g. F: n/a. G: ama!-na 'her mother' (CDLI) vs Amana PN (ORACC). H: roles of Peruru/Waruru Low-medium. No changes after the self-check.


## P100671 — Aleppo 339
- CDLI: https://cdli.earth/artifacts/100671
- One-line description: Ur III Umma note of flour and beer (fine and ordinary) sent to Irisaĝrig "to the king's place", via the cook Lugal-dalla; month Ezem-Šulgi (no year).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NMSA 3637 (National Museum of Syria, Aleppo, Syria)
- Dimensions: not given by CDLI
- Date (CDLI): 00.00.10.00 (month 10 only)
- Publications: Aleppo 339 (primary)
- Images: /workspace/sumerian-tablets/batch5/P100671/P100671.jpg
- Selected by: second random draw (seed 20261217)
- **Category: Food & Provisions; Royal Household; Travel**
- **Confidence: High (Medium for the quality term šar3)**

### Plain English
```
Flour and beer were sent to Irisaĝrig, to the king’s place, via the cook Lugal-dalla: fine zi-gu flour of perhaps šar quality, zi-gaz flour, flour, fine beer of perhaps šar quality, and ordinary beer. The month is Ezem-Šulgi, the tenth month at Umma. No year is written.
```

### Transliteration (CDLI ATF)
```
&P100671 = Aleppo 339 
#atf: lang sux 
@tablet 
@obverse 
1. 3(ban2) zi3-gu saga szar3 
2. 1(barig) 3(ban2) zi3 gazx(KUM) 
3. 3(barig) zi3 gur 
4. 2(barig) kasz saga szar3 
5. 3(barig) kasz du 
@reverse 
1. iri-sa12-rig7{ki}-sze3 
2. ki lugal-sze3 
3. giri3 lugal-dalla muhaldim 
4. iti ezem-{d}szul-gi
```

### Tentative translation
```
Obv. 1. 3 ban2 of fine zi3-gu flour, šar3-quality (?),
2. 1 barig 3 ban2 of zi3-gaz (KUM) flour,
3. 3 barig of flour,
4. 2 barig of fine beer, šar3-quality (?),
5. 3 barig of ordinary beer:
Rev. 1. to Irisaĝrig,
2. to the king's place;
3. via Lugal-dalla, the cook.
4. Month: Ezem-Šulgi (Umma month 10 per CDLI).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P100671/html, fetched 2026-12-14): zidgu 'a type of flour', sag 'rare, precious' (saga 'fine'), šar 'a designation (of cloth)' — ORACC lemmatizes šar3 as a cloth designation, which does not fit flour and beer; here it is probably a quality grade [Low; not verified], zidkum 'a type of flour' (zi3-gazx), zid 'flour', kaš 'beer', du (kaš du 'ordinary beer'), Irisaŋrig (SN), ki lugal 'the king's place', ŋiri 'via', muhaldim 'cook', Ezemšulgi (MN). Person: Lugal-dalla.

Metrology (barig 60 sila, ban2 10 sila; 1 sila ≈ 1 L): flour 30 + 90 + 180 = 300 sila (= exactly 1 gur, ≈ 300 L); beer 120 + 180 = 300 sila (= 1 gur, ≈ 300 L). Both commodities total exactly 1 gur — probably deliberate (High for the arithmetic).

Context: Irisaĝrig was a provincial capital; 'ki lugal-še3' implies the king (and court) was at or travelling via Irisaĝrig. Date: no year; month ezem-{d}šul-gi — CDLI month 10 (Umma ezem-Šulgi; the saved wiki Umma list shows month 7 as min-eš3/ezem-Amar-Suen, and ezem-Šulgi is not in my saved list — month number from CDLI only [not verified]).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas; šar3 'cloth' rejected as meaning. C/F: both totals = 1 gur (checked). D: no year; month number from CDLI, marked. E: sila ≈ L. G: none. H: šar3 Low. No changes after the self-check.


## P116887 — MVN 13, 115
- CDLI: https://cdli.earth/artifacts/116887
- One-line description: Ur III Drehem expenditure of animals for the new-moon (eš3-eš3 u4-sakar) offerings of Enlil (a fattened donkey? and a gazelle) and Ninlil (a fattened šeĝbar deer and a gazelle), day 30, from Zugali; month Ezem-Mekiĝal, year "Šu-Suen built the great barge for Enlil and Ninlil" (Šu-Suen 8).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: FLP 0584 (Free Library of Philadelphia, Philadelphia, Pennsylvania, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.08.12.30
- Publications: MVN 13, 115 (primary)
- Images: /workspace/sumerian-tablets/batch5/P116887/P116887.jpg, /workspace/sumerian-tablets/batch5/P116887/P116887_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Religion & Cult (festivals); Livestock (wild animals); Expenditures**
- **Confidence: High (Medium for anše niga)**

### Plain English
```
On day 30, animals for the new-moon offerings were booked out from Zugali: a fattened equid and a gazelle for Enlil, and a fattened šeĝbar, perhaps a deer, and a gazelle for Ninlil. The month is Ezem-Mekiĝal, the twelfth month at Drehem. The year is the one in which King Šu-Suen built the great barge for Enlil and Ninlil, his 8th year.
```

### Transliteration (CDLI ATF)
```
&P116887 = MVN 13, 115 
#atf: lang sux 
@tablet 
@obverse 
1. 1(disz) ansze niga 
2. 1(disz) masz-da3 
3. {d}en-lil2 
4. 1(disz) szeg9-bar niga 
5. 1(disz) masz-da3 
6. {d}nin-lil2 
7. esz3-esz3 u4-sakar 
@reverse 
1. u4 3(u)-kam 
2. ki zu2-ga-li-ta 
3. ba-zi 
$ blank space 
4. iti ezem-{d}me-ki-gal2 
5. mu {d}szu-{d}suen lugal uri5{ki}-ma-ke4 ma2-gur8-mah {d}en-lil2 {d}nin-lil2-ra mu-ne-[dim2] 
```

### Tentative translation
```
Obv. 1. 1 fattened equid (anše niga),
2. 1 gazelle:
3. (for) Enlil;
4. 1 fattened šeĝbar (deer?),
5. 1 gazelle:
6. (for) Ninlil;
7. eš-eš festival of the new crescent.
Rev. 1. Day 30.
2. From Zugali
3. booked out (ba-zi).
4. Month: Ezem-Mekiĝal (Drehem month 12).
5. Year: "Šu-Suen, king of Ur, [built] the great barge (ma2-gur8-mah) for Enlil and Ninlil" (= Šu-Suen 8).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P116887/html, fetched 2026-12-14): anše 'equid, donkey', niga 'fattened', mašda 'gazelle' (maš-da3), šeŋbar 'an animal, deer or mountain goat', ešeš 'festival', udsakar 'crescent moon', ud, ki … -ta, zig (ba-zi), Ezemmekiŋal (MN), Magurmah (ON, the barge), dim 'to make'. Person: Zugali.

Count: 4 animals (2 per deity). 'anše niga' — a fattened equid as a divine offering is unusual; ORACC confirms the lemma anše. It may be a wild ass/onager kept with the game animals (gazelle, deer) [interpretation Low; not verified]. Day 30 + 'u4-sakar' fits the new-crescent festival at month's end/start.

Year: Šu-Suen 8 'mu {d}šu-{d}suen lugal uri5{ki}-ma-ke4 ma2-gur8 mah {d}en-lil2 {d}nin-lil2-ra mu-ne-dim2' (CDLI wiki year_names_shu-suen 8b, 'Šu-Suen, the king of Ur, made a magnificent boat for Enlil and Ninlil'; checked 2026-12-14). CDLI date field agrees (ŠS 8, month 12, day 30). ŠS 8 ≈ 2028 BC (MC).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: 4 animals; day 30 matches CDLI. D: tablet's year = wiki ŠS 8b (checked); MC. E/F: counts. G: none. H: anše niga Low. Change after self-check: the year note first said the wiki line was not re-quoted; it was then checked (8b).


## P104409 — AUCT 3, 186
- CDLI: https://cdli.earth/artifacts/104409
- One-line description: Ur III Drehem receipt of 6 šu-gid2 animals (3 sheep, 1 ewe, 1 nanny goat, 1 billy goat) from Enlil-zišaĝal, taken over under the seal of Ur-mes (son of Lana, fattener); day 20, month Ki-siki-Ninazu, year after the boat of Enki was caulked (Šu-Suen 3).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: AUAM 73.0538 (Siegfried H. Horn Museum, Institute of Archaeology, Andrews University, Berrien Springs, Michigan, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.03.04.20 (us2 year)
- Publications: AUCT 3, 186 (primary)
- Images: /workspace/sumerian-tablets/batch5/P104409/P104409.jpg, /workspace/sumerian-tablets/batch5/P104409/P104409_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Livestock; Receipts & Transactions; Seals**
- **Confidence: High (Medium for du11-ga)**

### Plain English
```
On day 20, 3 sheep, 1 ewe, 1 nanny goat, and 1 billy goat, šu-gid animals, came from Enlil-zišaĝal, perhaps by order, and were taken over under the sealed document of Ur-mes. The month is Ki-siki-Ninazu, the fourth month at Drehem. The year is the year after the boat of Enki of the Abzu was caulked, the 3rd year of King Šu-Suen. The seal names Ur-mes, son of Lana the fattener.
```

### Transliteration (CDLI ATF)
```
&P104409 = AUCT 3, 186 
#atf: lang sux 
@tablet 
@obverse 
1. 3(disz) udu 
2. 1(disz) u8 
3. 1(disz) ud5 
4. 1(disz) masz2 
5. szu-gid2 ki {d}en-lil2-zi-sza3-gal2-ta 
6. du11-ga 
@reverse 
1. i3-[dab5] 
2. kiszib3 ur-[mes] 
$ blank space 
3. iti ki-siki-{d}nin-a-zu 
4. mu us2-sa ma2 {d}en-ki abzu ba-ab-du8 
@left 
1. u4 2(u)-kam 
@seal 1 
1. ur-mes 
2. dumu la-na kuruszda 
```

### Tentative translation
```
Obv. 1. 3 sheep,
2. 1 ewe,
3. 1 nanny goat,
4. 1 billy goat:
5. šu-gid2 animals, from Enlil-zišaĝal,
6. ordered (du11-ga) (?);
Rev. 1. taken over (i3-[dab5]);
2. sealed document of Ur-[mes].
3. Month: Ki-siki-Ninazu (Drehem month 4).
4. Year after: "the boat of Enki of the Abzu was caulked" (= Šu-Suen 3).
Left edge 1. Day 20.
Seal 1. Ur-mes,
2. son of Lana, the fattener.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P104409/html, fetched 2026-12-14): udu 'sheep', u8 'ewe', uzud 'nanny goat' (ud5), maš 'billy goat' (maš2), šugid 'designation of animals, unfit for work?' (šu-gid2; usually animals for the kitchen/meat distribution [Medium]), dug 'to speak' (du11-ga), dab, kišib, Kisikininazuk (MN), ma 'boat', Enki, abzu, du 'to caulk' (ba-ab-du8), kurušda 'animal fattener'. Persons: Enlil-zišaĝal, Ur-mes, Lana.

Count: 3 + 1 + 1 + 1 = 6 animals (no total on the tablet).

du11-ga: 'spoken/ordered'; placed after 'ki PN-ta' it probably means the transfer was by Enlil-zišaĝal's order [Medium; not verified]. Seal: 'dumu la-na kurušda' — the title 'fattener' may belong to Ur-mes or to his father Lana; the seal syntax allows both (Medium).

Year: 'mu us2-sa ma2 {d}en-ki abzu ba-ab-du8' = Šu-Suen 3 (wiki 3a 'mu us2-sa ma2 dara3-abzu {d}en-ki ba-ab-du8 ba-dim2'; here with 'abzu' alone; cf. year-names.md, disagreement 11 concerns the form *without* us2-sa, so this one is unambiguous). CDLI date field agrees (ŠS 3, month 4, day 20). ŠS 3 ≈ 2033 BC (MC).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: 6 animals; day 2(u) = 20 matches CDLI. D: tablet's year wiki-checked; MC. E/F: counts. G: none. H: du11-ga and seal title Medium. No changes after the self-check.


## P105136 — BCT 1, 034 (tablet and envelope)
- CDLI: https://cdli.earth/artifacts/105136
- One-line description: Ur III Drehem royal delivery (mu-kux lugal) of 60 ewes from Naram-ili, on behalf of Geme-Ninlila, taken over by Kuli the fattener; month Ezem-Šulgi, year 2 after the Puzriš-Dagan temple was built (Šulgi 41). Tablet and envelope both preserved.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: A.1062A + B_1982 (Birmingham Museums and Art Gallery, Birmingham, UK)
- Dimensions: not given by CDLI
- Date (CDLI): Šulgi.41.07.00 (us2-us2 year)
- Publications: BCT 1, 34 (primary)
- Images: /workspace/sumerian-tablets/batch5/P105136/P105136.jpg, /workspace/sumerian-tablets/batch5/P105136/P105136_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Livestock; Deliveries; Royal Household; Seals (envelope)**
- **Confidence: High**

### Plain English
```
Kuli the fattener took over 60 ewes, a royal delivery from Naram-ili, on behalf of Geme-Ninlila. The month is Ezem-Šulgi, the seventh month at Drehem. The year is the second year after the temple of Puzriš-Dagan was built, the 41st year of King Šulgi. The envelope repeats the delivery. The seal names Kuli, shepherd of the mountain sheep, son of a broken name.
```

### Transliteration (CDLI ATF)
```
&P105136 = BCT 1, 034 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) u8 
$ blank space 
2. mu-kux(DU) lugal 
3. ki na-ra-am-i3-li2-ta 
4. mu geme2-{d}nin-lil2-la2-sze3 
@reverse 
1. ku-li kuruszda i3-dab5 
2. iti ezem-{d}szul-gi 
3. mu us2-sa e2 puzur4-isz-{d}da-gan ba-du3-a mu us2-sa-bi 
@envelope 
@obverse 
1. 1(gesz2) u8 mu-kux(DU) lugal 
2. ki na-ra-am-i3-li2-ta 
3. mu geme2-{d}[nin]-lil2-la2-sze3 
4. kiszib3 ku-li kuruszda 
5. iti ezem-[{d}szul]-gi 
@reverse 
1. [mu us2-sa e2] puzur4-isz-[{d}da-gan ba]-du3-a [mu] us2-sa-bi 
$ blank space 
@seal 1 
1. ku-li 
2. sipa [udu] kur-ra 
3. dumu x-x-[...] 
```

### Tentative translation
```
Tablet
Obv. 1. 60 ewes,
2. royal delivery (mu-kux lugal),
3. from Naram-ili,
4. on behalf of (mu … -še3) Geme-Ninlila;
Rev. 1. Kuli, the fattener, took (them) over.
2. Month: Ezem-Šulgi (Drehem month 7).
3. Second year after: "the temple of Puzriš-Dagan was built" (= Šulgi 41).
Envelope
Obv. 1. 60 ewes, royal delivery,
2. from Naram-ili,
3. on behalf of Geme-[Nin]lila;
4. sealed document of Kuli, the fattener.
5. Month: Ezem-[Šul]gi.
Rev. 1. [Second year after: "the temple of] Puzriš-[Dagan was] built".
Seal 1. Kuli,
2. shepherd of the [mountain sheep] (udu kur-ra),
3. son of …[...].
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P105136/html, fetched 2026-12-14): u 'ewe' (u8), mu.DU 'delivery', lugal, ki … -ta, mu 'name' (mu … -še3 'on behalf of'), geme 'female worker' (in the PN), kurušda 'animal fattener', dab, Ezemšulgi (MN), e 'house/temple', Puzrišdagan (SN), du 'to build', sipad 'shepherd', udukurak 'a breed of sheep' (udu kur-ra). Persons: Naram-ili, Geme-Ninlila, Kuli.

Number: 1(geš2) = 60 (High).

Geme-Ninlila: a royal woman of Šulgi's court (often identified as one of Šulgi's wives/consorts [general prosopography; not verified this session]); deliveries 'mu PN-še3' were credited in her name.

Tablet vs envelope: the envelope repeats the content but replaces 'Kuli … i3-dab5' with 'kišib3 Kuli kurušda' (his sealed document) and carries his seal — the envelope, not the inner tablet, is sealed (High; typical Ur III practice). On the seal Kuli is 'shepherd of the mountain sheep' while the text calls him 'fattener' (Medium for the restoration [udu]).

Year: 'mu us2-sa e2 puzur4-iš-{d}da-gan ba-du3-a mu us2-sa-bi' = Šulgi 41 (CDLI wiki year_names_shulgi 41, 'Second year after the year: The temple of Puzriš-Dagan was built'). CDLI date field agrees (Š41, month 7). Š41 ≈ 2052 BC (MC). Month ezem-Šulgi = Drehem month 7 per CDLI.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim (tablet + envelope). B: ORACC lemmas. C: 60 checked. D: tablet's year wiki-checked; MC. E/F: count. G: none. H: Geme-Ninlila identification marked. No changes after the self-check.


## P432686 — RIME 4.04.01.02, ex. add119
- CDLI: https://cdli.earth/artifacts/432686
- One-line description: Another exemplar of Sîn-kašid's palace inscription (same text as P461837): "Sîn-kašid, mighty man, king of Uruk, king of Amnanum, built the palace of his kingship."
- Period: Early Old Babylonian (ca. 2000-1900 BC)
- Provenience: not given by CDLI
- Genre: Official or display (CDLI subgenre "witness")
- Museum no.: MM 0475 (Montserrat Museum, Barcelona, Spain)
- Dimensions: not given by CDLI
- Date (CDLI): Sin-kashid.00.00.00
- Publications: AuOr 15, pp. 69-98, p. 79 MM 475 (history)
- Images: /workspace/sumerian-tablets/batch5/P432686/P432686.jpg
- Selected by: second random draw (seed 20261217)
- **Category: Royal Inscriptions; Building**
- **Confidence: High**

### Plain English
```
This copy says the same as the other: Sîn-kašid, the mighty man, king of Uruk and king of Amnanum, built the palace of his kingship. Two signs in the line before the last are damaged and are restored from that other copy.
```

### Transliteration (CDLI ATF)
```
&P432686 = RIME 4.04.01.02, ex. add119 
#atf: lang sux 
@tablet  
@obverse  
1. {d}suen-ga-szi-id 
2. nita kal-ga 
3. lugal unu{ki}-ga 
4. lugal am-na-nu-um 
5. e2-gal 
@reverse 
1. nam-lugal-la#-ka#-ni 
2. mu-du3 
$ blank space 
```

### Tentative translation
```
Identical to P461837 (see that entry for translation and notes). Only difference: rev. 1 'nam-lugal-la#-ka#-ni' has damaged signs (la, ka), restored from the duplicate.
```

### Notes / uncertain words
Same lemmatization caveat as P461837 (no ORACC lemmas for this exemplar). Two Sîn-kašid exemplars in one random draw reflects how many copies of this inscription exist in CDLI (many 'add' exemplars of RIME 4.04.01.02) — a sampling artifact, not significant.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: see P461837. C–F: n/a. G: none. H: as P461837. No changes after the self-check.


## P123026 — OTR 091
- CDLI: https://cdli.earth/artifacts/123026
- One-line description: Ur III Girsu barley allocation: 54 bala-workers "staying (at home)" at 1 barig 3 ban2 each, total 16 gur 1 barig (arithmetic exact); captain Subišu'a; month Ezem-Šulgi; overseer the saĝĝa of Gatumdug.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: CULC 261 (Columbia University Library, New York, New York, USA)
- Dimensions: not given by CDLI
- Date (CDLI): 00.00.07.00 (month only)
- Publications: OTR 91 (primary); CUSAS 16, 31 (history)
- Images: /workspace/sumerian-tablets/batch5/P123026/P123026.jpg, /workspace/sumerian-tablets/batch5/P123026/P123026_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Labor; Rations (barley); Religion & Cult (temple household)**
- **Confidence: High**

### Plain English
```
Fifty-four bala workers who stayed at home were each given 1 barig 3 ban of barley, royal measure, a total of 16 gur 1 barig. The captain was Subišu'a. The month is Ezem-Šulgi, the seventh month at Girsu. The overseer was the temple administrator of Gatumdug.
```

### Transliteration (CDLI ATF)
```
&P123026 = OTR 091 
#atf: lang sux 
@tablet 
@obverse 
1. 5(u) 4(disz) erin2 1(barig) 3(ban2) sze lugal-ta 
2. sze-bi 1(u) 6(asz) 1(barig) gur 
3. erin2 bala tusz-a 
@reverse 
1. nu-banda3 su-bi-szu-a 
2. iti ezem-{d}szul-gi 
3. ugula sanga {d}ga2-tum3-du10 
```

### Tentative translation
```
Obv. 1. 54 workers (erin2), at 1 barig 3 ban2 of barley (by the) royal (measure) each:
2. their barley: 16 gur 1 barig;
3. bala-workers who stayed (at home) (tuš-a).
Rev. 1. Captain: Subišu'a.
2. Month: Ezem-Šulgi (Girsu month 7 per CDLI).
3. Overseer: the saĝĝa of Gatumdug.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P123026/html, fetched 2026-12-14): erin 'people, workers' (erin2), še 'barley', lugal ('royal', in 'še lugal' = barley by the royal measure), gur, bala 'to rotate' (erin2 bala 'workers of the bala-rotation'), tuš 'to sit' (tuš-a 'staying, idle/at home'), nubanda 'captain', saŋŋa 'temple administrator', Ŋatumdug (DN), ugula, Ezemšulgi (MN). Person: Subišu'a (Akkadian-looking).

Arithmetic (checked by script): 1 barig 3 ban2 = 90 sila per worker; 54 × 90 = 4,860 sila = 16 gur (4,800) + 60 sila (= 1 barig) → 16 gur 1 barig, exactly as stated (High). ≈ 4,860 L of barley; 90 sila ≈ 90 L per man (likely a month's ration; '1 barig 3 ban2' is higher than the common 60-sila worker ration [not verified]).

erin2 bala tuš-a: bala workers 'who were sitting' — usually understood as workers off-duty from their bala service, still receiving rations (Medium [not verified]). No year; month ezem-{d}šul-gi = month 7 per CDLI.

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C/F: 54 × 90 = 16 gur 1 barig exact. D: no year; month from CDLI. E: sila ≈ L. G: none. H: tuš-a interpretation Medium. No changes after the self-check.


## P221914 — Nik 1, 145
- CDLI: https://cdli.earth/artifacts/221914
- One-line description: ED IIIb Girsu (Lagaš) account of orchard produce — dates (red/black-tree, mixed), grapes, strings of apples and figs — delivered by gardeners (nu-kiri6) and received by En-iggal, captain of the Woman's House (e2-munus), for Bara-namtara, wife of Lugalanda, ruler of Lagaš; year 2. All four totals are exact.
- Period: ED IIIb (ca. 2500-2340 BC)
- Provenience: Girsu (mod. Tello)
- Genre: Administrative
- Museum no.: Erm 14145 (State Hermitage Museum, St. Petersburg, Russian Federation)
- Dimensions: not given by CDLI
- Date (CDLI): Lugalanda.02.00.00
- Publications: Nik 1, 145 (primary); FAOS 15/1, Nik 145 (history)
- Images: /workspace/sumerian-tablets/batch5/P221914/P221914.jpg, /workspace/sumerian-tablets/batch5/P221914/P221914_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217) — pre-Sargonic, not Ur III
- **Category: Agriculture (orchards); Food & Provisions; Women's household (e2-munus)**
- **Confidence: High for numbers; Medium for col. i 2 and some names**

### Plain English
```
Gardeners delivered orchard produce, and En-iggal, captain of the Woman’s House, measured it for Bara-namtara, wife of Lugalanda, ruler of Lagaš. Dingir-amu brought dates from the orchard at the Canal of LAK175. E-ku brought grapes and 120 strings of apples. Urki brought grapes, 80 strings of apples, and 8 strings of figs. Eta'e brought grapes, 120 strings of apples, and 10 strings of figs. The totals are 6 gur-saĝĝal 1 barig 1 ban of dates, 1 barig 3 ban 2 sila of grapes, 320 strings of apples, and 18 strings of figs. One line may say the dates are the declared amount. It is year 2.
```

### Transliteration (CDLI ATF)
```
&P221914 = Nik 1, 145 
#atf: lang sux 
@tablet 
@obverse 
@column 1 
1. 5(asz@c) 1(barig@c) 4(ban2@c) zu2-lum gesz si4 gesz ge6-da szarx(NE)-ra gur saggal 
2. gu3 de2-a-kam 
@column 2 
1. 2(barig@c) zu2-lum gesz si4 gesz ge6-da szarx(NE)-ra gal-gal 
2. 1(barig@c) 3(ban2@c) zu2-lum gesz si4 gal-gal 
3. kiri6 i7 LAK175-ka 
4. dingir-a-mu 
@column 3 
1. 5(ban2@c) 3(disz@t) sila3 gesztin 
2. 2(gesz2@c) nig2-du3-a {gesz}haszhur 
3. e2-ku4 
4. 3(ban2@c) la2 1(disz@t) sila3 gesztin 
@reverse 
@column 1 
1. 1(gesz2@c) 2(u@c) nig2-du3-a {gesz}haszhur 
2. 8(asz@c) nig2-du3-a {gesz}pesz3 
3. ur-ki 
4. 1(ban2@c) gesztin 
5. 2(gesz2@c) nig2-du3-a {gesz}haszhur 
6. 1(u@c) nig2-du3-a {gesz}pesz3 
7. e-ta-e11 
@column 2 
1. szu-nigin2 6(asz@c) 1(barig@c) 1(ban2@c) zu2-lum gur saggal 
2. 1(barig@c) 3(ban2@c) 2(disz@t) sila3 gesztin 
3. 5(gesz2@c) 2(u@c) nig2-du3-a {gesz}haszhur 
4. 2(u@c) la2 2(asz@c) nig2-du3-a {gesz}pesz3 
@column 3 
1. nu-kiri6-ke4-ne 
2. szu-a bi2-gi4 
3. en-ig-gal 
4. nu-banda3 
5. e2-munus-a 
6. e-ag2 
7. bara2-nam-tar-ra 
8. dam lugal-an-da 
9. ensi2 
10. lagasz{ki}-ka 2(|ASZxDISZ@t|) 
```

### Tentative translation
```
Obv. i 1. 5 gur-saĝĝal 1 barig 4 ban2 of dates of red trees and black trees, mixed —
2. it is the declared amount (gu3 de2-a-kam) (?).
ii 1. 2 barig of dates of red trees and black trees, mixed, extra-large;
2. 1 barig 3 ban2 of dates of red trees, extra-large:
3. orchard at the Canal of LAK175;
4. Dingir-amu.
iii 1. 5 ban2 3 sila of grapes,
2. 120 strings of apples:
3. E-ku4.
4. 3 ban2 less 1 sila of grapes,
Rev. i 1. 80 strings of apples,
2. 8 strings of figs:
3. Urki.
4. 1 ban2 of grapes,
5. 120 strings of apples,
6. 10 strings of figs:
7. Eta'e.
ii 1. Total: 6 gur-saĝĝal 1 barig 1 ban2 of dates;
2. 1 barig 3 ban2 2 sila of grapes;
3. 320 strings of apples;
4. 20 less 2 (= 18) strings of figs.
iii 1. The gardeners
2. delivered (it) (šu-a bi2-gi4);
3. En-iggal,
4. captain
5. of the Woman's House,
6. measured (it) out (e-ag2),
7. (for) Bara-namtara,
8. wife of Lugalanda,
9. ruler
10. of Lagaš. Year 2.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 ED IIIb lemmatization (oracc.museum.upenn.edu/epsd2/admin/ed3b/P221914/html, fetched 2026-12-14; refs/oracc_P221914.html): zulum 'date' (zu2-lum), ŋeš 'tree', su 'red' (si4), giggig 'black' (ge6), šar 'to mix' (šarx(NE)-ra), gur (gur saggal: saŋ + ŋal), gal-gal 'very big', kiri 'orchard', I7-LAK175-ka (watercourse name), ŋeštin 'grapes', niŋduʾa 'a string of fruit' (nig2-du3-a), hašhur 'apple', peš 'fig', šuniŋin 'total', nukirik 'gardener', šu … gi 'to return, deliver', nubanda 'captain', emi 'queen's household' (e2-munus), aŋ 'to measure', dam 'spouse', ensik 'ruler', Lagaš. Persons: Dingir-amu, E-ku4, Urki, Eta'e, En-iggal, Bara-namtara, Lugalanda.

**Line i 2 (disagreement).** 'gu3 de2-a-kam' could be read as the name Gudea + -kam ('it is Gudea's'), parallel to the gardener names after each later section. ORACC lemmatizes gu3 'voice' + de2 'to pour' — i.e. not a name; 'gu3 de2' = 'to call, declare'. Our choice: follow ORACC ('declared amount'), Medium-low; if a name, it would be an ED gardener Gudea, unrelated to the Lagaš II ruler (P417436). FAOS 15/1 was not consulted.

Metrology (ED Lagaš system, metrology.md: gur-saĝĝal = 4 barig = 144 sila; barig = 36 sila; ban2 = 6 sila). Checked by script:
- dates: 5 gur 1 barig 4 ban2 = 5·144 + 36 + 24 = 780 sila; + 2 barig (72) + 1 barig 3 ban2 (54) = 906 sila = 6 gur 1 barig 1 ban2 (6·144 + 36 + 6 = 906) ✓.
- grapes: 33 + 17 + 6 = 56 sila = 1 barig 3 ban2 2 sila ✓.
- apples: 120 + 80 + 120 = 320 strings = 5(geš2) 2(u) ✓; figs: 8 + 10 = 18 = '20 less 2' ✓.
All four totals exact. 906 sila ≈ 906 L of dates (1 sila ≈ 1 L).

Date: 'year 2' (ASxDIŠ-type numeral) of Lugalanda as ruler of Lagaš (CDLI date). Lugalanda reigned in the mid-24th century BC; absolute dates are disputed [no MC year given; not verified]. Bara-namtara was his wife, who ran the e2-munus (the later e2-mi2 / Baba temple household of Uru-inimgina's time) [general, not verified this session].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC ED IIIb. C/F: all totals checked by script with ED Lagaš units. D: Lugalanda year 2; no absolute date given. E: sila ≈ L. G: gu3 de2-a (ORACC 'declare') vs PN Gudea. H: col. i 2 Medium-low. Change after self-check: a wrong partial sum in the first draft of the dates bullet (834 sila for the first entry) was corrected to 780 sila.


## P106577 — BIN 05, 143
- CDLI: https://cdli.earth/artifacts/106577
- One-line description: Ur III Umma silver receipt: ⅓ mina from Lu-banda son of Duga and ⅓ mina (from) A.KA, the scribe — received by Akalla; year "the temple of Puzriš-Dagan was built" (Šulgi 39).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Umma (mod. Tell Jokha)
- Genre: Administrative
- Museum no.: NBC 05719 (Nies Babylonian Collection, Yale Babylonian Collection, New Haven, Connecticut, USA)
- Dimensions: not given by CDLI
- Date (CDLI): Šulgi.39.00.00
- Publications: BIN 5, 143 (primary); CBCY 3, 202, NBC 05719 (citation)
- Images: /workspace/sumerian-tablets/batch5/P106577/P106577.jpg, /workspace/sumerian-tablets/batch5/P106577/P106577_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Silver; Receipts & Transactions**
- **Confidence: High for amounts; Low for obv. 3 'A.KA'**

### Plain English
```
Akalla received one third of a mina of silver from Lu-banda, son of Duga, and one third of a mina from A.KA, perhaps, the scribe. The year is the one in which the temple of Puzriš-Dagan was built, the 39th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P106577 = BIN 05, 143 
#atf: lang sux 
@tablet 
@obverse 
1. 1/3(disz) ma-na ku3-babbar 
2. lu2-banda3{da} dumu du10-ga 
3. 1/3(disz) ma-na A.KA dub-sar 
4. a-kal-la szu ba-ti 
@reverse 
1. mu e2 puzur4-{d}da-gan ba-du3 
```

### Tentative translation
```
Obv. 1. ⅓ mina of silver:
2. Lu-banda, son of Duga;
3. ⅓ mina: A.KA (?), the scribe;
4. Akalla received.
Rev. 1. Year: "the temple of Puzriš-Dagan was built" (= Šulgi 39).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P106577/html, fetched 2026-12-14): mana 'mina', kugbabbar 'silver', dumu, dubsar, šu … ti 'to receive', e 'house/temple', Puzrišdagan, du 'to build'. Persons: Lubanda, Duga, Ayakala (a-kal-la). ORACC's lemma list also contains ugu (compound-verb element) and teĝ 'to be near' — apparently its reading of A.KA as ugu2 'debt/charge' (ugu2 dub-sar 'charged to the scribe'?) [Low; not verified]. Our choice: leave A.KA unresolved.

Metrology: ⅓ + ⅓ = ⅔ mina = 40 shekels ≈ 333 g of silver (1 mina ≈ 500 g, metrology.md). No total on the tablet.

Year: 'mu e2 puzur4-{d}da-gan ba-du3' = Šulgi 39 (short form of 39b 'Šulgi … built the house of Puzriš-Dagan'; CDLI wiki year_names_shulgi; the 'us2-sa' forms are Š40/41, cf. P105136). CDLI date field agrees. Š39 ≈ 2054 BC (MC).

Akalla (Ayakala) receiving silver at Umma in Š39 — the name recurs in this batch (P112435 Š37 borrower; the governor Ayakalla of ŠS 1–5, P210437/P211784). Whether these are the same man is not established [not verified].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas; A.KA left open. C: ⅔ mina = 40 shekels. D: tablet's year wiki-checked; MC. E: ≈ 333 g. F: n/a. G: A.KA reading. H: obv. 3 Low. No changes after the self-check.


## P106857 — BJRL 64, 110 63
- CDLI: https://cdli.earth/artifacts/106857
- One-line description: Ur III Drehem royal delivery of 160 kunga equids (donkey-onager hybrids): 93 male, 2 male one-eyed, 64 female, 1 "with both eyes set (?)", from Naram-ili, taken over by Ea-ili; 2nd (intercalary) month Šesdagu, Šulgi 44.
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Puzriš-Dagan (mod. Drehem)
- Genre: Administrative
- Museum no.: JRL 0956 (John Rylands Library, University of Manchester, Manchester, UK)
- Dimensions: 40.0 x 32.0 x 19.0 mm (H x W x T)
- Date (CDLI): Šulgi.44.02m.00 (intercalated) =? Šulgi.45.02.00
- Publications: BJRL 64, pp. 87-116, p. 110 no. 63 (primary)
- Images: /workspace/sumerian-tablets/batch5/P106857/P106857.jpg, /workspace/sumerian-tablets/batch5/P106857/P106857_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Livestock (equids); Deliveries; Royal Household**
- **Confidence: High (Low for obv. 4 descriptor)**

### Plain English
```
Ea-ili took over a royal delivery from Naram-ili of 160 kunga equids: 93 males, 2 one-eyed males, 64 females, and 1 whose two eyes are described in a phrase that is uncertain. The month is the second Šesdagu, an extra month. The year is the one in which Simurrum and Lullubum were destroyed for the ninth time, the 44th year of King Šulgi.
```

### Transliteration (CDLI ATF)
```
&P106857 = BJRL 64, 110 63 
#atf: lang sux 
@tablet 
@obverse 
1. 1(gesz2) 3(u) 3(disz) {ansze}kunga2-nita2 
2. 2(disz) {ansze}kunga2-nita2 igi asz 
3. 1(gesz2) 4(disz) {ansze}kunga2-munus 
4. 1(disz) {ansze}kunga2 igi min {ga2}gar-ra 
5. mu-kux(DU) lugal 
@reverse 
1. ki na-ra-am-i3-li2-ta 
2. e2-a-i3-li2 i3-dab5 
$ 1 line blank 
3. iti ses-da-gu7 min 
4. mu si-mu-ru-um{ki} u3 lu-lu-bu{ki} a-ra2 1(u) la2 1(disz)-kam-asz ba-hul 
```

### Tentative translation
```
Obv. 1. 93 male kunga-equids,
2. 2 male kunga-equids, one-eyed (igi aš),
3. 64 female kunga-equids,
4. 1 kunga-equid with two eyes 'placed' (?) (igi min ĝar-ra):
5. royal delivery (mu-kux lugal),
Rev. 1. from Naram-ili;
2. Ea-ili took (them) over.
3. Month: second Šesdagu (intercalary month 2).
4. Year: "Simurrum and Lullubum were destroyed for the 9th time" (= Šulgi 44).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P106857/html, fetched 2026-12-14): kunga 'an equid, probably a donkey-onager cross' ({anše}kunga2), nita 'male', munus 'female', igi 'face/eye' + aš 'one' (igi aš 'one-eyed'), min 'two', ŋar 'to place' (igi min ĝar-ra — sense unclear: perhaps 'with both eyes (restored?)' or a branding term [Low; not verified]), mu.DU 'delivery', dab, Ses.da.gu7 (MN), Simurrum, Lulubum, ara, lal, hulu. Persons: Naram-ili (also in P105136, Š41), Ea-ili.

Count (checked by script): 1(geš2) 3(u) 3 = 93; + 2; 1(geš2) 4 = 64; + 1 → 160 equids (no total on the tablet). A large royal delivery of hybrids — kunga were prized draught animals (P289918 in this batch has dead hybrids).

Date: 'iti ses-da-gu7 min' = the second (intercalary) Šesdagu (month 2). CDLI flags Š44 '=? Š45.02' — i.e. whether an intercalary month 2 belongs to Š44 or is really month 2 of the following year is questioned in the CDLI date field (disagreement noted; we follow the year name on the tablet: Šulgi 44b, CDLI wiki). Š44 ≈ 2049 BC (MC).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: 93, 64 and total 160 checked. D: tablet's year wiki-checked; MC; CDLI's '=? Š45' noted. E/F: counts. G: intercalary-month dating question. H: obv. 4 Low. No changes after the self-check.


## P109032 — DAS 310
- CDLI: https://cdli.earth/artifacts/109032
- One-line description: Ur III wool account balance for Ama-niĝdu: a surplus (diri) of 14⅔ (?) shekels of fine wool, and arrears (la2-ia3) of 1 mina 1⅓ shekels of 4th-quality wool; intercalary month Še-sag-ku5; year "the temple of Šara was built" (Šu-Suen 9).
- Period: Ur III (ca. 2100-2000 BC)
- Provenience: Girsu (mod. Tello) per CDLI (but the month and year names are Umma's — see notes)
- Genre: Administrative
- Museum no.: AO 27505 (Louvre Museum, Paris, France)
- Dimensions: not given by CDLI
- Date (CDLI): Šū-Suen.09.11d.00 (intercalated)
- Publications: DAS 310 (primary)
- Images: /workspace/sumerian-tablets/batch5/P109032/P109032.jpg, /workspace/sumerian-tablets/batch5/P109032/P109032_l.jpg  (_l = lineart)
- Selected by: second random draw (seed 20261217)
- **Category: Accounts & Balances; Textiles (wool)**
- **Confidence: Medium (the fraction sign in obv. 1 is uncertain)**

### Plain English
```
Ama-niĝdu’s balanced wool account shows a surplus of 14 and 2/3 shekels of fine wool, that fraction uncertain, and arrears of 1 mina 1 and 1/3 shekels of fourth-quality wool. The month is the extra Še-sag-ku. The year is the one in which the temple of Šara was built, the 9th year of King Šu-Suen.
```

### Transliteration (CDLI ATF)
```
&P109032 = DAS 310 
#atf: lang sux 
@tablet 
@obverse 
1. 1(u) 4(disz) gin2 2/3(|NINDA2x(SZE.2(ASZ))|)? siki saga diri 
2. la2-ia3 1(disz) ma-na 1(disz) gin2 igi-3(disz)-gal2 siki 4(disz)-kam us2 
@reverse 
$ blank space 
1. nig2-ka9-ak ama-nig2-du10 
2. iti diri sze-sag11-ku5 
3. mu e2 {d}szara2 ba-du3 
```

### Tentative translation
```
Obv. 1. 14⅔ (?) shekels of fine wool: surplus (diri);
2. arrears: 1 mina 1⅓ shekels of 4th-quality wool (siki 4-kam us2).
Rev. 1. Balanced account of Ama-niĝdu.
2. Month: intercalary Še-sag-ku5.
3. Year: "the temple of Šara was built" (= Šu-Suen 9).
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 Ur III lemmatization (oracc.museum.upenn.edu/epsd2/admin/ur3/P109032/html, fetched 2026-12-14): giŋ 'shekel', siki 'wool', sag 'fine' (saga), dirig 'surplus', laʾu 'arrears', mana 'mina', igi-3-ĝal2 '⅓', us 'of lesser quality' (4-kam us2 '4th grade'), niŋkas 'account' (nig2-ka9-ak), Ezemšesagkud (MN — ORACC lemma for še-sag11-ku5), e 'house/temple', Šara (DN), du 'to build'. Person: Ama-niĝdu (female name? [not verified]).

Fraction (obv. 1): '2/3(|NINDA2x(ŠE.2(AŠ))|)?' — CDLI writes the ⅔ with an unusual sign and a query; ORACC lemmatizes it only as a number 'n'. If ⅔ shekel, the surplus is 14⅔ shekels ≈ 122 g (1 shekel ≈ 8.33 g) (Medium-low).

Arrears: 1 mina 1⅓ shekels = 61⅓ shekels ≈ 511 g of 4th-quality wool. Surplus and arrears are in different qualities, so they are not netted on the tablet (High that no total is given).

Year and place: 'mu e2 {d}šara2 ba-du3' = Šu-Suen 9 (CDLI date; the Šara temple at Umma; ŠS 9 ≈ 2027 BC, MC [wiki line not re-quoted this session]). 'iti diri še-sag11-ku5' is an Umma-calendar intercalary month, and Šara is Umma's god, so an Umma origin would be expected; CDLI nevertheless gives Girsu and month '11d' [disagreement noted; not verified — the DAS edition was not consulted].

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: ORACC lemmas. C: 61⅓ shekels; ⅔ uncertain. D: ŠS 9 from CDLI (wiki not re-quoted, marked); MC. E: grams given. F: no total. G: CDLI provenience/month vs Umma calendar. H: fraction Low-medium. No changes after the self-check.


## P011000 — WF 043
- CDLI: https://cdli.earth/artifacts/11000
- One-line description: ED IIIa Šuruppak (Fara) field-allotment list: five holders (including a policeman/galla and a farmer) with plots of 2–9 iku; total 1 bur3 1 eše3 2 iku (= 26 iku, exact), (under) Luma.
- Period: ED IIIa (ca. 2600-2500 BC)
- Provenience: Shuruppak (mod. Fara)
- Genre: Administrative (fields)
- Museum no.: VAT 12427 (Vorderasiatisches Museum, Berlin, Germany)
- Dimensions: not given by CDLI
- Date (CDLI): none
- Publications: WF 43 (primary); ZA 66, pp. 156-195, p. 185 (citation); EDATS p. 3 (16) no. 078 (history)
- Images: /workspace/sumerian-tablets/batch5/P011000/P011000.jpg, /workspace/sumerian-tablets/batch5/P011000/P011000_d.jpg  (_d = detail photo)
- Selected by: second random draw (seed 20261217) — hit no. 12, at first overlooked because of its 5-digit id, and added at the end
- **Category: Agriculture (land allotment); Accounts**
- **Confidence: High for the numbers; Medium for the roles of individuals**

### Plain English
```
Five holders are allotted field: Memahnusa 5 iku, Abzu-kidu 5 iku, the policeman 9 iku, Ada-DUR 2 iku, and Anzu the farmer 5 iku. The total is 26 iku. The list is under Luma.
```

### Transliteration (CDLI ATF)
```
&P011000 = WF 043
#version: 0.1
#atf: lang sux
@tablet
@obverse
@column 1
1. 5(iku@c) GAN2
2. me-mah-nu-sa2
3. 5(iku@c) abzu-ki-du10
4. 1(esze3@c) 3(iku@c) gal5-la2
5. 2(iku@c) a-da-DUR2
@column 2
1. 5(iku@c) {d}anzu
2. engar
$ rest of column blank
@reverse
@column 1
1. an-sze3-gu2
2. 1(bur3@c) 1(esze3@c) 2(iku@c) GAN2
3. lum-ma
@column 2
$ column blank
```

### Tentative translation
```
Obv. i 1. 5 iku of field:
2. Memahnusa;
3. 5 iku: Abzu-kidu;
4. 1 eše3 3 iku (= 9 iku): the policeman (gal5-la2);
5. 2 iku: Ada-DUR2;
ii 1. 5 iku: Anzu,
2. the farmer.
Rev. i 1. Total:
2. 1 bur3 1 eše3 2 iku of field;
3. Luma.
```

### Notes / uncertain words
Lemmas follow the ORACC ePSD2 ED IIIa lemmatization (oracc.museum.upenn.edu/epsd2/admin/ed3a/P011000/html, fetched 2026-12-14; refs/oracc_P011000.html): engar 'farmer', galla 'policeman' (gal5-la2), guʾanše 'total' (an-še3-gu2, the Fara-period total term written in this order), PNs Memahnusa, Abzu-kidu, Ada-DUR2, Anzu, Luma. GAN2 = 'field' (iku).

**Reading note.** CDLI writes {d}anzu with the divine determinative; ORACC lemmatizes Anzu as a personal name (the farmer), not the god/bird — the context (a field holder) favors a PN (High).

Arithmetic (checked by script; metrology.md: 1 eše3 = 6 iku, 1 bur3 = 18 iku): 5 + 5 + 9 + 2 + 5 = 26 iku; total 1 bur3 1 eše3 2 iku = 18 + 6 + 2 = 26 iku — exact. 26 iku ≈ 9.4 ha (1 iku ≈ 0.36 ha).

Luma (rev. i 3) follows the total; probably the official responsible for the allotment or the name of the group (Medium). Fara lists of this kind usually record subsistence fields (allotted to dependents) [general, not verified this session]. No date formula; ED IIIa ≈ 2600–2500 BC (CDLI period).

### Revised after review (2026-12-14)
Self-review against methodology.md (no external review yet). A: ATF verbatim. B: lemmas from live ORACC ED IIIa. C/F: total exact. D: no date; period only. E: iku ≈ 0.36 ha. G: {d}anzu divine (CDLI) vs PN (ORACC). H: role of Luma Medium. No changes after the self-check.
