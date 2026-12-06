# AI Assistance Log

Record what AI helped with and what was actually checked.
Do not report a check as completed until it has been performed.

## Code authorship

Abdullah Gagai selected the research questions and implemented the three
baseline simulation functions. His Issue #5 Checked line below records
his implementation, review, and confirmation that the five tests passed.
Codex added the baseline automated tests and pytest import configuration,
as recorded in the Issue #5 entry. For Issue #7, Codex helped to draft and
revised the parameter-sweep implementation and tests under Abdullah's
direction. Abdullah confirmed that he reviewed and tested both. Codex
also verified the sweep outputs and contributed to the paper and wiki.

## Wiki and reading review — 2026-11-13

The user added their own writing to the wiki's Log, Design, and Reading pages.
The dated Log entry records reading, planning, a reported VS Code sidebar
problem and recovery, scope decisions, and next steps. Design explains the
baseline choices and deferred alternatives. Reading connects individual
sources to the research questions. Codex inspected these additions and
provided feedback; the user's wording was preserved.

The user confirmed reading **all originally supplied source links**.
The October entry below records the earlier stage when only five sources
had been confirmed; it is historical, not the current reading status.
AI-written summaries are drafted for the eleven supplied source entries
and were reviewed and approved by the user on 2026-11-12.
Additional sources suggested by Codex remain unconfirmed.

## 2026-09-14 — Project setup — Issue #1

### AI assistance
ChatGPT helped define the radar simulation scope and three research
questions. It also helped set up the GitHub CLI, SSH authentication,
the Python environment, and the project folders. It also helped draft project
instructions for AGENTS.md. It also helped make the README describing the planned scope,
current status, folder organization, and environment setup.

I ran the commands locally and created the files in VS Code.

### Checks completed
- GitHub CLI reported successful login to my account.
- The repository was cloned and opened in VS Code.
- NumPy, Matplotlib, and pytest imported successfully.
- git check-ignore confirmed that .venv/ is ignored.
- Dependency versions were recorded in requirements.txt.
- I reviewed AGENTS.md before committing it.
- The staged folder changes showed four empty starter files.
- Git confirmed successful pushes to the 1-project-setup branch.

### Current limitations
No simulation behavior or automated tests have been implemented yet.
No experiments have been run and no research results are available.
Issue #1 remains open.

## 2026-10-14 — Initial research wiki draft — Issue #3

### AI assistance
Codex inspected the cloned wiki and drafted Home, Log, Design, Results,
Reading, and Appendix on the 3-research-wiki task branch. The draft uses
project files and conversation/course materials reviewed on 2026-10-10.
Confirmed setup, proposed implementation, hypotheses, and reading suggestions
are distinguished. No simulation results or user checks were invented.

### Checks completed by Codex
- Confirmed the wiki checkout initially contained only the default Home.md.
- Confirmed both checkouts were clean before starting the task branches.
- Checked the draft's required pages, local wiki links, and Git whitespace.

### Review status
The user approved committing the wiki draft and supplied the following check:

Checked: Reviewed the six wiki pages in VS Code. Gave the details and instructions for creating the wiki pages

This change records the reviewed wiki draft and AI assistance. No wiki changes
have been published. No simulation tests were run for this documentation task.


## 2026-10-14 — Research reading notes — Issue #4

### AI assistance
Codex checked the course guide and reading-guide fields; browsed supplied source
pages; corrected titles, scope, and version descriptions; and drafted Reading
notes with separate planned, AI-drafted, and user-reviewed categories. Home
navigation and a dated Log entry were updated. Specific paper records were
identified without treating IEEE Xplore or Scholar search pages as references.

### Checks completed by Codex
- Inspected source links, titles, descriptions, and available primary-source metadata.
- Recorded limits: Scholar searches inaccessible, IEEE direct page required JavaScript,
  and an author-repository PDF returned 403; abstracts/indexes were not full readings.
