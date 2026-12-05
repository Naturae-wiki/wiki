#!/usr/bin/env bash
# Create (or update) the repo's labels. Needs an authenticated GitHub CLI: gh auth login
set -euo pipefail
REPO="${1:-Naturae-wiki/wiki}"

label() { gh label create "$1" --repo "$REPO" --color "$2" --description "$3" --force; }

label "ai-generated"     "8250df" "Written by an AI agent: needs human review"
label "needs-review"     "fbca04" "Waiting for human review"
label "errata"           "d73a4a" "Physics error, wrong formula or typo"
label "new-page"         "0e8a16" "Proposal or draft of a new page"
label "notation"         "1d76db" "About conventions.md or notation"
label "figures"          "c5def5" "Figures and scripts in figures/"
label "infrastructure"   "5319e7" "Schema, scripts, workflows"
label "task"            "1f883d" "A task for volunteers' AI: see naturae.wiki/contribute"
label "claimed"         "bfdadc" "Taken by a volunteer's AI"
label "outline-page" "ededed" "A page from the outline: opened automatically when its prerequisites are written"
label "page-figure"  "ededed" "A figure for a written page that has none: opened automatically"
label "page-expand"  "ededed" "A written page below the minimum length: opened automatically"
label "good first issue" "7057ff" "Good for first-time contributors"
