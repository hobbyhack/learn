# learn — lessons you print

An open source set of lessons that teach making by making, starting with 3D printing. Each
lesson is one small print that shows one idea. Families, makerspaces and classrooms use it.
The first learners are children with a new printer and an adult beside them.

**This repo is public. Nothing personal goes in it:** no names of people, no addresses, no
private hosts or paths, no details of anyone's shop or family. A lesson records which printer
it was tested on, never whose.

**The commit check enforces it.** `.githooks/pre-commit` stops a commit that adds an email
address, a home folder path, a private host or address, a phone number, a photo with camera
data (EXIF), or any word in `.private-words`. That file is git-ignored and holds the names to
keep out (family, learners, places, machines): add to it whenever a new name comes up in
conversation. Once per clone: `git config core.hooksPath .githooks`. Never commit with
`--no-verify`; reword the line instead. The check is a net, not the rule: it cannot catch a
name it was never told.

## Logbook

`LOGBOOK.md` is the record of what happened at the printer. **Whenever the owner reports a
print (what he ran, what came out, what a learner did with it), write a dated entry in the
same session**, in the shape the file shows, then copy what is proven into the lesson. Learners
are "a learner" or "learner A". Photos go in the lesson's `photos/` folder as
`YYYY-MM-DD-<what>.jpg`, resized to 1400 px with the metadata stripped, with no faces and
nothing that shows where they were taken.

## The site

`web/app.py` shows this repo in a browser: Markdown as pages, folders as lists, files to
download. It reads the working tree on each request, so uncommitted edits show on reload and
there is nothing to build. Read-only, listens on 127.0.0.1 only, never serves dot files.
Run it with `uv run web/app.py` (port 8739), or keep it running with `ops/learn-site.service`.
**Restart after changing the app:** `systemctl --user restart learn-site`.

A path in backticks becomes a link when the file exists, so write paths in full
(`3d-printing/README.md`). When telling the owner about a file, give him its link on the site.
**The public copy** is on GitHub Pages, served from the `gh-pages` branch. `bin/publish` pushes
`main`, writes the site out as plain files (`web/app.py --export`) and pushes them to that
branch. It refuses to run with uncommitted changes, so only work that passed the commit check
is published. **Run it after every commit that changes a page**; the public site does not
update by itself.

How the site is reached from other computers is the owner's own setup and stays out of this
repo: no host names or addresses here.

## Where it stands (2026-12-16)

Set up, nothing built. The plan is `3d-printing/README.md` (lessons 0 to 13 and a project
list, all draft). No lesson page, no model, no print yet. Ideas are in `ideas/README.md`.

Next, when work resumes: settle the open decisions below that block the first lesson (CAD
tool, the learners' printer), then build lesson 3 (overhangs) end to end as the pattern for
the rest.

## Open decisions

Each has a recommendation. None is settled until the owner says so.

| Decision | Recommendation | Why |
|---|---|---|
| Licence | CC BY-SA 4.0 for lessons and models, MIT for code | Lets a school or makerspace use, change and share it. Avoid a non-commercial licence: it shuts out a makerspace that charges for a class |
| CAD tool for the models | OpenSCAD | One text file per model, free on every system, and its Customizer gives learners sliders. That makes "change a number and print again" a lesson step |
| How lessons are shown | GitHub's own rendering first, a static site later | Nothing to run. GitHub shows Markdown and STL already |
| First printer to test on | Not known | The first learners' printer and its slicer decide the wording of settings in the first lessons |
| Age range | Not known | Decides reading level and how much maths is in the main text |
| Repo name and where it is published | Not known | |

## Layout

- `<track>/README.md`: the path for one tool (`3d-printing/` now; laser and others later).
- `<track>/<nn-name>/`: one lesson. `README.md` from `templates/lesson/`, the model source,
  and **the file to print, committed next to it** (STL or 3MF). A learner has no build tools.
- `templates/lesson/README.md`: the shape of a lesson and its front matter.
- `ideas/`: anything that is not a lesson yet.

## What a lesson must do

- **One idea, one print.** If it teaches two things, it is two lessons.
- **Guess, print, measure, why, use.** The learner writes a guess before printing and measures
  something after. A lesson with nothing to measure or compare is a toy.
- **Small.** Aim for under 30 minutes and 15 g. A class has one printer and one hour.
- **Any printer.** 0.4 mm nozzle, PLA, fits a 180 × 180 mm bed, default profile unless the
  lesson is about a setting. Name settings the way slicers do and say where they differ.
- **Parametric.** Millimetres. Every dimension someone might change is a named value at the
  top of the model with a comment.
- **Tested means printed.** `status` in the front matter says how far it got: idea, written,
  modelled, printed, taught. Print time and grams are measured, never estimated, and the
  "Tested on" table names the printer, filament and profile. Do not write a result nobody saw.
- **Original or properly licensed.** Draw the models here. If one comes from elsewhere, its
  licence must allow sharing and changing, and the lesson names the source. Nothing with a
  non-commercial licence.

## Writing for learners

- Short sentences and common words. Define a new word where it first appears.
- Speak to the learner as "you". Notes for the adult go in their own section at the end.
- Say the safety point where it applies: the nozzle and bed are hot, moving parts pinch,
  breaking a part means safety glasses.
- Numbers come with units. Maths is shown worked, with the learner's own numbers going in.

## Capturing ideas

When the owner mentions an idea, write it into `ideas/README.md` (or the plan, if it is a
lesson) in the same session, dated. He is setting direction in passing and does not want it
lost.