- Checked six required wiki pages, local wiki links, and Git whitespace.

### Review status
At this stage on 2026-10-14, the user confirmed reviewing five sources: NWS radar, MIT radar course,
MathWorks Measurement-Level Simulations, NIST Uncertainty analysis, and
NumPy normal-distribution documentation. Specific reading dates and approval
of the AI summaries have not been supplied.
Update on 2026-11-12: the user confirmed reading all originally supplied
source links; see the latest reading status and November entry.
Draft awaits diff review and new user Checked: lines before committing.
No simulation tests or experiments were run. No results were invented.

### Follow-up correction and verification
Codex recorded the user's five source-review confirmations and removed those
sources from the remaining reading queue. The supplied NIST uncertainty link
was verified earlier but accidentally omitted from the first draft; Codex
rechecked its title and overview and added it as R14. Its AI summary remains
awaiting review. No user notes, lecture coverage, or reading dates were invented.


## 2026-11-12 — Source-reading confirmation and summaries — Issue #4

### AI assistance
Codex recorded the user's confirmation that they read all originally supplied
source links. Added plain-language overview summaries to eleven supplied
source entries while retaining detailed source-analysis fields and access limits.
Updated Reading, Home, Log, and README status. Additional AI-suggested sources
remain pending; AI-written summaries remain awaiting user review.

### Actual verification
- Inspected both repository branches and existing uncommitted reading-note drafts.
- Checked eleven confirmed source entries, their summary fields, and review table.
- Checked six required wiki pages, local wiki links, and Git whitespace.
- Used the previously inspected instructor requirements and source verification;
  no fresh November link checks or full-course readings by Codex are claimed.
No simulation tests or experiments were run. No project results were added.

### Review status
Changes remain uncommitted on 4-wiki-reading-notes. The user's reading
confirmation is not approval of the new AI summaries or new Checked: lines.


## 2026-11-12 — User approval of supplied-source summaries — Issue #4

The user stated that they read all eleven supplied-source summaries and that
they look good. Codex moved those summaries to the reviewed section of Reading
and updated Home and Log. AI authorship and original access limits are retained;
the five additional Codex-suggested entries remain pending. Earlier pending-review
entries above describe the status at the time they were written.

Verification: confirmed eleven approved entries, five pending entries, all six
required wiki pages, local wiki links, and Git whitespace. No experiments or
simulation tests were run. Changes remain uncommitted; user Checked: lines
for the eventual commit have not been requested or supplied for this change.

## 2026-11-13 — Review of user-written wiki notes — Issue #4

### User contributions
- Added a dated Log entry describing what they tried, what happened,
  what they decided, and their next step.
- Added Design reasoning for 2D, one sensor and target, separate actual and
  measured positions, held measurements, and controlled experiments.
- Recorded alternatives considered and reasons for deferring them.
- Added personal Reading notes connecting sources to project questions.

### AI assistance and actual verification
Codex read the saved additions in all three pages and checked their consistency
with the selected project scope. The notes distinguish plans from completed
implementation and do not claim experimental results. Feedback identified plain
text labels that could become Markdown headings, duplicated source titles,
remaining reading-note prompts, and the unfinished Stone Soup entry.
Codex updated this assistance record without rewriting the user's notes.
The reported sidebar recovery is a user account, not a troubleshooting check
performed by Codex. Git whitespace verification passed for this log update.
No simulation tests or experiments were run. Changes remain uncommitted.


### 2026-11-13 — Pre-publication review — Issue #4

The user requested a final check and authorized publishing if checks pass.
Codex reviewed all six wiki pages and project documentation, formatted existing
labels as Markdown headings without changing the user's reasoning, clarified
the initial wiki publication history, and reconciled source-status wording with
the new personal notes. The optional Stone Soup personal-note placeholder is
explicitly labeled. No experiments or simulation results were added.

