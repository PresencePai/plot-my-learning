# Plot My Learning

**From where you are to where you want to go.**

Choose your child's current level and what they'd like to learn. Plot My Learning maps out a suggested path between the two.

**Free. Offline. No account required.**

![Plot My Learning home page](docs/screenshots/home.png)

You can save the suggested path as a Word or PDF file.

![A suggested learning path for electrical circuits, starting from Year 2](docs/screenshots/learning-path.png)

- 2,445 topics from the **Australian Curriculum, Version 9.0, Foundation to Year 10**
- Search using everyday language, such as “adding fractions” or “water cycle”, even with minor spelling mistakes
- A rotating 3D map of topics, coloured by subject
- Save a path as **Word** or **PDF**
- Works **completely offline**. No account, no sign-in, no payment, no tracking. Your learning data stays on your device. Feedback is only sent if you choose to send it.

## Download and use in 3 steps

1. **Download.** Open the [Releases](../../releases) page and download `PlotMyLearning-6.8-Public.html` (or the `.zip`, then unzip it).
2. **Double-click the file.**
   - **Windows:** it opens in Edge, Chrome or Firefox.
   - **Mac:** it opens in Safari or Chrome. If it opens in another app, right-click the file, choose **Open With**, then **Safari**.
3. **Use it.** Pick a level, type what your child wants to learn, choose a topic, and look at the suggested steps. Use **Save path** to download the path as Word or PDF.

The file is about 5 MB. After downloading, it does not need the internet.

## Good to know

- **Foundation to Year 10 only.** Senior years (11–12) are not included.
- **Not official.** Plot My Learning is not made, checked or endorsed by ACARA or any education authority.
- **Paths are suggestions.** Most links between topics were generated from school level and subject similarity and have not been checked one by one by a teacher. Adapt the suggested path to your child's needs.
- A grade is only a starting estimate. It never stops you choosing a harder goal.

## Send feedback

Email: **wzsgrant-asncta+feedback@mail.grokbot.com**

In the app, the **Feedback** button opens an email to this address with the details filled in. If your computer has no email app, use **Copy feedback** and send it yourself. Nothing is sent automatically. You can also open an [Issue](../../issues) here on GitHub.

**Please do not include your child's name, age, school or any other personal details.**

Want to help improve it? See [CONTRIBUTING.md](CONTRIBUTING.md).

## For developers

You need Python 3 and Node.js. No packages to install.

```sh
python3 tools/build.py            # builds release/PlotMyLearning-6.8-Public.html
sh tests/run-all.sh               # builds into a temporary folder and runs all offline tests
python3 tests/browser_test.py release/PlotMyLearning-6.8-Public.html    # optional, needs Playwright
python3 tests/feedback_test.py release/PlotMyLearning-6.8-Public.html   # optional, needs Playwright
```

- `src/` — the app (HTML, CSS and JavaScript).
- `data/curriculum.sql` — all curriculum data as plain SQL text.
- `data/math_skills.json` — Mathematics atomic skills and the rebuilt prerequisite graph (preview only).
- `tools/` — build script, route reference (`route.py`) and link builders (`link.py`, `map.py`).
- `data/acara_senior_math.json` — senior ACARA Mathematics codes and official descriptions used by the Year 11–12 preview.
- `preview/PlotMyLearning-math-skills-preview.html` — offline preview that keeps the other 7 subjects and uses the Foundation to Year 12 Mathematics skills.
- `tests/` — offline tests.
- `docs/screenshots/` — screenshots used in this README.

Rebuild the Mathematics preview:

```sh
python3 tools/extract_senior_math.py
python3 tools/compile_math_skills.py
python3 tests/verify_math_graph.py
python3 tools/build_math_preview.py
python3 tools/write_math_report.py
```

## Licence

- **Program code:** MIT Licence — see [LICENSE](LICENSE).
- **Curriculum content:** © Australian Curriculum, Assessment and Reporting Authority (ACARA), licensed under CC BY 4.0 and modified — see [DATA-LICENSE.md](DATA-LICENSE.md) for the full attribution.

ACARA does not endorse this product.
