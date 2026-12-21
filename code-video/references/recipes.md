# 05 / Rendering recipes

Choose the lightest renderer that expresses the idea accurately. The core setup covers Pillow, Kokoro and FFmpeg. Other tools are optional. Install them only on the route that needs them. Commands below assume a POSIX shell in the project with SKILL and PY set as in the runbook.

## Python graphics, charts and compositing

For clean diagrams use the included draw interface. Draw the background once, cache it and copy it before moving foreground elements. Use vector paths or draw at twice delivery resolution and downsample with Pillow's LANCZOS. Test fades against both dark and light backgrounds. For complex plots install Matplotlib in the project with "$PY" -m pip install matplotlib. Select the noninteractive Agg backend before importing pyplot. Convert its RGBA canvas to a Pillow image. Freeze layout and axis domains before animating.

**Data recipe.** Validate ranges, totals, missing values, units and source dates. Show the end-state comparison first on a sketch. Encode magnitudes with length from zero for bars. Use a clearly labeled scale for line charts. Make absence distinct from zero. Annotate a single change at a time and hold the complete chart. Label synthetic data. Avoid interpolating invented observations between irregular samples. Distinguish a percentage change from a change in percentage points.

For photomontage, separate layers only where the source provides enough coverage. Match grain, white balance and shadow direction. Avoid simulating a turning head by stretching a flat portrait. Build a rig or change shots. For procedural loops drive positions and colors from periodic functions of the same phase. Use a seed for each object and generate its properties once. Inspect the seam over three repetitions.

## Blender studio and physical scenes

Install Blender from the system package manager or the official distribution. Test blender --version. The included studio.py uses Blender 4.x, Cycles, area lights, materials, a fixed camera and analytic rotation drivers. No external assets are needed. Render from a disposable project. Blender executes flags in order.

~~~bash
mkdir -p rings
# Check a single frame before committing to the full render
blender -b --factory-startup --python-exit-code 1 -P "$SKILL/examples/studio.py" \
  -o "$PWD/rings/####" -f 1
# Render 96 frames. Use -s 37 -e 96 before -a to resume from frame 37.
blender -b --factory-startup --python-exit-code 1 -P "$SKILL/examples/studio.py" \
  -o "$PWD/rings/####" -a
ffmpeg -framerate 24 -start_number 1 -i rings/%04d.png \
  -vf "scale=out_color_matrix=bt709,format=yuv420p" -c:v libx264 -crf 17 \
  -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart rings.mp4
~~~

Choose Eevee for quick rasterized previews when the machine supports its graphics backend. Choose Cycles for reflection, refraction or soft light that materially affects the shot. Test CPU rendering before relying on GPU availability. The example uses 24 samples and disables denoising for build compatibility. Increase samples to control noise. Enable a supported denoiser only after checking temporal stability on adjacent frames.

For realistic scenes, set scale and frame rate before simulation, bake dynamics, inspect contact poses and render preview frames at maximum speed, closest approach and rest. Use PNG for display-ready SDR, multilayer half-float EXR for linear compositing. Budget storage using a measured test frame times the frame count. Keep sequences until the final file decodes. Match frame_start + shot.first to the narration edit list. At 24 fps regenerate the timing plan at 24 before animating.

## Manim Community for proofs

Use a separate environment for this optional renderer. On Debian or Ubuntu, install build-essential, pkg-config, libcairo2-dev and libpango1.0-dev if native builds are needed. On macOS use Homebrew cairo, pango and pkg-config. Text and geometric shapes avoid the larger LaTeX dependency. For MathTex install a compatible TeX distribution and dvisvgm.

~~~bash
python3 -m venv .math
.math/bin/python -m pip install manim
.math/bin/manim --version
~~~

Save the following as proof.py. It draws two radii and makes the right angle visible through the same motion that creates it.

~~~python
from manim import *
class Quarter(Scene):
    def construct(self):
        ring = Circle(radius=2, color=GRAY)
        arm = Line(ORIGIN, 2*RIGHT, color=YELLOW)
        moving = arm.copy().set_color(BLUE)
        self.add(ring, arm, moving)
        self.play(Rotate(moving, angle=PI/2, about_point=ORIGIN),
                  run_time=1.5, rate_func=linear)
        self.play(Create(RightAngle(arm, moving, length=0.35)))
        self.wait(1)
