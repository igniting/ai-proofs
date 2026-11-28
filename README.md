# The Year AI Started Finding Things

True stories from 2026, of teachers, students and the machines between them.

A storybook about discoveries made with AI in 2026, organised around teachers and students: the people who handed problems down, the people who picked them up, and the machines that joined in. It is published with GitHub Pages at **https://igniting.github.io/ai-proofs/**.

## How it's built

It's a plain [Jekyll](https://jekyllrb.com/) site, built and deployed by GitHub Actions on every push to `main` (`.github/workflows/pages.yml`). It is typeset in CMU Serif (Computer Modern Unicode), self-hosted in `assets/fonts/` under the SIL Open Font License (see `assets/fonts/OFL.txt`).

```
_chapters/          one Markdown file per chapter (the filename number sets the order)
_layouts/           home (title page + contents), chapter, page
assets/css/         the stylesheet
assets/fonts/       CMU Serif web fonts and their licence
preface.md          front matter
notes.html          back matter: per-chapter notes and sources, built from each chapter's front matter
about.md            how the book was made, conflict of interest, note on the type
storyline.md        working outline: arc, recurring characters, chapter map
```

### Writing or editing a chapter

Each chapter is a Markdown file with front matter like this:

```yaml
---
title: "Problem 728"
kicker: "Chapter 1"            # or "Prologue" / "Epilogue"
when: "January 2026"           # shown in the contents
part: "Part One · Winter"      # "_front" or "_back" for prologue/epilogue
field: "Mathematics"           # used on the storyline page
ai: "GPT-5.2 Pro"              # used on the storyline page
dek: "One-sentence summary, used for link previews."
how_we_know: |
  Who checked it, and how. Appears in the Notes.
sources:
  - title: "Article title — Publication"
    url: "https://..."
---
```

Rules of the book: no invented quotes or scenes; every quote must trace to a source listed in that chapter's front matter.

### Preview locally

```sh
gem install jekyll -v 3.10.0 kramdown-parser-gfm
jekyll serve --baseurl /ai-proofs
# open http://127.0.0.1:4000/ai-proofs/
```

(Jekyll 3.10 matches what GitHub Pages uses.)

## Publishing

One-time setup: in the repository on GitHub, go to **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**. After that, every push to `main` rebuilds and publishes the site. You can also re-run it by hand from the **Actions** tab ("Publish storybook to GitHub Pages" → *Run workflow*).
