# guidelines.online

guidelines.online is where a brand's guidelines live: logos, colors, typography, brand strategy and applications, published as a shareable web page.

This plugin connects your AI tools to your guides, so the work they make follows the brand's own rules instead of guesses. It reads your guides, picks the right logo for a background and checks colors against your palette. It also makes ready-to-use files from a guide: email signatures, social images, icons, business cards, name badges and letterheads. It can create, edit, rename, move and delete your guides, and upload, recolor and delete logos. It can also add your own sections, prepare changes as a draft, make a guide private and show how often it is visited. Outside the interactive editor, changes are published to the live guide page right away unless you ask for a supported draft.

## What's inside

- **The guidelines.online connection** at `https://guidelines.online/mcp`. You sign in with Google, and you can allow reading only.
- **The on-brand skill.** It reads the guide before starting, uses the exact colors, fonts, logos and tone of voice, checks colors before handing work over, and asks before anything is deleted.
- **The [Brand Guide Import skill](skills/brand-guide-import/SKILL.md).** Establish the palette, preview approved SVG logos and colorways in chat, and publish the reviewed guide. Works with real SVG from chat/code or any vector editor, without a design-editor plugin.
- **The [Figma to Guidelines skill](skills/figma-to-guidelines/SKILL.md).** It prepares approved Figma logos on an export-only copy, verifies flat SVG outlines and consistent sizing, and imports them without a ZIP. PNG, JPEG and WebP are for applications only. The skill checks typography and webfont licensing separately.

Every published guide also has its own read-only connection at `https://guidelines.online/<link>/mcp`, with no sign-in, and a markdown copy at `https://guidelines.online/<link>.md`.

## Install

- **Claude Code:** `/plugin install guidelines-online --marketplace ebaqcompany/guidelines-online-plugin`. If you already installed it, refresh the marketplace and update the plugin to pick up the latest skills.
- **Gemini CLI:** `gemini extensions install https://github.com/ebaqcompany/guidelines-online-plugin`
- **ChatGPT and Codex:** add guidelines.online from the plugin directory.
- **Cursor:** add guidelines.online from the Cursor Marketplace.
- **Any other app that supports MCP:** add `https://guidelines.online/mcp` as a remote server.

## What the tools can do

The standard account connector currently exposes 43 tools: 15 read-only, 25 that change guides or generate files, and 3 delete tools. Outside the interactive editor, changes go live immediately unless the tool supports a draft and you ask for one; preflight makes no changes.

### Interactive editor (limited preview)

The embedded visual editor has been tested in isolated ChatGPT and Claude connections with fictional data, including the corrected visual resource in both hosts; it is not enabled for the standard public connector. Availability depends on the AI host and connector configuration. The host may display the editor differently; compatibility with other clients, including CLI clients, is not implied.

When your connection offers `open_brand_editor`, use it to open your selected guide. The settings panel starts collapsed and the guide picker stays above the canvas. For supported content changes, ask your AI to edit the selected draft; saved changes should appear in the same open editor without reopening or refreshing. Manual changes have explicit Save draft and Discard controls; Publish is deliberate. The full web editor remains available for advanced media uploads, applications, account/access controls and other unsupported settings.

