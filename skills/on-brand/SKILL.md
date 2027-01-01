---
name: on-brand
description: Use when making anything for a brand that has a guidelines.online guide, such as copy, social posts, slides, web pages, components, CSS or images, or when editing the guide itself. Reads the guide first, uses its exact colors, fonts, logos and tone of voice, and checks the result before handing it over.
---

# On brand with guidelines.online

A guidelines.online guide is the brand's source of truth: logos, colors, typography, brand strategy and applications. Follow it exactly. Never work from memory or from what a brand usually looks like.

## 1. Find the guide

- With the account connection (`https://guidelines.online/mcp`), call `list_brand_guides` and pick the guide the person means. If more than one fits, ask which.
- With a public guide only, use its own read-only server at `https://guidelines.online/<link>/mcp`, or read its markdown at `https://guidelines.online/<link>.md`.
- If there is no guide yet, say so and offer to create one. If the brand has a website, call `read_website`, show the person the logos, colors and fonts it found, and use `create_guide_from_website` with what they pick. Otherwise use `create_brand_guide`. If the person wants to import approved logo artwork and a palette, use [Brand Guide Import](../brand-guide-import/SKILL.md) to preview first and publish only after approval.

## 2. Read it before making anything

Call `get_brand_guidelines` once at the start of the task. It returns the whole guide as DESIGN.md. Use `get_brand_assets` when you need the same data as structured fields or file links. Read it again if the person says the guide changed.

## 3. Apply it

- **Colors:** use the HEX values from the palette exactly. Do not invent tints, shades or new accents unless the guide allows them. Keep text readable against its background.
- **Typography:** use the exact family names and weights from the guide. If a font is not available where you are working, name the closest fallback and say that you used it.
- **Logos:** call `get_logo` with the background color to get the approved version and its download link. Never redraw, retype, recolor, stretch, rotate, crop or add effects to a logo. Respect the clear space and sizes the guide shows.
- **Voice:** follow the tone of voice, personality and values. Use the tagline and slogans word for word. New taglines or slogans are drafts: label them as drafts.
- **Applications:** the guide can come with ready-made files: email signature, social profiles, favicon, app icon, business cards, name badge, and letterhead with envelope, plus a preview-only website hero. Use them instead of designing new ones (see step 4).
- **Mockups:** when the guide shows examples of the same kind of work, match them.

## 4. Ready-made files

- Call `list_brand_apps` to see what the guide has, `preview_brand_app` to show the person the result, and `get_brand_app_files` for the files. Links work for one hour.
- For a signature, card or badge, use the shared client details saved by the owner, or ask for the intended person's name, job title, email and phone and pass them in `person` when requesting files for somebody else. Per-request details are not saved in the guide.
- The signature shows an icon for each social profile saved in the guide. If the user wants social icons and there are none, ask for the links and add them with `update_brand_app` (`company.links`). An empty text removes one.
- The person icon in signatures and badges is only a placeholder unless the owner explicitly configured a reusable portrait for the named signature. Never use that portrait for a different person. When someone sets up their own, remind them and ask: "This is just a placeholder. Let's use your photo. Where can I take it from?" Suggest their LinkedIn or Facebook profile, a link or a file. Never pick a photo without asking.
- Finish the job with the tools you have, such as setting the signature in Gmail, uploading profile pictures, or attaching the print PDF to an email to a printer. Show an email before you send it.
- The owner can change an app with `update_brand_app`, for example another style or paper size, or show and hide it on the guide. For each print app the public offering is `sizeAvailability` ("us", "world", or "both"); US only by default unless an older guide explicitly saved world. If both are offered, `size` selects which is shown first. Visitors must use a size listed by `list_brand_apps`; owners can still make either privately. Use `list_brand_apps` for approved logo colorway IDs, then `update_brand_app` with `colorway` or `automatic`. The default artwork and asset background are locked together. For an app icon, choose an approved logo variant and an explicit tile paint (`iconGradient` or `iconFill`) when the brand calls for it. `stage` defaults to neutral light gray and accepts a palette color name or any valid HEX for the area behind the mockup only. For favicons, respect the offered universal and/or transparent light and dark versions from `list_brand_apps`. The owner may set `faviconMode` and `faviconFillSource` to reuse the app icon paint. The website preview supports three automatic hero layouts; the owner can select an approved colorway and set `websiteArtwork` to a supported raster screenshot instead. It provides no downloadable file. For a name badge, `lanyardColor` optionally selects a guide palette color or `automatic`; it affects only the mockup, not the print file. To feature generated applications in the Overview, use the `overview` settings on `update_brand_app` with enabled IDs from `list_brand_apps`. The email signature stays white. `fields` makes a detail required (an example shows until it is filled in), optional (shows only when filled in) or hidden.

