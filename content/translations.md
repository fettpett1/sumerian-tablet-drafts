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
