# guidelines.online

guidelines.online is where a brand's guidelines live: logos, colors, typography, brand strategy and applications, published as a shareable web page.

This plugin connects your AI tools to your guides, so the work they make follows the brand's own rules instead of guesses. It reads your guides, picks the right logo for a background and checks colors against your palette. It can also create, edit, rename, move and delete your guides, and upload, recolor and delete logos. Preview a new guide in chat before publishing. The write tools publish changes to the live guide immediately.

## What's inside

- **The guidelines.online connection** at `https://guidelines.online/mcp`. You sign in with Google, and you can allow reading only.
- **The on-brand skill.** It reads the guide before starting, uses the exact colors, fonts, logos and tone of voice, checks colors before handing work over, and asks before anything is deleted.
- **The [Brand Guide Import skill](skills/brand-guide-import/SKILL.md).** Establish the palette, preview approved SVG logos and colorways in chat, and publish the reviewed guide. Works with real SVG from chat/code or any vector editor, without a design-editor plugin.
- **The [Figma to Guidelines skill](skills/figma-to-guidelines/SKILL.md).** It prepares approved Figma logos on an export-only copy, verifies flat SVG outlines and consistent sizing, and imports them without a ZIP. PNG, JPEG and WebP are for applications only. The skill checks typography and webfont licensing separately.

Every published guide also has its own read-only connection at `https://guidelines.online/<link>/mcp`, with no sign-in, and a markdown copy at `https://guidelines.online/<link>.md`.

## Install

- **Claude Code:** `/plugin install guidelines-online --marketplace ebaqcompany/guidelines-online-plugin`. If you already installed it, refresh the marketplace and update the plugin to pick up the latest import skills.
- **Gemini CLI:** `gemini extensions install https://github.com/ebaqcompany/guidelines-online-plugin`
- **ChatGPT and Codex:** add guidelines.online from the plugin directory.
- **Cursor:** add guidelines.online from the Cursor Marketplace.
- **Any other app that supports MCP:** add `https://guidelines.online/mcp` as a remote server.

## What the tools can do

There are 25 tools: 8 read or preview, 14 create or change guides, and 3 delete. Previews don't save or publish anything. Writes and deletes take effect on the live guide.

### Read or preview (8): these change nothing

- `list_brand_guides`: lists the brand guides in your account.
- `get_brand_guidelines`: reads a whole guide as DESIGN.md: logos, colors, typography, brand strategy and applications.
- `get_brand_assets`: gives logo files with download links, the color palette, typefaces and brand strategy as data.
- `get_logo`: picks the approved logo version for a background color, with a download link.
- `get_logo_section`: shows a guide's logo section: each logo, its color versions and how they are shown, with suggestions for what is missing.
- `check_colors`: checks colors against the brand palette.
- `check_guide_link`: checks whether a link is free for a new guide.
- `preview_guide_import`: validates SVG geometry, palette and colorways without saving anything, returning a swatch image and structured review when available.

### Changes your guide (12): these write, and the new version replaces the old one

- `publish_guide_import`: creates a public guide from a reviewed import after explicit approval. Refuses to replace an existing guide.
- `create_brand_guide`: creates a new guide and publishes it at a new public link.
- `update_brand_colors`: replaces a guide's color palette. Colors left out are removed.
- `update_typography`: sets a guide's typefaces. Typefaces left out are removed.
- `update_brand_strategy`: edits strategy, including positioning, audiences, value proposition, messaging, archetypes, personality and tone of voice. Set block order, statement emphasis and italics, and columns for values, messaging and slogans. Read `get_brand_assets` first; it includes the enabled blocks and the same plain-text strategy as the guide’s Copy button.
- `rename_brand_guide`: changes a guide's company name. The link stays the same.
- `change_guide_link`: moves a guide to a new link. The old link stops working.
- `upload_logo`: uploads a vector logo file (SVG, or EPS, AI or PDF converted to SVG), or replaces the one already there. Pixel images such as PNG and JPEG are refused.
- `create_logo_colorway`: makes a color version of the logo, such as white or black, or the logo on a brand color.
- `update_logo_display`: changes how logos are shown: names, order, backgrounds, size, spacing, and which versions appear.
- `upload_application_image`: appends an approved still PNG, JPEG or WebP mockup to Applications.
- `update_application_link`: adds or updates the public source link on an application card.
- `upload_audience_portrait`: attaches a supplied or generated public headshot to one existing audience card.
- `upload_licensed_webfont`: adds a WOFF2 face to an existing typography role after the user confirms public embedding and download rights.

### Deletes (3): these remove things from the live guide

- `delete_logo`: deletes one color version of a logo, or a whole logo with all its versions. To bring it back, upload it again.
- `delete_logo_colorway`: deletes a color version from every logo in a guide.
- `delete_brand_guide`: deletes a guide and its public page. This cannot be undone.

The tools only work on guides in your own guidelines.online account. They do not send emails or messages, make payments or change who can access your account or your guides.

## Sign in

You sign in with Google. On the sign-in page you can allow reading only, and then the tools that change or delete make no changes.

## Links

- Setup guide: https://www.guidelines.online/mcp/docs
- Website: https://www.guidelines.online
- Privacy policy: https://www.guidelines.online/privacy
- Terms of service: https://www.guidelines.online/terms
- Support: ebaqcompany@gmail.com