~~~

~~~bash
.math/bin/manim -ql proof.py Quarter
.math/bin/manim -qh --fps 30 proof.py Quarter
~~~

Use the path reported by Manim. Replace run_time and wait values with the measured voice cues. Test whether viewers can identify the invariant without hearing the proof.

## Scripted interface demo

Use Playwright against an authorized local app with disposable data. Avoid exposing credentials, private notifications and personal browser sessions. Install in a separate environment.

~~~bash
python3 -m venv .screen
.screen/bin/python -m pip install playwright
.screen/bin/python -m playwright install chromium
~~~

For a reproducible code-driven animation, expose a seek(seconds) function in your own local page. Make it render the exact state at that time and await assets. Pause CSS animations and set their currentTime explicitly or draw Canvas from the supplied time. Start the local server before this example. For actual software walkthroughs capture real states with locators and assertions, not fabricated responses.

~~~python
from pathlib import Path
from playwright.sync_api import sync_playwright
Path("capture").mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width":1920,"height":1080}, device_scale_factor=1)
    page.goto("http://127.0.0.1:8000/")
    page.evaluate("document.fonts.ready")
    for i in range(90):
        page.evaluate("t => window.seek(t)", i/30)
        page.screenshot(path=f"capture/{i:05d}.png")
    browser.close()
~~~

Encode with the image-sequence command above using -framerate 30 -start_number 0 -i capture/%05d.png. For data-driven graphics, validate states before taking screenshots. Never use page load speed as the animation clock. For WebGL, fix the camera projection, pixel ratio, random seeds and simulation time step. Wait for textures, shadows and shader compilation before the first capture.

## Edit authorized footage with FFmpeg

Log source, rights, time in, time out, action, speaker, useful sound and continuity. Build a dialogue edit first for interviews. Retain original sound when the event itself is evidence. This example intentionally replaces clip audio with narration for a montage. It expects two SDR inputs with enough footage and an eight-second, 30 fps voice edit. Adapt exact lengths to the measured timeline.

~~~bash
ffmpeg -i wide.mp4 -i detail.mp4 -i mix.wav -filter_complex \
"[0:v]trim=start=2:duration=4,setpts=PTS-STARTPTS,fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v0];\
[1:v]trim=start=1:duration=4,setpts=PTS-STARTPTS,fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v1];\
[v0][v1]concat=n=2:v=1:a=0[v]" \
-map "[v]" -map 2:a:0 -c:v libx264 -crf 18 -c:a aac -ar 48000 -b:a 160k \
-movflags +faststart montage.mp4
~~~

For a mix of renderers standardize time base, dimensions, sample aspect ratio, frame rate, color and pixel format. Replace the two trim ranges with a generated list of segments. For xfade set matching time bases and subtract each overlap from total duration. A 0.4 s overlap between two 4 s segments gives 7.6 s. Extend handles before applying transitions to a locked voice edit.

## Choose a master

- **Web SDR.** Start with progressive H.264 in MP4, yuv420p, even dimensions, CRF 17–20, AAC at 48 kHz and faststart. Check the intended player. Increase CRF for smaller files and inspect fine type again. For a strict size cap, estimate total bits/second as 8 × allowed bytes / duration, reserve container overhead and subtract audio bitrate. Use two-pass bitrate encoding.
- **Further editing.** Keep a high-quality mezzanine such as ProRes or DNxHR with PCM audio, or a lossless frame sequence. Use an alpha-capable format such as RGBA PNG for transparent overlays. Test alpha in the receiving app.
- **Short silent loop.** Prefer MP4 or WebM where accepted. GIF limits color and uses centisecond delays. Use palettegen and paletteuse for GIF and check banding, cadence and file size.
- **HDR or broadcast.** Obtain the delivery profile. Check mastering display, transfer function, primaries, levels, bit depth, legal range, loudness and captions with suitable scopes. Do not declare compliance from a codec preset.

For a silent picture with a separately mastered soundtrack of matching duration, mux without re-encoding the picture. Compare both durations first. Avoid hiding an unfinished tail with -shortest.

~~~bash
ffmpeg -i picture.mp4 -i mix.wav -map 0:v:0 -map 1:a:0 -c:v copy \
  -c:a aac -ar 48000 -b:a 160k -movflags +faststart final.mp4
~~~
