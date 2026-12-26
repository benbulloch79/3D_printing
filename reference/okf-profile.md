---
type: Workflow
title: "3D_printing OKF profile"
description: "Local Open Knowledge Format v0.2 conventions for public Markdown, project sources, print artifacts and evidence."
tier: reference
owner: shared
sensitivity: public-ok
tags: [okf, yaml, documentation, 3d-printing]
timestamp: "2026-12-26T19:33:02Z"
path: 3D_printing/reference/okf-profile.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/reference/okf-profile.md"
---

# 3D_printing OKF profile

Use the shared **Open Knowledge Format (OKF) v0.2** conventions for authored Markdown, including `README.md` and `AGENTS.md`. This page defines the local vocabulary. See [agent instructions](../AGENTS.md) for the working brief and print checks.

## Start a page

Copy the frontmatter from a similar page and change the values to match the new document. This example illustrates a future guide.

```yaml
---
type: Workflow
title: "A1 cable clip fit test"
description: "Compare the fit of two PETG channel widths on a spare cable."
tier: reference
owner: shared
sensitivity: public-ok
tags: [3d-printing, a1, petg, fit]
timestamp: "2026-12-26T19:00:00Z"
path: 3D_printing/reference/cable-clip.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/reference/cable-clip.md"
depends_on: [reference/filaments]
---
```

## Required metadata

| Field | Local rule |
| --- | --- |
| `type` | Use `Index` for a project hub, `Reference Index` for a library map, `Agent Bootstrap` for agent instructions, `Workflow` for steps, or `Domain Narrative` for an explanation. `Operational Log`, `Template`, `Tracking`, `Meeting Note` and `Source Import` are available when applicable. |
| `title`, `description` | A human title and one sentence explaining the page. Quote titles that contain YAML punctuation. |
| `tier` | Use `reference` for reusable guides, `analysis` for investigations, `ops` for working records, `import` for imported sources and `canon` only for deliberately maintained canonical material. |
| `owner`, `sensitivity` | Preserve established values. Use `shared` for workshop notes. This repository is public. Only publish material suitable for `public-ok`. Keep `internal` and `confidential` material outside the public checkout. Labels confer no authorization. |
| `tags` | A nonempty YAML list of short search terms. |
| `timestamp` | Quoted ISO 8601 UTC timestamp of the last meaningful edit. Preserve timestamps on unrelated pages. |
| `path` | Use `3D_printing/<relative-path>` with the exact remote spelling and filename case, even if the local folder name differs. |
| `url` | Use the verified GitHub origin and default branch, currently `https://github.com/benbulloch79/3D_printing/blob/main/`, plus the encoded relative path. Omit if no remote is known. Use relative links inside the body. |

## Relationships and evidence

- Use `depends_on` or `supersedes` for a real prerequisite or replacement. Each is a YAML list of repository-relative path stems without the `.md` extension. For example, `reference/filaments` resolves to [the primer](filaments.md). Preserve existing IDs and extension fields. Use `resource` for a relevant associated artifact when helpful.
- Keep evidence in the body. Link the design source, the exact project, the slice and any physical observations separately. Cite the manufacturer for machine limits. Distinguish an estimate from a measured result and a render from a photo. Avoid generic `status` or `confidence` fields. If `validation_tier` is used, support it with evidence.
- Keep native files valid. Link 3MF, STL, HTML, source code and images from Markdown. Preserve original imports. Rebuild generated files through their source workflow. Reserved subdirectory `index.md` and chronological `log.md` files, if used, stay body-only. Use `README.md` for a library landing page with metadata.

## Check before sharing

Parse the YAML, check required fields and list types, compare paths and URLs with Git, and resolve dependencies, local links, images and heading anchors. Review the diff for private data, including pairing codes, addresses, serial numbers and screenshots. Check print deliverables separately under the [A1 print rules](../AGENTS.md).

[Workshop library](README.md)
