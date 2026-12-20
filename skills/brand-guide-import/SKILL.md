---
name: brand-guide-import
description: Build a new Guidelines Online guide from user-approved SVG artwork and palette, preview it in chat, then publish the reviewed import. Use for vector logos made in chat or code or supplied from Figma, Affinity, Illustrator, or another vector editor. Not for applying an existing brand guide to new work.
---

# Turn approved artwork into a brand guide

Use the account connector at `https://guidelines.online/mcp`. No native design-editor plugin is required if the user already has SVG files. For Figma layer selection and copy-only flattening, use the companion [Figma to Guidelines skill](../figma-to-guidelines/SKILL.md).

## 1. Agree on the source and palette

- Confirm the signed-in account, the exact company name and unused guide slug, the approved source lockups, and the intended palette. Use `check_guide_link`; if the slug is taken or the account is ambiguous, stop. Don't replace an existing guide or choose a different slug without asking.
- Establish the palette first with the user. Read the exact supplied or approved HEX values and show any proposed colors as proposals. Identify the approved base lockup and its intended colorway, preview background and any new treatments before submitting the plan. Changing a card background does not recolor its artwork; use `logoColor: "original"` for background-only variants and a specified HEX only for approved monochrome variants.
- Use real SVG supplied by the user or explicitly approved after it was authored as vector artwork in chat/code. A vector handoff from Figma, Affinity or Illustrator must use the actual artwork, not the slide, surrounding swatch or a screenshot. Work on a copy. Outline text and strokes, expand shapes and corners, resolve clipping or masking to filled paths, preserve genuine fills, gradients and holes, and keep the preview background separate. Confirm consistent intrinsic dimensions, viewBox and painted bounds across colorways of each lockup. A raster image, even with an SVG extension or wrapped in SVG markup, is not a vector. If no faithful vector source is available, ask for it; never trace or redraw a substitute without a separate request and approval.

## 2. Preview in chat, then get approval

1. Call `preview_guide_import` with the genuine SVG markup, named lockups/colorways, palette, distinct preview backgrounds, and requested variant plan. Use the tool's PNG swatch sheet in the current chat, not as an upload or logo. If the client or tool can't show an image, present the structured swatch list: lockup, colorway, foreground treatment, background HEX and any warnings. Be clear whether the person is seeing the rendered sheet or only the plan.
2. Resolve errors and any warnings that would make the preview misleading. Show the exact proposed public URL, approved palette and variant plan, and optional launch copy or supported font roles, if supplied. Then get an explicit yes to publish that reviewed plan. A successful preflight does not save or publish anything. If the contents change, preview and get approval for the revised plan.

## 3. Publish and verify

- Call `publish_guide_import` once with the same reviewed SVGs, palette and colorways, exact company name and slug, and `confirmPublish: true` only after approval. This creates a new public guide; it will not overwrite one. Include only reviewed optional strategy and supported font metadata. If `preview_guide_import` or `publish_guide_import` is unavailable, say so rather than silently substituting an immediate publish.
- Read back the guide and logo section. Verify the public URL, SVG downloads, palette and intended card backgrounds/colorways. If a write's result is uncertain, check the slug and read back the guide before retrying.

## 4. Add approved applications and licensed fonts separately

- Use `upload_application_image` on the verified guide for each approved still PNG, JPEG or WebP mockup. Pass the original filename and Base64 file bytes, not a URL or data URI. Applications are not downloadable SVG logos. This write goes live immediately; only add images authorized for that public guide.
- Read the Typography roles before writing. Use `update_typography` for supported family/weight metadata, preserving unaffected roles. Use `upload_licensed_webfont` only for a genuine, non-trial WOFF2 that the user explicitly confirms may be publicly embedded **and downloaded** from the guide. Supply the exact existing role, family, weight and style; set `licenseConfirmed: true` only after that confirmation. Don't infer rights from an installed desktop font or a Figma style name, and don't claim metadata alone installed a custom font.
- Check the live Applications cards and font specimens/downloads, then provide the public guide URL and any assets you skipped or couldn't verify. Don't publish new assets or substitute an editor write if publication was not approved.