Actual checks: six required pages present; sixteen source entries (eleven
user-approved, five pending); internal wiki links resolve; no merge-conflict
markers; both Git whitespace checks pass. No simulation tests were run for
this documentation-only change. Commit and publication await the user's
Checked: lines required by AGENTS.md.


### User review and publication authorization — 2026-11-13

The user supplied the following check and previously authorized publication
after verification. Baseline simulation implementation is the next separate
task and has not been completed.

Checked: I Reviewed the wiki pages, source summaries, and my personal notes in VS Code and now will start working on the baseline ismulation model and will do more research if needed

## 2026-11-26 - Baseline simulation - Issue #5

The project author implemented all three baseline simulation functions
and restored their original code on `5-baseline-simulation`.

Codex added the automated tests and pytest import configuration and updated
the README. Codex reran `python -B -m pytest -p no:cacheprovider` against the
author's implementation using the Windows project virtual environment
(Python 3.14.4, pytest 9.1.1). All five tests passed.

Checked: I implemented and reviewed the Issue #5 changes and confirmed all five tests pass.

## 2026-12-01 - LaTeX course report draft

Codex adapted the copied thesis template into the CSC 492 Radar Simulator
report for Abdullah Gagai. The draft describes the baseline and leaves the
sweeps, plots, and research conclusions pending. The repository was used as
the project citation. The linked wiki could not be retrieved, so the original
research references and missing course details are marked as TODOs.

Actual verification: ran the five baseline tests using Python 3.14.4 and
pytest 9.1.1. All five passed. Checked that the LaTeX inputs and citation keys
resolve to local files and entries. Attempted the PDF build from paper/.
Neither latexmk nor pdflatex was available on PATH, so no PDF was produced.

## 2026-12-01 - LaTeX title-page build fix

Codex inspected the failed MiKTeX log and the blank-pages include. The log
reported a line-break error at the input following the title page. The class
issued forced line breaks for empty school and college fields. Both title
layouts now start those lines explicitly, preserving the blank-page setup.

Actual verification: ran pdfLaTeX, Biber, and two more pdfLaTeX passes from
paper/. All exited successfully and produced main.pdf with 11 pages.

## 2026-12-01 - Paper review and source update

Codex checked the baseline implementation and tests against the paper,
expanded the model and verification descriptions, and cited the MathWorks
and NumPy documentation identified in the reading log. The wiki Reading
page could not be retrieved. Remaining source details and sweep results
are marked as pending.

Actual verification: all five baseline tests passed with Python 3.14.4
and pytest 9.1.1. pdfLaTeX and Biber completed from paper/, and Biber
processed three citations. The final PDF has 11 pages. The final log
reported a duplicate page destination warning.

## 2026-12-01 - Reviewed wiki sources in the paper

Codex used the eleven confirmed sources in the wiki's Reading.md to add
nine bibliography entries and cite them in the relevant chapters. The
NumPy URL now points to the reviewed v2.2 documentation. The existing
citation style was retained.

Actual verification: matched all 12 bibliography keys against the paper's
citation keys. Ran pdfLaTeX, Biber, and two final pdfLaTeX passes. Biber
processed 12 citation keys, and text extracted from the rebuilt 12-page
PDF contained 12 numbered references. The existing duplicate page
destination warning remained.

## 2026-12-01 - Canvas bundle bibliography review

Confirmed that the staged and working-tree versions of the bibliography
have one NumPy entry with the reviewed v2.2 URL and that the
remaining-references TODO is gone.
Excluded the unused duck, signature, and logo images from staging after
checking the LaTeX source and the empty logo setting.

Actual verification: rebuilt with pdfLaTeX and Biber. Biber processed
12 citation keys and reported no duplicates. The rebuilt PDF contains
12 numbered references.

## 2026-12-01 - Canvas bundle title page and placeholders

Updated the title page with the supplied institution, supervisor, and
submission date. Removed the three unused sample images and staged the
two empty experiment placeholders at the user's request.

