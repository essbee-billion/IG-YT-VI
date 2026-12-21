# IG-YT-VI

**Code Video** is a filmmaking guide for people and an installable skill for coding agents. Start with a topic and work through the hook, script, shot design, narration, animation, editing, and export. The examples use Python, FFmpeg, and local speech synthesis. A Blender scene demonstrates 3D lighting and rendering.

## Read the guide

[Download the offline handbook](https://github.com/essbee-billion/IG-YT-VI/raw/refs/heads/main/Code-Video-Handbook.html) and open it in a browser to watch the narrated example. You can also read each chapter on GitHub.

1. [Choose the hook and structure the story](code-video/references/direction.md)
2. [Plan frames, movement, lighting, and effects](code-video/references/picture.md)
3. [Direct the voiceover, mix sound, and review the cut](code-video/references/finish.md)
4. [Install the tools and render the example](code-video/references/runbook.md)
5. [Choose a rendering workflow](code-video/references/recipes.md)
6. [Check sources and usage rights](code-video/references/sources.md)

## Install the agent skill

[Download code-video.zip](https://github.com/essbee-billion/IG-YT-VI/raw/refs/heads/main/code-video.zip) and extract the included `code-video` folder into your agent’s skills directory. For Codex, run these commands from the download directory on macOS or Linux.

```bash
mkdir -p "$HOME/.agents/skills"
unzip -n code-video.zip -d "$HOME/.agents/skills"
test -f "$HOME/.agents/skills/code-video/SKILL.md"
```

If you already have a copy, save any local edits and follow the [update instructions](code-video/references/runbook.md#install-the-skill). Start a fresh agent session and try this prompt.

> Use $code-video to make a vertical reel about how a great white shark hunts. Introduce each challenge before revealing the feature that solves it. Time the animation and captions to the voiceover.

The [agent instructions](code-video/SKILL.md) guide the creative decisions. The [sample plan](code-video/examples/wheel.json) and [scene](code-video/examples/wheel.py) show how the renderer turns spoken beats and drawing code into a video. The first setup downloads the selected dependencies and voice model.

[Apache License 2.0](LICENSE)
