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
For example, this group starts at actions 0 and 2 in `change-server.en.json`.

```md
    <!-- film change-server 0 2 -->

    ### Server list

    Tap the server on Home, then your provider. Here they are **Auto** and *Example VPN*.

    ### Choose a server

    Tap the server you want, such as *Germany*.

    <!-- /film -->
```

Give each goal one heading and one instruction. Put optional explanations in a question disclosure underneath.
Finish with a visible result. Match each recorded label in the instruction, in order. Use bold for controls,
emphasis for examples and inline code for typed values. For an icon use its name as a title, such as
`**+**{ title="Add configuration" }`. The same text serves the player, text view and browsers without JavaScript.

For a film awaiting capture, put `pending` after the numbers in the opening marker and name both takes in
`tools/guides/waiting.txt`, with `retake:` before a take that replaces one. The page shows the steps until the take is
imported. The import takes each language off the list, and `pending` off both pages with the last of them. For an optional
Windows picture use a line like
`<!-- picture tv.windows TV address and code -->` with translated alt text. Supply `tv.windows.en.webp` and
`tv.windows.ru.webp` in `docs/guides/media/`. The build drops the line if the file is absent.

### Recording and publishing

Use a made-up provider and a profile APK of `tool/qa/main_marionette.dart`. The phone recorder uses an emulator.
Set `GUIDE_APP` to the client checkout, `GUIDE_WORK` to a scratch directory and `ANDROID_HOME` to the Android SDK.
Install FFmpeg and put both ffmpeg and ffprobe on PATH. Run these from the documentation root.

```bash
pip install websocket-client pillow cryptography
bash tools/guides/emulator.sh phone &
python tools/guides/record.py <app.apk>
python tools/guides/publish.py "$GUIDE_WORK/../takes" connect.en connect.ru
python tools/guides/check.py
mkdocs build --strict
```

Omit the take names to import all JSON files in that directory. Before importing, compare each chapter start with
its zero-based step in the take. The result counts as a step. Windows and TV names end in `-windows` and `-tv`.
The transfer guide uses `tv`, with `tv.phone.en.mp4` and `tv.tv.en.mp4` on the clock in `tv.en.json`, likewise for Russian.
The importer produces one seekable MP4 per language and device, WebP pictures per chapter and timing data in
`hooks/films/`. Keep those outputs together. If regrouping an unchanged take use `--reuse-video`. For wording
alone rebuild the site. Check the highlighted names, pictures and result in both languages before publishing.

Windows capture uses `tools/guides/windows/prepare.ps1` and `tools/guides/windows/record.py` in a Hyper-V machine.
`GUIDE_VM`, `GUIDE_VM_USER` and `GUIDE_VM_PASSWORD_FILE` name the machine, its administrator and the password file.
Restore its checkpoint afterwards. The two-device transfer recorder is `tools/guides/tv.py`.

### The controls beside the words

Where a guide is told in words (in Text only, without a film, with a film that is `pending`, without scripts) each sentence
has the controls it names under it, drawn out of the app's own widgets. `hooks/steps.json` lists them by hand, step by
step, one list for both languages. A guide without films has its tabs named as their films would be: `disguise`,
`disguise-windows`, `disguise-tv`. `hooks/elements.py` explains the entries.

```bash
GUIDE_APP=<client checkout> python tools/guides/draw_elements.py [phone] [windows] [tv]
GUIDE_APP=<client checkout> python tools/guides/check.py --elements
```

The first command runs the client's `test/guides/` walks for the devices named, or for all three, and replaces their
pictures and `hooks/elements.json`. It needs Flutter and Pillow, and no emulator. If a walk does not find a control,
the command prints its name and replaces nothing. The check names a control that the text or the client's
labels no longer have, and a bold word that has no picture and is not listed as needing none.