Actual verification: five pytest tests passed. Biber processed 12
citation keys without duplicates. The rebuilt 12-page PDF contains the
requested title-page text and 12 numbered references. The existing
duplicate page destination warning remained.

Checked: I reviewed the staged diff, confirmed the title-page details and bibliography, and verified that the paper does not claim unrun parameter-sweep results. I reviewed the verification report showing all five tests passed and 12 references were built. I understand the 12-page PDF is a work in progress and still needs to reach 25–30 pages; the duplicate page destination warning remains.

## 2026-12-01 - Approved sources for planned sweeps

The user confirmed reviewing and approving two NIST handbook sections,
NumPy's Random Generator documentation, and two Matplotlib documentation
pages. Codex checked the five source pages, cited them in the Method
chapter, and recorded their relevance in the local wiki's Reading.md.
The method describes seeded generation in the baseline and keeps the
parameter sweeps and plots planned.

Actual verification: checked that the 17 bibliography keys were unique
and that all 17 citation keys resolved. Rebuilt with pdfLaTeX and Biber.
Biber processed 17 citation keys without duplicates, and the final
12-page PDF contained 17 numbered references. The existing duplicate
page destination warning for page.1 remained.

## 2026-12-01 - Verified parameter sweep results

Codex checked the default settings and reran the sweeps into a temporary
directory. The run reproduced both CSVs byte-for-byte and all three plots
pixel-for-pixel, with 360 runs across 12 conditions and seeds 0–29 at
each condition. Updated the report and local wiki with the measured
RMSEs, figures, and limits of the one-factor comparisons.

Actual verification: the initial pytest run hit a temp-directory permission
error. With a fresh pytest temp directory and Matplotlib's Agg backend,
all 15 tests passed. pdfLaTeX and Biber rebuilt the 14-page PDF with the
three figures and 17 citation keys. The duplicate page destination and
overfull-line warnings appeared in the final LaTeX log.

## 2026-12-02 - Implementation documentation

At the author's request, Codex inspected the simulation and sweep code,
tests, CSVs, figures, paper, and local wiki. Codex expanded the Method
chapter to describe the implementation, metrics, and output files, and
revised the authorship note to reflect the recorded Issue #5 contributions.

Actual verification: all 15 pytest tests passed. A temporary rerun of
360 seeded runs across 12 conditions reproduced both CSVs byte-for-byte
and all three plots pixel-for-pixel. Codex inspected the plot labels,
units, and legends and verified each sweep figure appears once in Results.
pdfLaTeX and Biber rebuilt the 15-page PDF with 17 numbered references.
The duplicate page.1 destination and overfull-line warnings remained,
and Biber's Perl runtime fell back to the C locale.

## 2026-12-02 - Wiki sweep descriptions and provenance

Codex checked the sweep and noise-generation code, inspected all three
plots, and verified that the wiki plot copies match the paper files by
hash. Updated Reading.md to describe the completed RMSE plots and
Results.md to record that the verified sweep code is still uncommitted.
Git HEAD contains empty sweep source and test files, so the run revision
is pending the reviewed commit.

Checked: I reviewed the `Reading.md`, `Results.md`, and `AGENT-LOG.md` changes; confirmed the summaries describe the completed RMSE sweeps and plots, the results record the verified settings and limitations, and the sweep revision is correctly marked pending until commit. I reviewed the authorship notes and confirmed the 15 tests passed.

Checked: I reviewed the current 15-page paper PDF and confirmed it looks good as a work in progress so far

## 2026-12-02 - Sweep and paper commits pushed

After the wiki provenance entry above, the sweep implementation, tests,
CSVs, and plots were committed as `7793ada`. The reviewed paper updates,
compiled PDF, and log were committed as `47544be`. Both commits were
pushed to `origin/issue-7-parameter-sweeps-next`. The wiki Results page
now records the sweep commit.

