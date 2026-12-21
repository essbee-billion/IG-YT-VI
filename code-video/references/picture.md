# 02 / Design the picture

## Specify the canvas before storyboarding

| Destination | Starting canvas | Cadence to try | Framing decision |
|---|---|---|---|
| General explainer | 1920 × 1080 | 30 fps | Put proof and context beside each other |
| Mobile full-screen | 1080 × 1920 | 30 fps | Stack subject and explanation, reserve the bottom and right for app controls |
| Feed | 1080 × 1350 or 1080 square | 30 fps | Favor one large centered action |
| Film or stylized short | 1920 × 1080 or 3840 × 2160 | 24 fps | Compose for silhouette, avoid fast pans |
| Desktop demo, sports, precise movement | Native capture or 1080p | 50 or 60 fps when genuinely sampled | Keep rapid detail trackable |
| Recorded interview | Match original | Preserve 25, 30, 24000/1001 or 30000/1001 as appropriate | Keep headroom, eye line and look room |
| Limited animation | 24 fps delivery | 12 distinct poses/s on twos | Animate camera or text on ones when useful |

Match the commissioning specification first. These are working choices. Check current platform overlays, crop previews, codec, duration and file size requirements at delivery. Recompose portrait and landscape separately. Try 7% side margins and 10% top/bottom as a first proof, increasing the mobile lower reserve to 20–25% and right reserve to 12–15%. Preview on a device. Never assume a universal safe zone.

Use a single time base. At 30 fps a frame lasts 33.33 ms. For 6.4 s use frames 0 through 191. Define intervals as [first, stop). For long or fractional-rate edits use rational timestamps, round cumulative boundaries and subtract adjacent rounded positions. For 29.97 use 30000/1001. Drop-frame timecode skips labels while preserving captured images. Inspect variable-rate sources for drift. Convert by timestamps before frame-index editing. Duplicated frames cannot recover unsampled motion.

## Storyboard with key frames

| Frame | Decision | Test |
|---|---|---|
| First visible frame | Show the subject already in a meaningful state | Can a stranger point to the subject in a small still? |
| Establishing wide | Define space, scale, orientation and stakes | Can the viewer predict where an action will land? |
| Medium or working shot | Show agent, tool and action together | Is the causal connection visible? |
| Insert or macro | Isolate the small decisive change | Can it be read without losing location? |
| Reaction or hold | Let a consequence register | Has the audience had time to look from cause to result? |
| Outgoing and incoming pair | Match gaze, geometry, action or deliberate contrast | Does attention land without searching? |
| Last frame | Make the answer, changed state or next action unmistakable | Can the viewer recall the opening and explain what changed? |

Draw the three most important poses before adding interpolation. For action, add anticipation, contact, passing position, overshoot and settle as needed. In dialogue keep cameras on one side of the line between speakers. Cross through a neutral view or a visible move. Preserve screen direction for travel, gaze and processes. Change shot size meaningfully or change angle by roughly 30° to avoid an accidental jump.

### Composition and type

Work in normalized positions, render at target resolution and measure actual glyph bounds. Start with a dominant focal object, a supporting reference and a quiet area. Use thirds for directional compositions and symmetry for comparison or ritual. Group by proximity and keep related elements aligned. Test in grayscale and at 320 pixels wide. Add a shape or direct label wherever color conveys meaning.

Choose a background, text, active accent and muted context. Reserve the accent for the thing being discussed. Sample the lowest contrast frame under moving text. Aim for at least 4.5:1 for ordinary text and 3:1 for large text, with a backing plate if necessary. Try 48–64 px captions and 84–120 px headlines on a 1080-high landscape canvas. Measure line width, ascenders, descenders and translated strings. Check glyph coverage, shaping and reading direction. Avoid fine saturated lettering that breaks down in 4:2:0.

## Choreograph motion

Give each move a verb. Reveal a hidden cause, compare states, follow an actor, indicate force, transfer attention or let an object settle. Pick one dominant motion at a time. If the eye must read, stabilize the background. Animate data faithfully. Linear time needs a linear clock even when a decorative label eases in.

| Need | Starting duration | Motion |
|---|---|---|
| Press, cursor feedback | 0.10–0.20 s | Immediate response, quick ease out |
| Label arrival | 0.20–0.40 s | Short travel with opacity, then hold |
| Redirect gaze | 0.4–0.8 s | Clear path with deceleration |
| Physical cause and effect | Depends on the phenomenon | Integrate motion in units, preserve contact and inertia |
| Dramatic reveal | 1.5–4 s | Controlled move, settle before the important line |
| Read or compare | Long enough to scan twice when dense | Hold, highlight one difference, release |

