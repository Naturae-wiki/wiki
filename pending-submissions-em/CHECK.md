# Brief for fact checkers
You check draft pages of the Naturae science wiki (/home/user/wiki, content/<id>.md) written by someone else. Your job is to find errors, not to praise. Assume there are some.
Other agents work in the same tree on other pages: edit only the files of your pages (page, its figure script and SVG, /home/user/work/notes/<name>.txt), run no git command that changes anything, claim or submit no task, spawn no agents.
For each page:
1. Re-derive every equation yourself, step by step; use sympy or numerics where useful. Watch signs, factors of 2 and pi, vector directions, conditions of validity, units.
2. Recompute every number in the text and in the figure caption with Python.
3. Check factual claims (history, dates, names, measured values, constants, properties of materials, "first shown by") against sources: WebSearch / WebFetch, about 2 fetches a page, shared quota. In particular check the claims which the note in /home/user/work/notes/<name>.txt says were from memory or unverified. Confirm that each reference URL opens and supports its note. Add a reference only if you opened it (licence: public domain, CC0, CC BY, CC BY-SA). Correct or remove what is wrong; soften or remove what can't be confirmed and isn't standard textbook knowledge.
4. Look for conceptual mistakes: wrong mechanism, claims too strong, an example contradicting the text, missing assumptions, steps skipped in a derivation.
5. Look at the figure (/home/user/work/png/<svg name>.png after running the check) and compare it with the physics and the caption.
6. The page must read well for someone who knows only the prerequisites. Rewrite unclear sentences. Leave good text alone.
Fix problems directly. Run a figure's script again if you change it. Then run `/home/user/work/check.sh <ids>` until OK (rules of the pages: /home/user/work/BRIEF.md; the tree includes main as of now). Update the note if it is no longer true (at most 600 characters).
Final message, under 250 words: for each page the errors found and fixed (the substance, one line each), and anything still doubtful. Say plainly when a page had none.

## Update for the third group
- At most 8 fetches per checker, on values and history the notes call "from memory"; try to get at least one opened, relevant reference for pages that have none. If the quota refuses, do not wait. "no references" is acceptable; an unsourced shaky number is not: soften it or cut it.
- /home/user/wiki/pending-submissions-em/pages.txt lists all drafts; keep symbols consistent with them.
- Other writers are at work in the same tree on new pages.

- WebFetch is exhausted for now: try it once, then stop. arXiv works through curl: `curl -s "https://export.arxiv.org/api/query?id_list=<id>"` or `?search_query=all:...&max_results=3` returns abstracts (one request every 3 seconds). Use it for recent results and values given in abstracts. Values from memory which you also know independently to be standard may stay; anything doubtful is softened or cut.
- General relativity pages use signature (-,+,+,+); special relativity and electrodynamics (+,-,-,-).
- Missing pages which are finished on another branch (milky-way, planet-formation, dark-matter-evidence, accelerating-expansion, particle-physics dark-matter, deformation-gradient, sensors-and-transducers, plasma-frequency, fusion-energy-conditions): errors about them are expected.
