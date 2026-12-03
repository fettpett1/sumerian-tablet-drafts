# Ten random untranslated Sumerian-catalogued tablets from CDLI — tentative translations

Prepared 2026-12-03 (America/Chicago). Selection method: 400 random artifact IDs drawn uniformly from 1-529,999 (Python random.sample, seed 20261203); each fetched from the CDLI API (https://cdli.earth/artifacts/<id>.json) and kept only if language = Sumerian only, an ATF transliteration exists, the ATF has no '#tr.' translation line, and a photo exists at /dl/photo/. 29 of 400 qualified; the first 10 in draw order were used. Scripts: sample.py, fetch.py.

**Caveats:** 'No translation' means none on CDLI; some may have translations in print. All translations below are my own tentative work from CDLI's transliterations, not checked by a specialist. Metadata is exactly as returned by CDLI; dimensions are listed only where CDLI gives them.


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
- **Confidence: Medium-high**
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
3. of the nin-dingir priestess of (the god) Lugal-Marda,
4. delivered (mu-kux);
5. via Lu-kalla, the cupbearer.
Rev. 1-2. Puzur-Erra received it
3. in Tummal.
4. Month: Akiti.
5. Year after the year: "Simurrum and Lullubum were destroyed for the 9th time" (= Šulgi 45).
Left edge: 14 shekels of silver, the weighed amount (nig2 ki-la2).
```

### Notes / uncertain words
Formula 'la2-ia3 su-ga' = arrears that have been made good/replaced (ePSD2 su.g 'to replace, repay'). Ambiguous whether the 'overseer of millers' belongs to the nin-dingir (i.e. 'the overseer of the millers of the nin-dingir') or the two are separate parties; I take it as one phrase. 'nig2 ki-la2' on the edge read as 'weight/weighed amount' — tentative. Puzur-Erra is a well-known Drehem receiving official.


## P325361 — CUSAS 01, 036

- CDLI: https://cdli.earth/artifacts/325361 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/325361)
- One-line description: Proto-cuneiform (Uruk III) livestock account, apparently including equids; numbers + ideographic signs, not a sentence text.
- Period: Uruk III (ca. 3200-3000 BC)
- Provenience: uncertain (mod. uncertain)
- Genre: Administrative — animals, including equids
- Museum no.: CUNES 51-01-114 (Department of Near Eastern Studies, Cornell University, Ithaca, New York, USA)
- Dimensions: 75.0 x 47.0 x 17.0 mm (H x W x T)
- Publications: CUSAS 1 36 (primary)
- Images: /workspace/sumerian-tablets/P325361/P325361.jpg, /workspace/sumerian-tablets/P325361/P325361_d.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Low**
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
Obv. col. ii: 5 SAL (female animals); 1 SZA3; [2] U4x3 ('3-year-olds'?); 2 U4x2 ('2-year-olds'?); 5 AMAR U4x1 ('young, 1-year-old'?).  -> subtotal 15
Rev. col. i: 18 KISZ NAM2 ERIN (a total or heading with official titles?)
Rev. col. ii: 2 MUN; 16 |DU8xAMAR| U2
Rev. col. iii: 2 MUN; 15 SAL (= the 15 of obv. ii? see notes); 1 KUR (male?)
Rev. col. iv: 10 UDU (sheep)
```

### Notes / uncertain words
The U4xN57 signs are generally understood as age-class markers for animals (1/2/3 'years'), AMAR = young animal, SAL = female, KUR often = male (in the slave/animal lists). My arithmetic check: obv. col. ii sums to exactly 15, matching '15 SAL' on rev. col. iii, which supports reading the reverse as summary totals (15 female animals made up of the age classes on the obverse). Readings of BAR, DUB, MUN, NAM2 ERIN and |DU8xAMAR| here are unresolved (possibly titles, personal/institutional designations or animal categories); CDLI's genre note says 'animals, including equids', but I cannot confidently identify which sign marks equids. Treat everything beyond the numbers as hypothesis.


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
2. 2 (pairs of) suhub-boots, (with) fulled, multicoloured cloth, (for) Šu-Kabta, pair(s);
3. 1 (pair of) sandals of duhšia-(leather/inlay),
4. (with) fulled reddish(?) cloth, (for) Šu-Kabta, pair;
5. 1 (pair of) sandals, cloth [...], (for) Šu-Kabta, pair.
Rev. 1. 1 (pair of) sandals [...], pair;
2. 2 aktum-sashes (tug2 ib2-la2 aktum2), ... (du5?-ba), set with duhšia.
(seal impression)
3. From Adad-illat
4. Šu-Ninisina, the barber,
5. received.
6. Month: Ubi-gu (month iv).
7. Year: "the en-priest(ess) of Inanna of Uruk was chosen by omen" (= Ibbi-Suen 2).
Seal: Šu-Ninisina, son of Ibšu-x(?), servant of Šu-Kabta.
```

### Notes / uncertain words
e2-ba-an = 'a pair'. du8-szi-a (duhšia) is a coloured stone/inlay material (or a decorated leather) — exact sense uncertain. 'tug2 sag-ge6' and 'du5?-ba' are not secure; 'su4-a' read as 'reddish'. Šu-Kabta is the head of the Garšana estate; whether items are 'for' him or 'of the Šu-Kabta type' is my interpretation. Gist agrees with CDLI's own genre note ('Shu-Ninisina received a variety of waterproofed leather goods from Adad-illat').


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
- **Confidence: High (except one word)**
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
Rev. 1. mu-sza (?);
2. 2 gur 2 barig: Šara-zame.
3. Total: 32 gur 2 barig of barley,
4. from the new mill house (e2-kikken gibil).
5. Month: Še-kar-ra-gal2-la.
6. Year after: "the throne of Enlil was fashioned" (= Amar-Suen 4).
```

### Notes / uncertain words
Arithmetic checks: 10+10+10+2;2 = 32 gur 2 barig. Rev. 1 'mu-sza' is unclear to me (possibly a damaged/abbreviated word or a name element); left untranslated. 1 gur (royal) = 300 sila (~300 litres).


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
- **Confidence: Medium-high (structure and numbers); medium for technical terms**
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
For each of three districts the tablet lists (a) wool weighed 'by the great stone' (na4-mah-ta), (b) a surcharge at a fixed rate per talent (gu2-na ... -ta: 5 5/6 minas 2 1/2 shekels per talent for the first group; 6 minas 4 shekels for Girsu; 5 minas 19 1/2 shekels for Kinunir), (c) 'its capital/addition' (sag-bi) and (d) the converted total 'weighed out' (ba-la2), then (e) deficits (la2-ia3): wool still owed by shepherds, by 'nagabtum' sheep, 'lambs not plucked last year' (sila4 nu-ur4 im-ma), 'wool of standing fat-tailed sheep' etc.
- First group (shepherds + Lu-Ningirsu): 280 talents 35 minas weighed -> +27 talents 57 minas -> 308 talents 32 minas weighed out; deficit 12 talents 50 1/3 minas.
- 'Deficits, in Girsu': 30 talents 8 minas -> +3 talents 3 minas -> 33 talents 11 minas; deficit wool 7 talents 56 1/3 minas.
- 'Deficits, in Kinunir and Nigin': 304 talents 37 minas -> +27 talents 2 minas -> 331 talents 39 minas; deficit 6 talents 48 minas; unplucked lambs 21 talents 32 2/3 minas.
- 'Deficits, in Guabba'.
Grand totals: weighed out (673?) talents 22 minas; deficit wool 29 talents 52 2/3 minas; lamb wool 36 talents 3 1/3 minas; nagabtum-sheep deficit 1 talent 58 minas; overall 741 talents 15 minas. Year: Amar-Suen (became) king (= AS 1).
```

### Notes / uncertain words
I verified the arithmetic: 280;35 + 27;57 = 308;32; 30;08 + 3;03 = 33;11; 304;37 + 27;02 = 331;39; and the surcharges match the stated per-talent rates (e.g. 280.6 talents x 5.83 minas ~ 27 talents), which supports the interpretation that wool weighed on a heavier 'great stone' was converted to standard weight. The three ba-la2 totals sum to 673 talents 22 minas: the minas match the grand-total line, but the ATF there reads '2(gesz'u) 3(asz)' (= 1203), so either the transliteration or the scribe has an error there — flagged, not resolved. Grand total check: 673;22 + 29;52 2/3 + 36;03 1/3 + 1;58 = 741;16, vs. 741;15 written (1 mina off). 'na-gab2-tum' (Akk. nakkamtum? a storehouse/institution) and 'sag-bi' are tentative. 1 talent = 60 minas ~ 30 kg, so ~741 talents is ~22 tonnes of wool.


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
3. 2 shekels of oil:
4. Kalkala, armed man (lit. 'man of the weapon');
5-7. 2 sila beer, 2 sila bread, 2 shekels oil:
Rev. 1. En-u-gin-e(?), armed man;
2-4. 2 sila beer, 2 sila bread, 2 shekels oil:
5. Ursasa, armed man.
6. Month: Mu-šu-du7.
7. Year: "the en-priest of Gaeš was installed" (= Amar-Suen 9).
```

### Notes / uncertain words
Standard Girsu 'messenger text' type. The middle personal name 'en-u4-gin7-e3' ('the lord came out like the day/sun') is read as a name; its normalisation is uncertain. 1 sila ~ 1 litre.


## P227866 — CBS 02137

- CDLI: https://cdli.earth/artifacts/227866 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/227866)
- One-line description: Old Babylonian Nippur school tablet: excerpts of the lexical list 'OB Lu' (Sumerian titles and professions).
- Period: Old Babylonian (ca. 1900-1600 BC)
- Provenience: Nippur (mod. Nuffar)
- Genre: Lexical — Obv: OB Lú; Rev: OB Lú Exercise tablet (Sum. ideogram).  Rev. OB Proto lu. Obv. Forer. Hh I-II/ana itti#u? Jon Taylor: this is P-Lu2: sagi (written without SILA//3). 1   #u-du//8-a 2   #u-du//8-a-gal 3   #u-du//8-a-tur 4   #u-du//8-a-lugal 5   #u-du//8-a-na-TUR?-na 6   #u-du//8
- Museum no.: CBS 02137 (Penn Museum, Philadelphia, Pennsylvania, USA)
- Dimensions: not listed
- Images: /workspace/sumerian-tablets/P227866/P227866.jpg  (_l = lineart, _d = detail photo)
- **Confidence: Medium-high for the common titles; low for rare ones**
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
A list of Sumerian professional titles (one per line, no sentences). Obverse col. i: cupbearer; chief cupbearer; junior cupbearer; royal cupbearer; cupbearer of the princeship(?) (nam-dumu); cupbearer of the en-ship; cupbearer of the ereš-(priestess)ship; cupbearer of the army; watchman (ennuganum, Akkadianised form); watchman (ennuga); doorkeeper; chief doorkeeper; house doorkeeper.
Rev. col. i: vizier-doorkeeper(?); vizier of the courier(s); vizier of the courier-man; vizier of the Amorites; vizier of the governor; vizier of the temple administrator; bronze-holder (zabar-dab, a court/temple office); chief of the assembly; expert of the assembly; counsellor (ki-adgigi); chair-bearer (guzala); commissioner (rabisum, an Akkadian loanword, twice); 'reed of the right side' (qanûm a2-zi-da, obscure).
Rev. col. ii: governor of Nippur (guenna); governor (ensi); temple administrator (sanga); master craftsman/teacher (ummia); [...]; šatam-official; šatam of the king; of the palace; of the palace gate; of the great gate(?); of the meat house; of the weaving house; of the fattening house (twice).
Rev. col. iii: scribe [...] (x6); scribe 'gal2?-tak4-a' (obscure); scribe of votive offerings (a-ru-a); scribe of the inspection(?) (kuru7-ak); scribe of 'umun2' (craft/knowledge?); field scribe / surveyor (dub-sar a-sza3-ga); cadastral official (sa12-du5); trusted official (nir-gal2?).
Rev. col. iv: chief barber(?) (kindagal, twice); [GAL]-KAK; courtier (tiru); palace servant (dumu e2-gal); 'follower of the king' (lugal-a-ra-us2-sa); šarabdu official; ešabdu official; barber (šu-i); royal barber.
```

### Notes / uncertain words
ATF links each line to the composite OB Nippur Lu (Q000047), which made identification easier. Many titles are only conventionally rendered (šatam, šarabdu, ešabdu, kindagal, sa12-du5) and several damaged lines are unread. The two 'sukkal' readings as 'vizier' could also be 'messenger/minister'. This is an exercise tablet, so scribal repetitions (e.g. 'rabisum' twice) are expected.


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
5. Inspected (gurum2), the 11th day,
6. field E-mah.
Rev. 1. Sealed document of Lugal-kuzu.
(seal impression)
2. Month: Lisi.
3. Year: "Kimaš, Hurti and their land were destroyed in one day" (= Šulgi 46).
Seal: Lugal-kuzu, scribe.
```

### Notes / uncertain words
'a2 5 sila3-ta' = hire of 5 sila each (per day), standard for hired men (hun-ga2). '20 sar-ta' is read as the reed area each man cut (1 sar ~ 36 m²); could alternatively be a work quota. 'GAN2 ur-{d}en-lil2-la2' could be 'field' or 'plot' of Ur-Enlila. 'gurum2 u4 11-kam' could equally mean 'inspection: 11 days' (i.e. 11 days of work) — ambiguous.


## P113242 — MVN 01, 209

- CDLI: https://cdli.earth/artifacts/113242 (old URL https://cdli.mpiwg-berlin.mpg.de/artifacts/113242)
- One-line description: Ur III Umma receipt: fish oil and milk(?) received by Nur-ili.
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
2. 2 sila of 'big' milk (ga gal-gal),
3. Nur-ili
4. received.
Rev. 1. Month: Dumuzi.
2. Year: "Simurrum was destroyed" (= Ibbi-Suen 3).
```

### Notes / uncertain words
'ga gal-gal' (lit. 'large/great milk') is uncertain — possibly a milk product category or a quantity/quality descriptor; I could not pin it down. i3-ku6 = 'fish oil'.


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
- **Confidence: Low-medium**
- Categories: Labor Records; History & Royal Inscriptions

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
Obv. col. i-iii: Teams of men (13, 13, 10, 13, 8, 9, 10...) are each assigned a length of canal work at a rate 'per man' (lu2 1-še3 ... -ta, e.g. 4 cubits 2 fingers each), with the team total ('its work', kin-bi, given in eš2 / ninda / gi / cubits / šu-du3-a) and the team leader's name (Ur-Šerda, Inimdu, U2-U2, Dam-dingirmu, Šeš-ludu, Emelamsu, Inimmanizi). Subtotal: 76 men, work 30 ninda 4 cubits 1 šu-du3-a, 'canal work hoed' — '(of the) brothers standing(?)' (šeš gub-ba-kam).
Col. iii-v: a second round: 72 1/2 men, rate 3 cubits each, same leaders; subtotal 1 1/2 eš2 5 gi 1 cubit... '(of the) brothers seated(?)' (šeš tuš-ša4-kam).
Col. v-rev. col. iv: individual allotments by person and occupation: plough-leaders (sag-apin), Dal-mušen, Di-Utu, farmer of the ki-gub field, gardener, Geškinti, boatman, potter, swineherd (Lugal-pa'e), Zamu the szagan-kesz2(?), forester (lu2 tir), Lu-šinig, herder of the šagan-asses(?), shepherd of wool sheep, Dingir-šešmu & Lu-kurebigi (unu3-herders), oxherd Ur-Dumuzi, fishermen of sweet water, (men of) Amargiri, brewers (lu2 lunga), storekeepers (agrig), scribes, overseers of the wool place, Malga, Šeštur (lu2 igi-nigin2), fuller Ur-šul, Gabdan, leather-worker En-ku, doorkeeper Ur-du, Kinum the ka-šagan(?), Urni 'man of hot water', En-ušure 'man of the treasury', cook, cupbearer, sukkal, Lugal-dalla the sanga of Pasira.
Rev. col. iv: Total: 40 ninda 3 gi 1 cubit of work done, (as) the {geš}har.
Rev. col. v-vi: 'Up to the bank (gu2-an-še3): 90 ninda 2 fingers(?) 5 (?) of work done. The canal "Ningirsu is trusted from Nippur" was dug (hoed); Urukagina, king of Lagaš, at the tail-end (kun) of the Ubur field — En-iggal, the nu-banda (official) — built it for him (mu-na-du3). Year 1.'
```

### Notes / uncertain words
Units (ED Lagaš length system): eš2 'rope' = 10 ninda; 1 ninda = 2 gi = 12 cubits (kuš3); šu-du3-a ~ 1/3 cubit; šu-si = finger. The meaning of 'i3-szi-ti' (team/group?), 'szesz gub-ba' vs 'szesz tusz-sza4' (two shifts? first/second?), '{gesz}har' and the last line's arrangement are uncertain, as are several occupation words (szagan-kesz2, ka-szagan, lu2 igi-nigin2). The canal name i7 {d}nin-gir2-su-nibru{ki}-ta-nir-gal2 is attested in Urukagina inscriptions. The tablet is cited in ASJ 6 (pp. 33-53), so a scholarly discussion exists, though CDLI shows no English translation.