The editor-enabled preview has 48 tool definitions in total: the 43 standard tools plus the model-visible `open_brand_editor` and four app-only sync, save and publish definitions. These four are not assistant-callable workflow steps. When the editor is not offered, use the standard tools with `draft: true` on supported changes and review in [the web editor](https://app.guidelines.online/).

### Read only (15): these change nothing

- `list_brand_guides`: lists the brand guides in your account.
- `get_brand_guidelines`: reads a whole guide as DESIGN.md: logos, colors, typography, brand strategy and applications.
- `get_brand_assets`: gives logo files with download links, the color palette, typefaces and brand strategy as data.
- `get_logo`: picks the approved logo version for a background color, with a download link.
- `get_logo_section`: shows a guide's logo section: each logo, its color versions and how they are shown, with suggestions for what is missing.
- `check_colors`: checks colors against the brand palette.
- `read_website`: finds the logos, colors and fonts of an existing website, for you to review. Saves nothing.
- `check_website`: compares a website with a guide and lists the colors, fonts and logo versions to change, with what is needed to fix them. The website itself does not change.
- `check_guide_link`: checks whether a link is free for a new guide.
- `list_guide_versions`: lists the earlier versions of a guide: when each was published, by which app, and which sections changed.
- `list_brand_apps`: lists the ready-made apps of a guide (email signature, social profiles, favicon, app icon, business cards, name badge, letterhead with envelope), how each is set up and which files it has.
- `preview_brand_app`: shows a picture of one app, also with someone's own details.
- `get_custom_sections`: lists the sections the owner added to a guide, such as photography, icons or rules, with everything in them.
- `get_guide_statistics`: shows how often a published guide was opened: views, visitors, reads by AI apps, sources, countries and devices. Only the guide's owner can see this.
- `preview_guide_import`: checks transparent, flattened SVGs for live type, masks, embedded images and inconsistent logo sizing. Reviews artwork colors separately from the preview backgrounds, with an optional in-chat swatch image and no uploads or publishing.

### Changes your guide (25): these write to your live guide or make new files

- `publish_guide_import`: publishes a new guide from an explicitly approved import plan. Rechecks the plan and refuses to replace an existing link.
- `upload_application_image`: appends a PNG, JPEG or WebP mockup to the guide's Mockups section, with an optional owner-approved public source link.
- `update_application_link`: sets or removes a source link on an existing mockup. The image opens the link.
- `upload_audience_portrait`: adds an approved still headshot to one audience card without changing the rest of its profile.
- `upload_licensed_webfont`: uploads a WOFF2 file to a named typography role and weight, when public web embedding is confirmed. Google Fonts in the picker use `update_typography` instead.
- `get_brand_app_files`: makes the files of one app and returns download links: signature HTML with social icons, PNG or ZIP images (all networks or one), icons and print-ready PDFs in US and international sizes. Takes a person's details and photo for their own signature, card or badge. The guide itself does not change; a photo is kept at a public address that is hard to guess, because emails load it from there.
- `update_brand_app`: shows or hides an app on the guide, and changes its style, approved logo colorway (locked artwork and asset background), mockup background (a color of the guide), paper size, which details are required, optional or hidden, and the company's details, including the social icons in the email signature.
- `create_brand_guide`: creates a new guide and publishes it at a new link, or keeps it as a draft.
- `create_guide_from_website`: creates a guide with the logos, colors and fonts of an existing website, after you reviewed them.
- `update_guide_website`: sets the brand's own website address, which is printed on business cards and letterheads.
- `update_brand_colors`: replaces a guide's color palette. Colors left out are removed.
- `update_typography`: sets a guide's typefaces. Typefaces left out are removed.
- `update_brand_strategy`: sets purpose, vision, mission, tagline, slogans, values, personality and tone of voice.
- `rename_brand_guide`: changes a guide's company name. The link stays the same.
- `change_guide_link`: moves a guide to a new link. The old link stops working.
- `restore_guide_version`: publishes an earlier version of a guide again. The version it replaces is kept, so this can be undone.
- `upload_logo`: uploads a vector logo file (SVG, or EPS, AI or PDF converted to SVG), or replaces the one already there. PNG, JPEG, and SVGs with embedded or linked images are refused. From Figma, export the logo or lockup vector layer itself as SVG; use PNG or JPEG only for application mockups in the editor.
- `create_logo_colorway`: makes a color version of the logo, such as white or black, or the logo on a brand color.
- `update_logo_display`: changes logo names, order, backgrounds, size, spacing and visibility. To make the logo package publicly downloadable, use `showDownloadPackage: true` after the owner asks. An existing uploaded ZIP takes precedence; otherwise the guide builds a ZIP from visible vector logos.

- `update_custom_section`: adds a section to a guide, such as photography, icons, illustration, motion or your own rules, or changes one.
- `upload_section_media`: adds a picture (PNG, JPEG, WebP or SVG) to a section, or replaces one.
- `remove_custom_section`: takes a section off the page. Its content is kept and it can come back.
- `set_guide_access`: makes a guide public or private, and sets or removes the password of a private guide. A password can be set but not read back.
- `publish_guide_draft`: puts the unpublished draft of a guide live.
- `discard_guide_draft`: throws away the unpublished changes of a live guide. The live guide does not change.

### Drafts

Add `draft: true` to a supported editing tool to save the change to the guide's unpublished draft. The live guide stays as it is until `publish_guide_draft`. Supported reading tools take `draft: true` too. `create_brand_guide` can start a guide as a draft, or make it private from its first moment.

### Deletes (3): these remove things from the guide (logo deletions can also target a draft)

- `delete_logo`: deletes one color version of a logo, or a whole logo with all its versions. To bring it back, upload it again.
- `delete_logo_colorway`: deletes a color version from every logo in a guide.
- `delete_brand_guide`: deletes a guide and its public page. This cannot be undone.

The tools only work on guides in your own guidelines.online account. They do not send emails or messages, make payments or change who can access your account. Only `set_guide_access`, `create_brand_guide` and `publish_guide_draft` affect who can see a guide.

## Sign in

You sign in with Google. On the sign-in page you can allow reading only, and then the tools that change or delete make no changes.

## Links

- Setup guide: https://www.guidelines.online/mcp/docs
- Website: https://www.guidelines.online
- Privacy policy: https://www.guidelines.online/privacy
- Terms of service: https://www.guidelines.online/terms
- Support: ebaqcompany@gmail.com
