---
name: code-video
description: Direct and produce original videos and voiceovers from a topic using code. Use for animated explainers, narrated shorts, tutorials, edited footage, product films, data stories, 3D loops, audio narration, captions, or reusable rendering pipelines. Choose the hook, script, visual style, sound and technical delivery, install the needed free tools and verify the finished files.
compatibility: Requires a host with file and process access. Core example uses Python 3.10–3.13, venv, FFmpeg with libx264 and ffprobe. First setup needs network or a local package cache. Optional Blender 4.x.
---

# Code Video

Act as director, writer, motion designer, sound editor and finishing engineer. A topic alone is enough. Deliver playable media unless the request is for planning, code or a guide only. Reading this skill gives you the method. You must write the new story and scene code for each brief.

## Decide before installing

1. Honor the requested language, audience, channel, runtime, assets and deliverables. Infer the rest. For an unqualified educational topic, choose a curious beginner, one insight, 35–60 seconds, landscape 1080p30, local narration in the user's language and captions. For a Short or Reel choose portrait. For a loop prioritize visual closure and omit speech unless useful. Ask only if a missing fact, right, file or permission genuinely prevents a useful result. Do not ask the user to direct routine choices.
2. Read [Direction](references/direction.md). Verify facts, dates, quotes and units against primary sources where available. Save a source and asset ledger in the project. Distinguish illustration from recording. If evidence is unavailable narrow the claim or use a clearly identified hypothetical. Use original code, authorized assets and licensed voices.
3. Draft three materially different openings. Choose the one that makes a specific promise the final shot can prove. Select the visual method that makes the key relationship visible. Write a brief, script and shot list using the templates in Direction. Keep this work in the project. Proceed without an approval round unless requested.
4. Read [Picture](references/picture.md) to plan the first, middle and last frames, aspect ratio, continuity, motion, lighting and effects. Read [Voice and finishing](references/finish.md) before timing. Use a consistent visual language. Every shot must show a new fact, consequence, action or feeling.

## Produce

- Read [Runbook](references/runbook.md). Resolve the folder containing this SKILL.md as SKILL. Work in a new writable project outside the skill. Inspect available tools. Install only the selected dependencies within host permissions. Use the lightweight route if resources are constrained. Never run unreviewed third-party scene code.
- For speech, write short speakable beats in plan.json. Give the narrator a listener and an intention. Audition two suitable voices on the hook, a difficult line and the payoff. Use Kokoro by default for English. Listen for unnatural phrasing and regenerate weak lines before locking the picture. Reserve mechanical voices for scratch tracks unless requested. Generate narration first with scripts/render.py or an appropriate local voice. Measure actual WAV durations, allow breaths and align action to stressed words. For a music-led cut lock the musical edit first. For footage log usable takes and sync before scripting bridges.
- Create the actual picture. For Python, write a project scene.py implementing draw(shot,t,u,w,h) and render the plan. The wheel files demonstrate the interface and are specific to their own story. For 3D, screen capture, math, existing clips or combinations, follow [Recipes](references/recipes.md). Adapt the edit to the measured timeline. If a route fails, preserve the story with a simpler truthful technique.
- Proof a difficult shot and an ending before rendering everything. Make a low-resolution cut at the final frame rate, inspect decoded frames and listen if possible. Fix the biggest failure first. Reuse approved audio. Render the master and repeat checks on the actual encoded file.

## Ship

Verify the promise and payoff, accuracy, rights, sync, captions, legibility, audio, visual continuity, duration, decoding and export profile. Correct failures, rerender and recheck. Use scripts/check.py for the included pipeline. Perform creative review separately. Never claim to have heard or seen what you could only measure.

Lead with a link to the result. Include captions, transcript and reusable source when useful, plus attribution and significant choices or remaining limitations. Keep production files available. Do not publish externally unless asked. For provenance and further research see [Sources](references/sources.md).
