# Plot My Learning — Public Edition (Foundation to Year 10)

**From where you are to where you want to go.**

Plot My Learning is a free learning planner for families, especially homeschooling families.
Choose your child's current level and something they would like to learn. The planner suggests
the earlier topics to cover first, step by step, and lets you save the path as a Word or PDF file.

- 2,445 topics from the **Australian Curriculum, Version 9.0, Foundation to Year 10**
- Search in plain words (for example “adding fractions” or “water cycle”), with help for small spelling mistakes
- A rotating 3D map of topics, coloured by subject
- Save your path as **Word** or **PDF**
- Works **completely offline**. No account, no sign-in, no payment, no tracking. Nothing you type leaves your computer.

## Download and open

1. Go to the **Releases** page of this repository and download `PlotMyLearning-6.7-Public.html`.
2. Open it:
   - **Windows:** double-click the file. It opens in Edge, Chrome or Firefox.
   - **Mac:** double-click the file. It opens in Safari or Chrome. (If it opens in another app, right-click → Open With → Safari.)
   - **iPad / phone:** save the file to Files, then tap it.
3. Pick a level, type what your child wants to learn, and choose a topic.

The file is about 5 MB and needs no internet connection after download.

## Please keep in mind

- **Years Foundation to 10 only.** Senior years (11–12) are not included in this edition.
- **This is not an official curriculum tool.** It is not made, checked or endorsed by ACARA or any education authority.
- **Paths are suggestions.** Most links between topics were generated from school level and subject similarity and have not been checked one by one by a teacher. Use your own judgement, and your child's teacher's if they have one.
- A grade is only a starting estimate. It never stops you choosing a harder goal.

## Feedback

**Send feedback:** wzsgrant-asncta+feedback@mail.grokbot.com

The Feedback button opens an email to this address in your email app, already filled in. If you have no
email app, use the Copy button and send it yourself. Nothing is sent automatically.
If you report a problem on GitHub, **please do not include your child's name, age, school
or any other personal details.**

## For developers

You need Python 3 and Node.js. No packages to install.

```sh
python3 tools/build.py            # builds release/PlotMyLearning-6.7-Public.html
sh tests/run-all.sh               # builds into a temporary folder and runs all offline tests
python3 tests/browser_test.py release/PlotMyLearning-6.7-Public.html   # optional, needs Playwright
```

- `src/` — the app (HTML, CSS and JavaScript).
- `data/curriculum.sql` — all curriculum data as plain SQL text.
- `tools/` — build script, route reference (`route.py`) and link builders (`link.py`, `map.py`).
- `tests/` — offline tests.

## Licence

- Program code: MIT — see [LICENSE](LICENSE).
- Curriculum content: © ACARA, CC BY 4.0, modified — see [DATA-LICENSE.md](DATA-LICENSE.md) for the full attribution.

ACARA does not endorse this product.
