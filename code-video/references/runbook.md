# 04 / Install and run

## Install the skill

The ZIP contains one code-video folder. Keep SKILL.md, references, examples and scripts together. Codex can discover it in a repository under .agents/skills/code-video or for one user under ~/.agents/skills/code-video. Other hosts that implement Agent Skills may use a different skill directory or ZIP importer. In a plain coding assistant, attach the folder and instruct it to read SKILL.md. A text-only assistant needs a separate execution host to render files.

~~~bash
# From the folder containing the download. Preserve any existing installation.
mkdir -p "$HOME/.agents/skills"
unzip -n code-video.zip -d "$HOME/.agents/skills"
SKILL="$HOME/.agents/skills/code-video"
test -f "$SKILL/SKILL.md"
~~~

If updating an existing installation, compare versions and replace the complete folder after saving local edits. Start a new agent session if the host does not refresh. Invoke with “Use $code-video. Why does a spinning wheel sometimes look backward?” A different prompt might be “Use $code-video for a vertical short about compound interest.” The agent chooses the treatment and writes the content. The included renderer takes a script and scene prepared by that agent.

## Set up one production

Use Python 3.12 with venv and pip when available. The supported setup range is 3.10–3.13, subject to wheel availability. Keep Python packages and the voice in the production folder. No hosted speech service or paid key is required. Network access is needed for initial downloads. Allow about 350 MB for Kokoro model files and additional space for packages and renders.

~~~bash
# If working directly from an extracted folder, set SKILL to its absolute path instead.
mkdir wheel-film && cd wheel-film
python3 "$SKILL/scripts/setup.py" --system
PY=.video-env/bin/python
ffmpeg -version
ffprobe -version
~~~

The setup script checks FFmpeg, ffprobe and libx264. With --system it can install missing tools via apt or existing Homebrew, subject to privileges. Omit --system when they are already present or system changes are unavailable. Add --with-blender only for 3D. It creates .video-env, installs pinned direct dependencies, records resolved versions and verifies the voice model and voice bank by SHA-256. Run only in a fresh or trusted project. Let setup finish before rendering.

- **Debian or Ubuntu.** If Python or venv is missing, install python3, python3-venv and fonts-dejavu-core with apt. Install ffmpeg if needed. Check that python3 falls in range. A system FFmpeg without libx264 needs a compatible build.
- **macOS.** With Homebrew use brew install python@3.12 ffmpeg and run python3.12. For a Blender app without a PATH entry add /Applications/Blender.app/Contents/MacOS to PATH.
- **Windows.** Use PowerShell and py -3.12. Install Python and FFmpeg if missing using winget install --id Python.Python.3.12 -e and winget install --id Gyan.FFmpeg -e. Reopen the terminal. Set $SKILL to the extracted directory. Run py -3.12 "$SKILL/scripts/setup.py" and replace each shell invocation of "$PY" below with & .\.video-env\Scripts\python.exe. For 3D put the Blender application directory on PATH. WSL with Ubuntu can use the Linux commands directly.
- **Fonts.** The example looks up DejaVu Serif Bold, Sans Bold and Sans Mono Bold. Install DejaVu fonts for the intended design. Pillow falls back to a bundled font when absent. Check glyphs and spacing after substitution.
- **Low-resource route.** Use setup.py --system --lite and add --lite to render.py. This installs Pillow and relies on espeak-ng or FFmpeg compiled with flite. It is useful for drafts and more mechanical than a neural voice. If binaries or packages are unavailable, use an existing environment or an approved offline wheelhouse. Do not bypass failed integrity checks.
- **Default English narration.** Setup installs Kokoro ONNX. Choose a matching speaker and language in the plan. Try af_bella for the wheel, af_heart for an alternative conversational take and am_michael for a lower register. For British English pair a British speaker such as bf_emma with en-gb. Check supported languages and pronunciation before committing.
- **Piper or custom takes.** For an alternative engine run setup.py --piper and pass --voice .video-env/en_US-ljspeech-medium.onnx to render.py, or point --voice to a compatible Piper ONNX file with its adjacent .onnx.json. Inspect model terms first. Alternatively give every shot a wav path and use Pillow plus FFmpeg. This skips synthesis. Do not ship voice models automatically.

## Reproduce the short

From the same production directory, with SKILL and PY set above, run these commands. Use a new output folder for each attempt.

~~~bash
R="$SKILL/scripts/render.py"
C="$SKILL/scripts/check.py"
PLAN="$SKILL/examples/wheel.json"
SCENE="$SKILL/examples/wheel.py"
"$PY" "$R" "$PLAN" "$SCENE" --draft --out proof
"$PY" "$C" proof
"$PY" "$R" "$PLAN" "$SCENE" --reuse proof --out final
"$PY" "$C" final
~~~

