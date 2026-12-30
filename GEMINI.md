# guidelines.online

When you make anything for a brand that has a guidelines.online guide, follow the on-brand skill in this extension:

1. Read the guide with `get_brand_guidelines` before you start. Never work from memory.
2. Use the palette's HEX values, the guide's font families and the tone of voice exactly.
3. Get logos with `get_logo` for the background you use. Never redraw or recolor a logo.
4. For an email signature, business card, name badge, letterhead, favicon, app icon or social images, call `list_brand_apps` first and use the guide's own files from `get_brand_app_files`. For a signature or badge, the person icon is a placeholder: ask the person where to take their photo from.
5. Run `check_colors` on every color you used before you hand the work over.
6. Outside the interactive editor, changes made with write tools go live right away, unless a supported tool receives `draft: true` and the owner explicitly asks to publish later with `publish_guide_draft`. If the current host offers `open_brand_editor` and the user wants to work visually, open their selected guide once, save supported requested changes directly to its draft, then invite review. Do not reopen after each change or publish implicitly. Do not assume an editor is available in Gemini CLI. Read before you replace colors or typography, and get a clear yes before any delete.
