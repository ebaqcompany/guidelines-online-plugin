---
name: figma-to-guidelines
description: Import approved logo artwork from Figma into a Guidelines Online brand guide as real SVG, without a ZIP or a screenshot. Use when asked to find source logo layers, transfer a lockup or mark, or build brand colorways from a Figma board. Use on-brand instead when applying an existing guide to new work.
---

# Figma logos to Guidelines Online

Use the user's approved Figma vectors as the source. Figma finds and exports the artwork; the Guidelines Online account connector stores it and makes approved variants.

## Identify and export the artwork

1. Start with the provided Figma link or selection. Inspect the node tree and a visual preview. Locate the smallest node that contains each whole approved lockup (for example, the wordmark plus symbol) or the standalone mark. A group, component, instance or transparent frame can be the right node. Do not export a slide, swatch card, screenshot or background with the artwork. If several concepts or near-identical layers make the choice unclear, show the candidates and ask which to use.
2. Export the exact logo node ID as **SVG** using Figma's asset export (for example, `download_assets` with the SVG format). A screenshot can help identify the layer; never use it as the file. Keep the source shapes, outlines, colors, masks, and intentional gradients. Do not redraw or trace a bitmap, retype a wordmark, or generate a substitute. If text remains live, export it as outlines.
3. Read the downloaded SVG, not just its extension. Verify that it is SVG XML with actual vector geometry and contains no embedded or linked bitmap, SVG image element, or foreign object. When a local file is available, run `python3 scripts/check_svg.py <exported-logo.svg>` from this skill's directory. Otherwise inspect the markup directly. Match the isolated SVG preview against its source; reject render changes. If the connector offers only a screenshot or the export is raster, stop and ask for the original vector export. PNG/JPEG belong in **Applications**, never Logos. If the account connector has no application upload tool, use the guide editor for authorized mockups.

## Import and verify

1. Use the signed-in write-capable account connection. Confirm the account, company, and exact guide slug, then read `get_logo_section` for an existing guide. If creating a guide was requested, use `check_guide_link` before `create_brand_guide`. Do not change a similarly named guide or silently choose a different slug. Writes publish immediately. If live publication or replacement wasn't clearly authorized, show the intended lockups and colorways for approval first. Stop before writing if the account or target is ambiguous.
2. Use `upload_logo` with the checked SVG markup (or SVG file bytes), exact guide, lockup, and colorway. Preserve the full-color original. If Figma already contains an approved white, black, or inverse variant, export and upload that exact vector. Do not overwrite an approved variant to make an automatic one.
3. For requested variants not supplied in Figma, call `create_logo_colorway` with the verified base colorway, supplied palette, and named foreground/background. Use `logoColor: "original"` for background-only variants. Use an explicit approved HEX for a monochrome variant. This action applies to all lockups with the named base colorway, and reusing a colorway name replaces it; check the scope before writing. Don't assume a monochrome transformation is suitable if artwork relies on cutouts or several inks.
4. Read `get_logo_section` again. Match the saved lockups, variants and backgrounds to the plan, check their previews and SVG download links, then give the verified guide URL. Report skipped assets and any appearance or file-format verification you could not perform. If a write result is uncertain, reread before retrying.