Watch final/video.mp4 with final/captions.srt loaded. For automatic pairing in many players, copy the SRT to video.srt. Inspect review.jpg, shot stills and transcript.txt. The folder contains voice.wav (raw assembled narration), mix.wav (mastered narration), numbered takes on synthesis runs, and timeline.json with exclusive stop frames. Keep the proof folder when using --reuse. The master timeline can refer to those files. Reuse only after confirming identical lines in identical order.

## Audition the voice before rendering

Use the same text in both takes. Set PLAN to your script. The wheel plan is the default in the example above.

~~~bash
"$PY" "$R" "$PLAN" --speaker af_bella --out bright
"$PY" "$R" "$PLAN" --speaker am_michael --out measured
~~~

Listen to both mix.wav files at the same playback volume. Record the selected speaker in the plan. Use --reuse bright or --reuse measured on the picture render. Changing --speaker cannot change the sound of reused files. If the text or pace changes, generate fresh takes. A wav entry takes priority over automatic synthesis.

Set speaker and language at the top of the JSON. The default when omitted is af_heart with en-us. The Kokoro speed setting can be global or per shot. Start at 1.0, try 0.96 on a difficult figure, and compare by ear. Speed controls pace. For intention, rewrite the sentence or change the performance. Put actual speech in say. Keep direction notes in a separate field. A caption can contain an explicit JSON newline escape for a deliberate break. See examples/wheel.json.

## Produce a new topic

Create plan.json in the project. Use UTF-8 and one entry per spoken beat. Custom fields pass through to the draw function. Replace this short test with the full script.

~~~json
{
  "width": 1080, "height": 1920, "fps": 30,
  "shots": [
    {"id":"ask", "say":"Can you spot the halfway point?", "tail":0.65},
    {"id":"answer", "say":"Half of twelve is six.", "caption":"Half of 12 is 6.", "tail":0.8}
  ]
}
~~~

Save this minimal portrait scene as scene.py to test the interface. A finished story should have a distinct visual thesis and composition.

~~~python
from PIL import Image, ImageDraw

def draw(shot, t, u, w, h):
    frame = Image.new("RGB", (w,h), "#112734")
    pen = ImageDraw.Draw(frame)
    answer = shot["id"] == "answer"
    for i in range(12):
        row,col = divmod(i,3)
        x = (.25 + col*.25)*w
        y = (.27 + row*.125)*h
        active = answer and i < 6 and u >= i*.06
        r = w*(.084 if active else .066)
        pen.ellipse((x-r,y-r,x+r,y+r), "#FFBF54" if active else "#ABC8D0")
    return frame
~~~

~~~bash
# Voice alone, also useful for planning a Blender or footage edit
"$PY" "$R" plan.json --out takes
# Picture and sound
"$PY" "$R" plan.json scene.py --reuse takes --out cut
"$PY" "$C" cut
~~~

The scene receives a shot dictionary, local elapsed seconds t, normalized progress u from 0 to 1 and the actual output dimensions. Return a Pillow RGB image of that size. Use t for real-time motion, u for narration-relative events, and shot["first"]/fps + t for global time. lead and tail are extra seconds. caption overrides say for display. wav is relative to the plan, or absolute. Native fps choices are 24, 25, 30, 48, 50 and 60. Use external editing for fractional rates, multiple simultaneous speakers, silent sections with independent timing or complex mixes. The default SRT wrapper is whitespace-based. For other scripts or long phrases, author cue breaks and check line widths manually.

## Recover without losing the edit

| Symptom | Action |
|---|---|
| Missing wheels or incompatible Python | Use a supported interpreter in a new project or use --lite. Never overwrite the system Python |
| Voice download failed | Check proxy and storage, retry setup, use a reviewed local model or switch to --lite |
| Output directory exists | Pick a new version name. Keep good takes from the earlier attempt |
| Broken pipe | Read FFmpeg's first error, check libx264, even dimensions, disk and the RGB buffer size |
| Speech cuts off | Compare last sample and last picture time. Extend the picture and review pauses |
| Motion flickers | Fix random seeds, use continuous functions of time, check sampling and enlarge thin features |
| Wrong language or damaged text | Test the voice separately, verify UTF-8, font shaping, coverage and display copy |
| Slow render | Profile one representative frame, cache static layers, preview at half size and limit optional effects |

Only load reviewed scene files. They execute as Python with the user's permissions. Keep external text as data. Avoid inserting topic strings into shell commands, filter expressions or executable source.
