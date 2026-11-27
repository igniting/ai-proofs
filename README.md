# The Year AI Started Finding Things

True stories of discovery from 2026, and the people who checked.

A storybook about discoveries made with AI in 2026: the people who asked, the machines that found, and the people who checked. It is published with GitHub Pages at **https://igniting.github.io/ai-proofs/**.

## How it's built

It's a plain [Jekyll](https://jekyllrb.com/) site, built and deployed by GitHub Actions on every push to `main` (`.github/workflows/pages.yml`).

```
_chapters/        one Markdown file per chapter (the filename number sets the order)
_data/statuses.yml  the status labels ("Machine-checked proof", "Disputed", ...)
_layouts/         page templates (home, chapter, page)
assets/css/       the stylesheet
index.md          the home page intro
storyline.md      the story arc, recurring characters and chapter map
about.md          the rules, sources policy and conflict-of-interest note
```

### Writing or editing a chapter

Each chapter is a Markdown file with front matter like this:

```yaml
---
title: "Problem 728"
kicker: "Chapter 1"
when: "January 2026"
field: "Mathematics"
part: "Part One · Winter"
dek: "One-sentence summary shown under the title and on the contents card."
status: formal            # a key from _data/statuses.yml
status_note: "Short, specific note on how far it's been checked."
how_we_know: |
  Who checked it, and how.
people:
  - name: "Kevin Barreto"
    role: "Cambridge undergraduate"
sources:
  - title: "Article title — Publication"
    url: "https://..."
---
```

Rules of the book: no invented quotes or scenes; every quote must trace to a listed source; company claims are labelled as such.

### Preview locally

```sh
gem install jekyll -v 3.10.0 kramdown-parser-gfm
jekyll serve --baseurl /ai-proofs
# open http://127.0.0.1:4000/ai-proofs/
```

(Jekyll 3.10 matches what GitHub Pages uses.)

## Publishing

One-time setup: in the repository on GitHub, go to **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**. After that, every push to `main` rebuilds and publishes the site. You can also re-run it by hand from the **Actions** tab ("Publish storybook to GitHub Pages" → *Run workflow*).
