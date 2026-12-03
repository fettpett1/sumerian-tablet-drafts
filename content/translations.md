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
