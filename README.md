# Glitch documentation

Source for <https://glitch-vpn.github.io/docs/> — the integration guide for providers serving the
Glitch client. Pages live in `docs/`, the site is built with mkdocs-material and published to
GitHub Pages by `.github/workflows/pages.yml`.

## Running it locally

```bash
python -m venv .venv
./.venv/Scripts/python.exe -m pip install -r requirements.txt   # POSIX: .venv/bin/python
./.venv/Scripts/python.exe -m mkdocs serve
```

`mkdocs build --strict` is what CI runs. It fails on a broken internal link and on a page missing from
the `nav` in `mkdocs.yml`.

## Contributing

Every page has an edit link in its top right corner. Corrections to anything the client does
differently from what is written here are the most useful kind.

## Guides

`docs/guides/` is for people who use the client. A guide is two pages, `bypass.md` in English and `bypass.ru.md` in Russian,
served under `/ru/`. A bold word in a guide is a button or a line of the app, exactly as it stands there.

### Writing a guide

Keep each device in its own Markdown tab. Put a film marker before the first step and a closing marker after the last.
The key links the headings to their illustrated steps and scenes. For example, the Android tab starts like this.

```md
    <!-- film change-server -->

    ### Server list

    Tap the server on Home, then your provider. Here they are **Auto** and *Example VPN*.

    ### Choose a server

    Tap the server you want, such as *Germany*.

    ### Check the connection

    Look for the name below the button. When connected, the button says **DISCONNECT**.

    <!-- /film -->
```

Give each goal one heading and one instruction. Put optional explanations in a question disclosure underneath.
Finish with a visible result. Match each recorded label in the instruction, in order. Use bold for controls,
emphasis for examples and inline code for typed values. For an icon use its name as a title, such as
`**+**{ title="Add configuration" }`. The same text serves the player, text view and browsers without JavaScript.

Write for someone holding the device. Give the step a goal, then say where to start and what the reader should see.
If a choice is already selected, explain what keeping it does. Replace “if needed” with the detail that tells the
reader whether they need to act.

Read each question on its own. Answer it before linking elsewhere. For an error, keep the exact message and give
the next action that works on that screen. If the reader should wait, say what will change.

Write each language from its own screenshots. Keep labels exact and let the sentence around them follow the language.
Read the built guide at phone width, one instruction and its picture at a time. Check the full screen and the video too.
If the reader has to compare two results, make sure they can find both.

### Illustrated guides

Use one marker per device, for example `<!-- film connect -->`, and close it with `<!-- /film -->`.
A key can be shared across pages, such as `bypass-tv`. The reader uses the same
`hooks/scenes.json` for keyboard navigation, still images and video chapters.
For each heading put the widget IDs in `hooks/steps.json` in reading order. Both languages use the
same list. See `hooks/elements.py` for syntax. Add the shots and actions to `sequence` in
`tools/guides/studio.py`. Prefix a shot with `phone/` or `windows/` to show the other device beside the TV.
Both transfer tabs start at the first-run QR code. Use `--guide tv` for both capture passes.
Check the matching address and code, the sender name after connecting, the masked link,
the server count and the final provider tile. Compare country headings with the server
names in both languages. The capture harness checks the Flutter locale for every control.

Repeat `--guide` to share a capture between routing pages. The standard and advanced
walks have separate settings screens. Check the selected routing mode, the rule in
the final list and, for chains, the order of both servers. In `studio.py` a shot prefixed
with `?` is a still only. Use `!` in `steps.json` and a `view` comment in both translations
for an example outside the tabs, as in `route-address`.

In guide captures the app reads `guideInstalledVersion` from the test harness. Keep the
offered `sampleVersion` newer. When checking About, inspect both engine versions and
the update button after scrolling. Compare the diagnostic checks on both devices with
the app's default address list.

Use the checked-out client's prepared Flutter project, a fresh working directory per batch,
Python with Pillow and FFmpeg with libx264. Set GUIDE_APP, HEAVY (the shared Flutter queue),
and WORK. The default filter captures the published storyboards. Pass `--guide` to select a page, or `--name` for a Flutter test pattern.
To refresh the connection guide on all devices, run

```bash
python tools/guides/screen_walk.py "$GUIDE_APP" "$WORK" --guide connect
python tools/guides/screen_walk.py "$GUIDE_APP" "$WORK" --guide connect --compact
python tools/guides/studio.py "$WORK" connect connect-windows connect-tv --elements
python tools/guides/studio.py "$WORK" connect connect-windows connect-tv
python tools/guides/check.py
python tools/guides/check.py --elements
python tools/guides/check_studio.py
python -m mkdocs build --strict
```

Before cutting Windows or TV controls, repeat the capture with `--compact` for the narrow
windows and unfocused rows used by the storyboard. Discard temporary frames after checking
the results. Verify each label, pointer, version and final state in both palettes and both
languages. For transfers, check the address, code and document on both devices. System
dialogs and other apps stay in the instructions. The widget tests use sample data.
