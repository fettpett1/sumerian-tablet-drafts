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

# Batch 3: ten untranslated tablets from CDLI — tentative translations

Prepared 2026-12-03 (America/Chicago) by Cuneiform Scholar. Filters as in batches 1-2: CDLI catalogue language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, a photo exists at /dl/photo/, and the ATF is 80-1,800 characters long (so each text can be checked in full). Batch-1 and batch-2 P-numbers and every tablet already on the site were excluded.

**Selection method (aimed at variety):**
- **Genre draws:** CDLI search API (genre = Letter, Legal, Royal Inscription, Literary; language = Sumerian), first 100-300 results per genre (genre_pool3.py, genre_pool3.json), shuffled with Python random.sample (seed 20261206) and checked in order (genre_sample3.py, genre_sample3.log). Kept: 2 legal (P121569, P142070), 2 letters (P134762, P100405), 1 royal inscription (P519407; the only qualifying one among 48 checked), 1 literary (P010263).
- **Ur III administrative:** 400 random IDs from P100000-P149999 (seed 20261207, admin_sample3.py), keeping Ur III administrative texts and one per provenience: P110158 (Girsu), P106691 (Umma), P142365 (Drehem), P121545 (Nippur).
- Data and images downloaded with fetch3.py (batch-2 fetch.py with the new ID list).

**Sources used:** CDLI artifact data, ATF and photos; ePSD2 glossary and the ORACC lemmatized Ur III corpus (oracc.museum.upenn.edu, via curl -k); CDLI wiki year-name, calendar and metrology pages; for the two non-administrative texts, the published abstracts and summaries named on each tablet (the full articles were not consulted). The reference library is in /workspace/cuneiform-reference/.

**Caveats:** 'No translation' means none on CDLI. Several of these are published (see Publications), and two (P519407, P010263) have modern editions with translations that I have not seen. All English below is my own tentative work from CDLI's transliterations, not checked by a specialist. Uncertain readings are marked '(?)' and discussed in the notes. Metadata is as returned by CDLI; dimensions are listed only where CDLI gives them.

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
