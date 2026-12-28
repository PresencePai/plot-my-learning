# Plot My Learning

**From where you are to where you want to go.**

Choose your child's current level and what they'd like to learn. Plot My Learning maps out a suggested path between the two.

**Free. Offline. No account required.**

![Plot My Learning 7.0 home page with the central globe and Mathematics, Physics and Chemistry satellite planets](docs/screenshots/home.png)

You can save the suggested path as a Word, PDF, HTML or Markdown file.

![A clean serpentine learning path with numbered steps and collapsible year stages](docs/screenshots/learning-path.png)

**Plot My Learning 7.0** covers:

- Foundation to Year 10 across all Australian Curriculum Version 9.0 subjects
- Foundation through Year 12 for Mathematics, Physics and Chemistry, using ACARA Senior Secondary v8.3
- A 3D map with Mathematics, Physics and Chemistry satellite planets orbiting the central globe
- A clean serpentine learning-path view, with a hover card that stays open while you move onto it and a click that pins the card
- A collapsible year and stage path list, with skill steps shown without syllabus-code clutter
- **Save path** export as Word `.docx`, PDF `.pdf`, HTML `.html` and Markdown `.md`, ready to paste into an AI assistant

Search uses everyday language, such as “adding fractions” or “water cycle”, even with minor spelling mistakes. The app works **completely offline**. No account, no sign-in, no payment, no tracking. Your learning data stays on your device. Feedback is only sent if you choose to send it.

The online version is at [https://presence.presencepai.workers.dev/tools/plot-my-learning/app/](https://presence.presencepai.workers.dev/tools/plot-my-learning/app/).

## Download and use in 3 steps

1. **Download.** Open the [Releases](../../releases) page and download `PlotMyLearning-7.0-Public.html` (or `PlotMyLearning-7.0-Public.zip`, then unzip it).
2. **Double-click the file.**
   - **Windows:** it opens in Edge, Chrome or Firefox.
   - **Mac:** it opens in Safari or Chrome. If it opens in another app, right-click the file, choose **Open With**, then **Safari**.
3. **Use it.** Pick a level, type what your child wants to learn, choose a topic, and look at the suggested steps. Use **Save path** to download the path as Word, PDF, HTML or Markdown.

The file is about 6 MB. After downloading, it does not need the internet.

## Good to know

- **Foundation to Year 10** is included for every Australian Curriculum Version 9.0 subject. **Mathematics, Physics and Chemistry** continue through Year 12.
- **Not official.** Plot My Learning is not made, checked or endorsed by ACARA or any education authority.
- **Paths are suggestions.** Most links between topics were generated from school level and subject similarity and have not been checked one by one by a teacher. Adapt the suggested path to your child's needs.
- A grade is only a starting estimate. It never stops you choosing a harder goal.
- Saved paths keep the ACARA attribution footer. Syllabus codes are kept inside the app data and are not shown on the path steps.

## Send feedback

Email: **wzsgrant-asncta+feedback@mail.grokbot.com**

In the app, the **Feedback** button opens an email to this address with the details filled in. If your computer has no email app, use **Copy feedback** and send it yourself. Nothing is sent automatically. You can also open an [Issue](../../issues) here on GitHub.

**Please do not include your child's name, age, school or any other personal details.**

Want to help improve it? See [CONTRIBUTING.md](CONTRIBUTING.md).

## For developers

You need Python 3 and Node.js. No packages to install.

```sh
python3 tools/compile_math_skills.py
python3 tools/compile_stem_skills.py
python3 tools/build_stem_preview.py   # builds preview/PlotMyLearning-stem-planets-preview.html
sh tests/run-all.sh                   # builds, then runs the offline tests
```

`tools/build.py` still builds the earlier Foundation to Year 10 file `release/PlotMyLearning-6.8-Public.html`. The 7.0 public download is the STEM planets file built by `tools/build_stem_preview.py`.

- `src/` — the app (HTML, CSS and JavaScript).
- `data/curriculum.sql` — Foundation to Year 10 curriculum data as plain SQL text.
- `data/math_skills.json`, `data/physics_skills.json`, `data/chemistry_skills.json`, `data/stem_skills.json` — K–12 Mathematics, Physics and Chemistry atomic skills and prerequisite links.
- `data/acara_senior_math.json` and `data/acara_senior_physics_chem.json` — senior ACARA codes and official descriptions.
- `preview/PlotMyLearning-stem-planets-preview.html` — the offline 7.0 app.
- `tools/` — build scripts, route reference (`route.py`) and link builders (`link.py`, `map.py`).
- `tests/` — offline tests.
- `docs/screenshots/` — screenshots used in this README.

## Licence

- **Program code:** MIT Licence — see [LICENSE](LICENSE).
- **Curriculum content:** © Australian Curriculum, Assessment and Reporting Authority (ACARA), licensed under CC BY 4.0 and modified — see [DATA-LICENSE.md](DATA-LICENSE.md) for the full attribution.

ACARA does not endorse this product.
