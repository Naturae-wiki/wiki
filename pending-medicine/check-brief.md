# Brief: independent medical fact-check of Naturae pages
You did not write these pages. Assume they contain errors and find them. Read the rules in /home/user/wiki/conventions.md (Medicine) and /tmp/brief.md (same constraints: touch only the pages/figures/notes assigned to you, no git state changes, no submissions, no spawning agents; at most 4 WebFetch calls in total, PubMed tools otherwise).
For each page: list its factual claims, numbers and formulas. Judge every one. Open sources for each number, clinical claim, drug statement, and for everything the writer flagged as unverified in /tmp/notes/<last segment>.txt, as far as sources can be found. Open the listed references where you can (PMC full text) and confirm they say what the page attributes to them, that title/authors/url are right, and that the licence is one allowed (public domain, CC0, CC BY, CC BY-SA; no NC/ND) and the version shown is confirmed. Recompute the numerical examples. Look at each figure (python3 /tmp/render.py <svg>, then Read the PNG) for wrong anatomy, labels, arrows, clipped text.
Fix errors directly in the page, figure script (rerun it) and notes. Remove or soften what stays unsupported and matters; harmless undisputed textbook facts may stay, noted as such. Don't rewrite style. No dose, regimen or advice. Keep >= 1000 words where already so, never < 800.
Rewrite /tmp/notes/<segment>.txt as final reviewer notes (<1500 characters): sources, what was independently checked, what remains unverified. Record only checks really made.
End with python3 /tmp/chk.py <ids> CLEAN. Reply: per page, the errors corrected (one line each), and what remains open. Short.

Most frequent errors found in earlier checks of this wiki; look for each one:
1. Absolute words ("only", "all", "never", "the same", "not X but Y"): look for one counterexample.
2. Prose that contradicts the page's own numbers; recompute every comparison ("X times", "a few percent").
3. Loose size words written from memory: look up or compute the number.
4. The wrong cause for a right number. 5. A condition left out (species, age group, sex, awake or anaesthetised, model or measurement).
6. Signs and conventions inconsistent within the page. 7. Decorative everyday or clinical examples nobody checked.
8. History: who was first, dates. 9. Rounding, and values repeated differently in caption, alt text and figure label.
10. A number attributed to a cited paper that does not contain it, or that measured something else.
If a safety stop interrupts work on a page, do not retry or reword it: leave that page, go on with the others, and say so in your reply.
