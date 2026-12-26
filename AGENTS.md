---
type: Agent Bootstrap
title: "3D_printing agent instructions"
description: "Apply A1 print checks, YAML and OKF conventions and the standing preference for ambitious execution."
tier: reference
owner: shared
sensitivity: public-ok
tags: [3d-printing, agent-instructions, bambu-lab, okf, yaml]
timestamp: "2026-12-26T19:33:54Z"
path: 3D_printing/AGENTS.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/AGENTS.md"
---

# 3D design and printing preferences

## A1 print checks

For every model and print project, look for ways to save both time and filament while preserving surface finish, detail, color accuracy, strength, fit, and function. Check once during design and again on the final files. Favor quality when a saving would compromise it.

For the Bambu Lab A1 with AMS Lite, compare practical layouts, orientations, support needs, and color sequences. For multicolor work, check whether printing by object, grouping colors by height, or using separate plates reduces purging. Verify printhead clearance and travel before choosing sequential printing.

Reopen and slice the exact 3MF being delivered in Bambu Studio. Check the saved print order, filament mapping, color change count, total time, and total filament including waste. Recheck after any resave or settings change. Flag unexpected purging and fix it before delivery. If slicing is unavailable, say what remains unverified.

Give the user the expected time, grams, and color changes for multicolor prints so they can spot a mismatch in Preview before starting.

<!-- BEGIN STANDING OKF GUIDANCE -->
## Standing convention for YAML and Open Knowledge Format metadata

Apply the [local OKF profile](reference/okf-profile.md) automatically. Use YAML frontmatter delimited by `---` on every new or substantively edited authored Markdown page, including `AGENTS.md` and `README.md`. Respect the profile's reserved-file exceptions.

- Include `type`, `title`, `description`, `tier`, `owner`, `sensitivity`, `tags`, `timestamp` and `path`. Use the local vocabulary, a YAML list for tags, a meaningful-edit ISO 8601 UTC timestamp and `3D_printing/<relative-path>`.
- Derive `url` from the actual Git remote and default branch when available. Preserve IDs, ownership, sensitivity and unknown metadata. For public workshop notes use `shared` and `public-ok` where appropriate. Keep private information out of this repository. Metadata grants no permission to publish.
- Add real dependencies, resources, source provenance and artifact links where relevant. Register claim or entity slugs before use where registries exist. Keep facts, calculations, measurements and evidence in the body. Completing metadata alone cannot validate a claim.
- Preserve frozen imports, active edits and native formats. Link a Markdown companion for a 3MF, STL, script, image or interactive preview. Update generated artifacts through their source workflow.
- Use existing local scaffolding, link and validation tools where available. Otherwise parse YAML, check fields and list types, and resolve local references. Scope edits to the task and leave unrelated documents alone.
<!-- END STANDING OKF GUIDANCE -->

<!-- BEGIN STANDING AMBITION GUIDANCE -->
## Standing preference for deeper work and ambitious execution

Apply this preference automatically to substantive tasks. It draws on Felix Rieseberg’s [How to be more ambitious](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/). The examples there illustrate the approach and confer no authority to act.

Before substantial work, briefly answer four questions. Use the answers to rewrite the request into a sharper working brief and execute it without asking the user to resubmit the prompt.

1. What would a top practitioner contribute beyond the literal request?
2. Which original measurements, files, observations or other primary evidence would they start with?
3. Which specific methods and tools would they use?
4. What independent test, measurement or authoritative record would show that the result works?

Keep the brief lightweight for small changes. For example, a request to make a dial cheaper to print becomes “Compare layouts from the original geometry in Bambu Studio, preserve contrast and free rotation, and verify the saved project's total time, grams and changes. Identify a small physical test for any unverified fit.”

- **Altitude** — Find the decision or outcome behind the requested artifact.
- **Depth** — Start with primary evidence, seek counterexamples and test the assumption most likely to break the design.
- **Range** — Use relevant methods from adjacent fields, such as optics for a mask or tolerance analysis for a rotating joint.
- **Speed** — Automate repetitive checks and retain independent verification.

Favor deeper evidence and stronger tests over extra deliverables. Try a demanding, measurable target or practical experiment before declaring a limit. Self-assessment alone cannot establish correctness. Continue useful reversible work in scope. Ask only when a material ambiguity or authorization boundary blocks it. Preserve privacy, approval boundaries and local evidence standards. Report what was made, what was verified and what remains uncertain.
<!-- END STANDING AMBITION GUIDANCE -->