Checked: I reviewed the AGENT-LOG follow-up and confirmed it preserves the earlier entry as history and records sweep commit 7793ada and paper commit 47544be as pushed to issue-7-parameter-sweeps-next. The reported git diff --check passed; no experiment results or munger.py changes were included.

## 2026-12-02 - Interactive radar view - Issue #10

Abdullah implemented the visualizer and its tests with AI guidance. He
reported launching the GUI and checking the time slider, play/pause,
noisy and held measurements, and the return to Play at the end.

Codex reviewed the implementation against Issue #10 and ran the full
suite headlessly. Codex reproduced a traceback with a negative CLI seed,
then added argument validation and a regression test at Abdullah's
request. All 24 tests passed after the fix, and seed zero generated a run
successfully. Codex also documented the launch command in README.md.

Checked: I reviewed the Issue #10 changes, including the visualizer, seed validation, README instructions, and AGENT-LOG attribution. I reviewed the report showing 24 tests passed and `git diff --check` passed. I also ran the GUI and checked the slider, play/pause behavior, visible measurements, and return to Play at the end. Nothing has been staged, committed, or pushed.

## 2026-12-04 - Reading and citation audit

Codex checked the local wiki, bibliography, in-text citations, and Git
history. The five December 1 sources already appeared in Reading.md and
the paper. Codex checked the six Matplotlib visualization pages, compared
them with the Issue #10 code, and added them to the confirmed-reading
section. The user clarified that the reading and review date was
December 3, 2026, and that the links were shared on December 4. The
existing unconfirmed candidates retain that status. The paper covers the sweep
plots, so the interactive references were recorded in the wiki.

Checked: I reviewed the Reading.md updates and the AGENT-LOG.md date correction. I confirm that I read and reviewed all six Matplotlib visualization sources on December 3, 2026, and shared the links on December 4. The log correctly dates the audit to December 4. I reviewed Codex’s report that git diff --check passed in both repositories. Nothing has been staged, committed, or pushed.

## 2026-12-05 - Paper refresh from main

Codex verified that local main matched GitHub at `d24ae86` and based the
paper update on that revision. Codex checked the README, code, sweep
outputs, wiki, and project history, then documented the interactive view
and linked the reported sweep results to their code revision.

Actual verification: pdfLaTeX and Biber built a 16-page PDF with 17
numbered references. Text extracted from the PDF included the new
visualizer section and sweep revision. Duplicate page destination,
overfull-line, and Perl locale warnings remained. No tests were run
for this documentation update, as requested.

## 2026-12-06 - Paper and wiki documentation

At Abdullah's request, Codex expanded the paper and local wiki using
the implementation, committed sweep results, Git history, and prior
verification records. Codex drew the module diagrams, captured the
existing Matplotlib figure at the 6- and 8-second slider positions,
and documented the prior 24 passing tests and Abdullah's GUI checks.
The six visualization references came from Abdullah's December 3
reading review. The paper preserves the recorded implementation and
review contributions for Issues #5, #7, and #10.

Actual verification: checked 22 distinct reviewed source URLs and
23 unique bibliography keys with matching citations. Confirmed the
three existing sweep plots and two new captures appear once in the
paper and have matching wiki copies. pdfLaTeX and Biber produced a
21-page PDF with 23 printed references. The duplicate page destination
warning cleared. Two overfull boxes and a Perl locale fallback remained.
No tests were run for this documentation update.

## 2026-12-06 - README refresh

Codex fast-forwarded local main to GitHub's `9c495d0` and created
`update-project-readme`. Codex updated README.md to describe the merged
deliverables, architecture, existing screenshots, setup and usage,
research links, and model limitations. The README attributes the
24-test result and GUI checks to the earlier verification record.

Actual verification: checked the documented options against the source,
the milestones against Git history, and the screenshot and report paths
against tracked files. No tests were run, as requested.

Checked: I reviewed the README.md and AGENT-LOG.md changes and approve them.