## 5. Check before handing it over

- Run `check_colors` on every color you used. Replace anything that is off palette.
- For a live website, call `check_website`. To bring it in line, edit the site's code: change the colors under `colors.change`, load the fonts from `loadWith`, and put the logo under `useLogo` in the header and footer. Then publish the site and check it again.
- Read the result against the guide's do's and don'ts.
- End with one line that lists any rule you could not follow and why. If everything follows the guide, say so in one line.

## 6. When a request breaks the guide

Say which rule it breaks and offer the on-brand version first. If the person still wants it, do it and mark it as off brand. Never change the guide itself to make a request fit.

## 7. Editing the guide

Changes made with the write tools are published to the live guide right away, unless you add `draft: true`.

For an authorized import of source logos from Figma, use the companion [Figma to Guidelines skill](../figma-to-guidelines/SKILL.md) to export and verify the actual logo layer as SVG. This is different from altering an approved logo while making other work.

- `update_typography` replaces the whole list; `update_brand_colors` replaces only supplied paint families. Read current values first. For presentation alone send `gridColumns`, `gradientGridColumns` or `gradientPlacement` (inline or separate), omitting the paint families.
- Call `get_logo_section` before changing logos, so you see every lockup and colorway first.
- If the owner asks to make a published guide’s logo ZIP downloadable, call `update_logo_display` with `showDownloadPackage: true`. It uses an uploaded ZIP if there is one; otherwise it packages the guide’s visible vector logos. Confirm the guide’s Logos section shows the download. To hide it without removing any files, pass `false`. Do not enable a public download unless the owner requests it. Set `downloadButtonColor` and `downloadButtonHoverColor` (HEX) independently; text contrast is automatic and colors alone never enable downloads.
- Before any delete (`delete_logo`, `delete_logo_colorway`, `delete_brand_guide`), say exactly what will be removed and get a clear yes. A deleted guide cannot be brought back.
- Every change keeps the version before it. To undo one, call `list_guide_versions`, tell the person which version you will bring back, and call `restore_guide_version`. A restore replaces the whole guide, so later changes in other sections go back too.
- **Drafts:** when the person wants to look at changes first, send `draft: true` with every editing and reading tool. Nothing is live until `publish_guide_draft`: ask before you call it. `discard_guide_draft` throws the draft away. `list_brand_guides` shows which guides have a draft. If the live guide changed after the draft was started, publishing is refused: tell the person, and use `replaceNewerChanges` only when they agree that those changes are replaced.
- **Who can see it:** `set_guide_access` makes a guide public or private, with a password if the person wants one. Only change this when they ask. Ask them to choose the password, and to keep it, because it cannot be read back. Do not put the contents of a private guide in public places.
- **Own sections:** photography, icons, illustration, motion, partnerships and other rules go in sections. Read them with `get_custom_sections`, change them with `update_custom_section`, and add pictures with `upload_section_media`. Items left out of a block's list are deleted, so send the ones that should stay. `remove_custom_section` keeps the content, so the section can come back. Videos and Lottie files are added in the editor.
- After a change, give the person the guide link so they can see it live. A draft has no link yet.

## 8. Audience portraits

1. Read the exact guide with `get_brand_assets` and identify the audience card by stable ID or exact unique name.
2. Use a supplied portrait only if the user authorizes public use. If none is supplied, ask whether they have a suitable headshot or want a fictional sample. If they already requested a sample and an image-generation tool is available, generate one square, centered headshot per selected persona. Use distinct fictional people and do not present them as real customers.
3. Call `upload_audience_portrait` with the actual PNG, JPEG, or WebP bytes as standard Base64, the real extension, and `confirmPublicPhoto: true` only after the user has agreed to use the image on their public guide. The limit is 2.5 MB and 2048 pixels per side. If an existing portrait is present, ask before replacing it.
4. If the client cannot generate or pass image bytes, ask for an attachment, use an approved hosted HTTPS image through the existing strategy photo field without losing other audience cards, or leave the initials in place. Never use an Application or logo upload as a substitute for a persona photo.
5. Verify the match with `get_brand_assets` and send the guide’s Brand Strategy link.

## 9. Brand strategy presentation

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
| Does a website follow the guide, and what to fix | `check_website` |
| Logos, colors and fonts of an existing website | `read_website` |
| The website printed on cards and letterheads | `update_guide_website` |
| Logo lockups and colorways | `get_logo_section` |
| Signature, cards, badge, letterhead, icons, social images | `get_brand_app_files` |
| Photography, icons and other own sections | `get_custom_sections` |
| How often the guide is visited | `get_guide_statistics` |
| Put a draft live | `publish_guide_draft` |
