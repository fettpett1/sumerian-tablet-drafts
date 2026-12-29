# Sumerian Tablet Drafts

A static website of tentative English translations of Sumerian cuneiform tablets. Each tablet is shown with its CDLI photograph, the ATF transliteration, a draft translation, and a confidence badge. Every English text is labeled as an unreviewed, machine-assisted draft.

Photographs and transliterations are from the [Cuneiform Digital Library Initiative](https://cdli.earth/). The English was not written or reviewed by CDLI.

## Build

The site is plain HTML, CSS, and a few lines of JavaScript. Python 3.9+ is enough. No packages.

```bash
python3 scripts/build.py
```

The output is the `dist/` folder. Open it with any static server:

```bash
python3 -m http.server -d dist 43123
```

Then visit `http://127.0.0.1:43123/`.

`dist/` is gitignored. Commit the source under `content/` and rebuild wherever the site is hosted.

## Add a tablet

1. Add a folder `content/tablets/P123456/` containing:
   - `P123456.jpg`, the photograph. Optional `P123456_l.jpg` (line drawing) and `P123456_d.jpg` (detail). Any image whose name ends in `_l` or `_d` is treated that way. Other images are photographs.
   - `thumb.jpg`, a small square-ish preview for the index. If you omit it, the build uses the photograph.
   - `transliteration.atf`, `artifact.json`, and `meta.json` if you have them. The pages do not require those files. `meta.json` may repeat the categories, but the line in `translations.md` is what the site uses.
2. Add a section to `content/translations.md`, after the introduction and in the order you want on the index. A section looks like this (the fences are three backticks):

    ## P123456 — Museum designation

    - CDLI: https://cdli.earth/P123456
    - Description: One sentence about what the text is doing.
    - Period: Ur III (ca. 2100-2000 BC)
    - Provenience: Umma (mod. Tell Jokha)
    - Genre: Administrative
    - Language: Sumerian
    - Museum no.: …
    - Dimensions: not recorded by CDLI
    - Date: …
    - Publications: …
- **Confidence: Medium-high**
- Categories: Receipts & Transactions; Labor Records

The description field may be named `One-line description`. A confidence line may be wrapped in `**bold**`. Unlabeled fences under `### Transliteration` and `### Tentative translation` are read as the transliteration and the English.

    ```atf
    &P123456 = …
    ```

    ```translation
    Obverse
    1. …
    ```

    Notes in paragraphs. This is the place for uncertain signs and for anything a reader should not trust.

`Categories` is a semicolon-separated list. Names must match the fixed list below. If the line is missing, or a name is not on the list, the tablet is filed under **Other**. A tablet may have more than one category.

`- Parallel source:` is optional. When a tablet’s English was guided by a published translation that CDLI does not carry, put that source on this line, name and URL together. The tablet page then shows a notice and credits that source alongside CDLI. Example: `ETCSL composition 2.5.4.11, https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.2.5.4.11`.

`Confidence` is shown in full on the badge, including labels such as `Medium-high` or `High (except one word)`.

The introduction at the top of `translations.md`, everything before the first `## P…` heading, is the About page. Put the selection note and the caveats there.

A `### Revised after review …` section after the notes is shown as a dated revision box on the tablet page. If a tablet has no such section, the box is left off. The translation stays labeled as an unreviewed draft.

`### Plain English` is optional. Put an everyday retelling in a fenced block under that heading, with no line numbers or sign names. The build shows it after the photographs and before the transliteration, labeled as part of the unreviewed draft. If a tablet has no Plain English section, that block is left off the page.

Rebuild with `python3 scripts/build.py`.

## Categories

In this order, including categories that have no tablet yet:

1. Receipts & Transactions
2. Accounts & Inventories
3. Labor Records
4. School Work
5. Scholarly/Lexical Texts
6. Religion & Mythology
7. History & Royal Inscriptions
8. Letters
9. Legal Texts
10. Royal & Votive Inscriptions
11. Literary
12. Offerings & Cult
13. Livestock
14. Textiles
15. Metals
16. Tools & Equipment
17. Cereals & Foodstuffs
18. Agriculture
19. Agriculture (orchards)
20. Agriculture (irrigation)
21. Fish & Fishing (?)
22. Letters & Orders
23. Labor & Personnel
24. Household Goods & Furniture
25. Food & Provisions
26. Lexical & School Texts
27. Accounts
28. Accounts & Balances
29. Agriculture & Irrigation
30. Agriculture (grain transport)
31. Agriculture (land allotment)
32. Agriculture (plow teams)
33. Boats
34. Building
35. Building & Dedication
36. Deliveries
37. Deliveries (mu-kux)
38. Expenditures
39. Food & Provisions (barley)
40. Grain & Flour
41. Labor
42. Labor & Wages
43. Leather
44. Legal Texts (sale)
45. Legal/Administrative procedure
46. Livestock (equids)
47. Livestock (wild animals)
48. Oaths
49. Prosopography
50. Rations & Allotments
51. Rations (barley)
52. Raw Materials
53. Religion & Cult
54. Religion & Cult (festivals)
55. Religion & Cult (royal ancestor cult)
56. Religion & Cult (temple household)
57. Royal Household
58. Royal Inscriptions
59. Royal Inscriptions / Votive
60. School & Scribal Life
61. Seals
62. Seals (envelope)
63. Silver
64. Slavery
65. Temple administration
66. Textiles (wool)
67. Trade & Merchants
68. Transport (boats)
69. Travel
70. Wild animals
71. Wisdom & Proverbs
72. Women's household (e2-munus)
73. Administrative & Economic
74. Animals
75. Grain & Rations
76. Incantation
77. Labor & Work Orders
78. Lexical
79. Lexical (drawn from the literary pool)
80. Lexical, Sumerian-Akkadian (drawn from the literary pool)
81. Literary (catalogue)
82. Literary catalogue or liturgical list
83. Literary letter
84. Literary letters
85. Literature & School Texts
86. Loans & Legal
87. Metal & Objects
88. Royal inscription
89. Royal/Votive Inscriptions
90. administrative-style copy
91. Other

The list lives in `CATEGORIES` in `scripts/build.py`. Empty categories get a page that says “No tablets yet.” The home page can filter by the same list, and the header menu links to each category page.

## Base path

Links and image paths are relative, so the same `dist/` folder works at the root of a domain and at a project path such as `https://<user>.github.io/<repo>/`. You do not set a base path for GitHub Pages.

If a host needs root-absolute URLs, set one:

```bash
# site.config.json:  "basePath": "/repo-name"
# or, for a single build:
BASE_PATH=/repo-name python3 scripts/build.py
```

Use a leading slash. `BASE_PATH` overrides `site.config.json` when it is set, including when it is set to an empty string.

## Deploy on GitHub Pages

This project’s git remote may be somewhere other than GitHub. Pages runs on a public GitHub repository.

1. Create a public GitHub repository and push the `main` branch to it.
2. In the repository, open **Settings → Pages → Build and deployment**, and set **Source** to **GitHub Actions**.
3. The workflow in `.github/workflows/pages.yml` runs `python3 scripts/build.py` and publishes `dist/`.
4. The site will be at `https://<user>.github.io/<repo>/`. This repository’s `site.config.json` sets `basePath` to `/sumerian-tablet-drafts` so asset links match `https://fettpett1.github.io/sumerian-tablet-drafts/`. For a different repository name, change `basePath` to `/<repo>` before building.

To publish without Actions, build locally and push the *contents* of `dist/` to a `gh-pages` branch, then set Pages to deploy from that branch.

What you have to do yourself: create the GitHub repository if this project is not already on GitHub, push `main`, and turn Pages on. The workflow does not enable Pages by itself. The first run needs the `github-pages` environment, which GitHub creates when you choose GitHub Actions as the source.

## Deploy on Vercel

If you would rather attach the repository to Vercel:

- Build command: `python3 scripts/build.py`
- Output directory: `dist`
- Leave `basePath` empty. Vercel serves the site at the root of its domain.

No server, database, or API key is required.