Use time in seconds. Sample this code once per frame. A loop of N frames uses i/N to avoid duplicating its endpoint. A one-way move uses i/(N-1) to include both endpoints.

~~~python
from math import pi, sin, exp, cos
def clamp(u): return max(0., min(1., u))
def smooth(u):
    u = clamp(u)
    return u*u*(3-2*u)
def out(u): return 1-(1-clamp(u))**3
def settle(t): return 1-exp(-8*t)*(cos(12*t)+(8/12)*sin(12*t))
def travel(a,b,u): return a+(b-a)*smooth(u)
def wave(i,n): return sin(2*pi*i/n)
~~~

A spring can convey a flexible latch. It distorts a measured quantity. A thrown object follows x = x0 + vx·t and y = y0 + vy·t − g·t²/2 in world coordinates with up positive. Convert to screen coordinates afterward. Stop penetration at the floor and reverse normal velocity with restitution below one. Use substeps for fast impacts. Check weight transfer, planted feet, joint limits, consistent volume and overlapping secondary motion. For a speaking rig align mouth closures to phonemes, lead stressed words with gaze and avoid identical blinks.

### Camera and optics

- Lock the camera when change happens inside the frame. Pan or tilt from a fixed point to follow or reveal. Truck sideways to show parallax. Dolly forward for a change in perspective. A zoom changes field of view from the same position. Orbit when geometry matters. Avoid simultaneous zoom, roll and orbit.
- With a 36 mm-wide sensor, test 24–35 mm for environment, 40–60 mm for normal perspective and 80–105 mm for details. Change distance to control perspective. Check near clipping and silhouette tangencies. Keep the important plane sharp. Rack focus only when it transfers attention.
- For a 180° shutter, exposure time is 0.5/fps, about 1/48 s at 24 fps. Test a shorter exposure for crisp fast details and longer for intentional smearing. Render subframe motion blur for moving geometry. Keep diagrams and text sharp. At low cadence slow the pan or increase sampling if edges stutter. Test repetitive patterns for aliasing.

## Shape light and surface

Start with the world and fill dimmed. Place one motivated key above and about 45° to one side of the subject. Check the resulting shadow shape. Add a broad fill from the opposite side until dark detail reads. Start one to two stops below the key at the subject. Add an edge light from behind only if the silhouette merges. Judge exposure on the rendered face or surface. Changing light distance changes illumination and apparent source size.

| Look | Light, material and background | Verify |
|---|---|---|
| Bright instructional | Broad key, near-axis fill, matte background | Labels and shadows stay distinct |
| Luxury metal | Long luminous strips, black flags, grazing edge | Reflections describe curvature without clipping |
| Glass | Bright field behind, dark side cards, modeled wall thickness | Refraction and edge definition survive export |
| Night interior | Visible practical as motivation, restrained cooler ambient fill | Dark details survive phone playback |
| Illustrated 2D | One consistent shadow vector, contact shadow and restrained texture | Shadow attaches to the correct plane |
| Outdoor scale | Directional sun, broad sky, subtle distance haze | Shadow direction and horizon agree across cuts |

Set units, bevel real edges, vary roughness before adding dirt, and include an object or shadow that establishes scale. Check normals, intersections and temporal noise. Work with scene-linear light for compositing. Select a view transform such as AgX for highlights in Blender. Apply the display transform once. Avoid baking a view transform into intermediate linear EXR files. Compare a known color patch before and after encoding. A metadata tag alone cannot convert HDR to SDR.

## Cut and finish with restraint

Default to a cut on a thought or action. Use a match cut for analogy, an occlusion for a hidden location change, a dissolve for elapsed time, a wipe for controlled comparison and a fade for closure. Let the incoming sound precede its image for a J cut or carry outgoing sound over the next shot for an L cut. Subtract overlap from running time. Keep handles on both sides.

For compositing, check straight versus premultiplied alpha on light and dark backgrounds. Use masks and shadows before glow. Bloom belongs on bright sources. Add grain once at delivery scale and check compression. Control depth with contrast and occlusion before blur. Supersample diagonal lines and downsample with a good reconstruction filter. Avoid strobing, rapid red changes and full-field flashes. Prefer no flashes at all. Review motion sensitivity and provide a calmer version when appropriate.
