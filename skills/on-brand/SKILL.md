---
name: on-brand
description: Use when making anything for a brand that has a guidelines.online guide, such as copy, social posts, slides, web pages, components, CSS or images, or when editing the guide itself. Reads the guide first, uses its exact colors, fonts, logos and tone of voice, and checks the result before handing it over.
---

# On brand with guidelines.online

A guidelines.online guide is the brand's source of truth: logos, colors, typography, brand strategy and applications. Follow it exactly. Never work from memory or from what a brand usually looks like.

## 1. Find the guide

- With the account connection (`https://guidelines.online/mcp`), call `list_brand_guides` and pick the guide the person means. If more than one fits, ask which.
- With a public guide only, use its own read-only server at `https://guidelines.online/<link>/mcp`, or read its markdown at `https://guidelines.online/<link>.md`.
- If there is no guide yet, say so. If the user wants to import approved logo artwork and a palette, use [Brand Guide Import](../brand-guide-import/SKILL.md) to preview first and publish only after approval.

## 2. Read it before making anything

Call `get_brand_guidelines` once at the start of the task. It returns the whole guide as DESIGN.md. Use `get_brand_assets` when you need the same data as structured fields or file links. Read it again if the person says the guide changed.

## 3. Apply it

- **Colors:** use the HEX values from the palette exactly. Do not invent tints, shades or new accents unless the guide allows them. Keep text readable against its background.
- **Typography:** use the exact family names and weights from the guide. If a font is not available where you are working, name the closest fallback and say that you used it.
- **Logos:** call `get_logo` with the background color to get the approved version and its download link. Never redraw, retype, recolor, stretch, rotate, crop or add effects to a logo. Respect the clear space and sizes the guide shows.
- **Voice:** follow the tone of voice, personality and values. Use the tagline and slogans word for word. New taglines or slogans are drafts: label them as drafts.
- **Applications:** when the guide shows examples of the same kind of work, match them.

## 4. Check before handing it over

- Run `check_colors` on every color you used. Replace anything that is off palette.
- Read the result against the guide's do's and don'ts.
- End with one line that lists any rule you could not follow and why. If everything follows the guide, say so in one line.

## 5. When a request breaks the guide

Say which rule it breaks and offer the on-brand version first. If the person still wants it, do it and mark it as off brand. Never change the guide itself to make a request fit.

## 6. Editing the guide

Changes made with the write tools are published to the live guide right away.

For an authorized import of source logos from Figma, use the companion [Figma to Guidelines skill](../figma-to-guidelines/SKILL.md) to export and verify the actual logo layer as SVG. This is different from altering an approved logo while making other work.

- `update_brand_colors` and `update_typography` replace the whole list: anything left out is removed. Read the current values first and keep what should stay.
- Call `get_logo_section` before changing logos, so you see every lockup and colorway first.
- Before any delete (`delete_logo`, `delete_logo_colorway`, `delete_brand_guide`), say exactly what will be removed and get a clear yes. A deleted guide cannot be brought back.
- After a change, give the person the guide link so they can see it live.

## 7. Audience portraits

1. Read the exact guide with `get_brand_assets` and identify the audience card by stable ID or exact unique name.
2. Use a supplied portrait only if the user authorizes public use. If none is supplied, ask whether they have a suitable headshot or want a fictional sample. If they already requested a sample and an image-generation tool is available, generate one square, centered headshot per selected persona. Use distinct fictional people and do not present them as real customers.
3. Call `upload_audience_portrait` with the actual PNG, JPEG, or WebP bytes as standard Base64, the real extension, and `confirmPublicPhoto: true` only after the user has agreed to use the image on their public guide. The limit is 2.5 MB and 2048 pixels per side. If an existing portrait is present, ask before replacing it.
4. If the client cannot generate or pass image bytes, ask for an attachment, use an approved hosted HTTPS image through the existing strategy photo field without losing other audience cards, or leave the initials in place. Never use an Application or logo upload as a substitute for a persona photo.
5. Verify the match with `get_brand_assets` and send the guide’s Brand Strategy link.

## 8. Brand strategy presentation

- Use `update_brand_strategy` for requested changes to text, section order and presentation. Use `get_brand_assets` first. To reorder or hide a section without losing unfinished sections, start from `brandStrategy.enabledBlocks`, not the published-only `order`. Omit settings that should stay unchanged.
- Use `emphasizedStatements` for the statements that should be large, and `statementItalic` for italics. Use `valueColumns`, `messagingColumns`, or `sloganColumns` for one to four cards per wide row; narrower layouts adapt automatically.
- For a text-only copy of the strategy, return `brandStrategyText` from `get_brand_assets` rather than reconstructing it. It already uses the guide’s page order and describes the personality sliders in one sentence.

## Quick reference

| Need | Tool |
| --- | --- |
| Which guides exist | `list_brand_guides` |
| The whole guide | `get_brand_guidelines` |
| Files and data | `get_brand_assets` |
| The right logo for a background | `get_logo` |
| Are these colors on brand | `check_colors` |
| Logo lockups and colorways | `get_logo_section` |
