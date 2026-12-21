# 06 / Research and rights

The linked references inform the workflow. Hook scores, story lengths, frame margins, motion timings, shot choices and web mix targets are editorial starting points. They are adjustable and carry no guarantee of retention or platform acceptance.

## Skill packaging and production

- [Agent Skills specification](https://agentskills.io/specification) defines metadata, folder structure and progressive loading. [Codex skills](https://developers.openai.com/codex/skills/) describes discovery in personal and project directories.
- [Brame, Effective Educational Videos](https://pmc.ncbi.nlm.nih.gov/articles/PMC5132380/) reviews signaling, segmenting, cognitive load and active learning. The prediction prompts and selective visual highlights apply these principles to explainers. Educational studies do not establish a universal hook formula.
- [Adobe shot lists](https://www.adobe.com/creativecloud/video/discover/shot-list.html) informs coverage planning. [Adobe J and L cuts](https://www.adobe.com/creativecloud/video/discover/j-cut-and-l-cut.html) explains how to offset sound from a picture edit.
- [Nashville Film Institute on camera movement](https://www.nfi.edu/camera-movements/) and [frame rates](https://www.nfi.edu/frame-rate/) provide cinematography vocabulary. [Nielsen Norman Group on animation](https://www.nngroup.com/articles/animation-duration/) discusses timing and easing in interfaces.
- [Xiph video fundamentals](https://www.xiph.org/video/vid1.shtml) covers sampling, time, color and pixel formats. The [wagon-wheel overview](https://en.wikipedia.org/wiki/Wagon-wheel_effect) offers background on the example. Its eight-spoke numerical case can be checked directly by reducing the rotation modulo 45°.

## Tool documentation

- [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx) supplies the default inference API. The installer uses the [v1.1 release assets](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1) for the v1.0 model and voices. Consult the [model card](https://huggingface.co/hexgrad/Kokoro-82M) for model details and terms. The two wheel narrations use the bundled af_bella and am_michael voice presets.
- [Piper Python API on GitHub](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/API_PYTHON.md) describes PiperVoice, synthesis options and the piper_tts namespace. [LJ Speech model card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/ljspeech/medium/MODEL_CARD) identifies the voice and [LJ Speech](https://keithito.com/LJ-Speech-Dataset/) describes its public-domain training dataset. Compare the [Lessac model card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/lessac/medium/MODEL_CARD) for a different dataset license.
- [Pillow ImageDraw](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html) covers the drawing primitives, anchors and text bounds. [Manim quickstart](https://docs.manim.community/en/stable/tutorials/quickstart.html) covers scene construction and rendering. [Playwright screenshots](https://playwright.dev/python/docs/screenshots) covers deterministic image capture once the application is ready.
- [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) documents loudnorm, flite, trim, concat, xfade, subtitles and diagnostic filters. [FFmpeg formats](https://ffmpeg.org/ffmpeg-formats.html) documents image sequences, MP4 and faststart. Check local availability with ffmpeg -filters and ffmpeg -encoders.
- The Blender example was checked against Blender 4.3.2 using blender --help and a local background render. Consult the [Blender manual](https://docs.blender.org/manual/en/latest/) for the installed version when adapting it.

## Accessibility and audio

- [W3C accessible media](https://www.w3.org/WAI/media/av/) covers captions, description and transcripts. [Minimum contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [flash thresholds](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) inform visual review. A few spot checks cannot certify accessibility.
- [BBC subtitle guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/) discusses reading speed, timing and line breaking. Language, audience and distribution standards can require different choices.
- [EBU R 128](https://tech.ebu.ch/publications/r128) defines the cited broadcast loudness recommendation. Use a platform's own delivery agreement for other targets.

## Before distributing work

Check software licenses separately from voice weights, datasets, fonts, photos, footage, music, recordings and likeness permissions. Public availability alone does not grant reuse. A dataset license alone does not settle model or output rights. Record exact versions, attribution, modifications and commercial restrictions. The setup script downloads dependencies and a voice separately. The skill archive contains no model weights or third-party executables. Review the applicable terms before redistribution. Offer original procedural assets or a different cleared voice if a license is unclear.

The example code and text can be adapted to new productions. Keep a record of substantive synthetic reconstructions and follow the relevant disclosure rules. Never invent quotes, customer results, news footage or source citations to fill gaps.
