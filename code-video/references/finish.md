# 03 / Voice, sound and final review

## Direct a performance

Choose language, dialect, vocal character and distance from the listener based on the audience. Start with a short audition containing the hardest name, number, abbreviation and emotional turn. Listen at normal speed. Reject a voice that mispronounces the core subject or sounds wrong for the setting. A local synthetic narrator is appropriate for many explainers. Use authorized recordings where a real person's testimony matters. Do not impersonate speakers or present synthetic testimony as a recording.

| Intent | Delivery experiment | Editing decision |
|---|---|---|
| Friendly tutorial | Conversational, 125–150 English words/minute | Pause after commands until the interface responds |
| Fast discovery | Curious, 145–165 | Slow down before the surprising number |
| Documentary | Measured, 115–145 | Leave room for location sound and source quotes |
| Reflective story | Intimate, 95–125 | Let the consequence play in silence |
| Complex instructions | Deliberate, one verb per step | Repeat the exact label the viewer needs to find |

These are audition ranges. Measure generated speech. Other languages have different rhythms. With 45 seconds at 135 words/minute and 5 seconds reserved for silence, plan 90 words. Cut clauses if speech runs over. For exact runtime, retime holds first. A small tempo adjustment with FFmpeg atempo can rescue a near miss. Recheck subtitles and any action cues afterward.

### Make the read sound like someone talking

Direct the narrator toward one person. For this film, imagine sitting beside a friend who has just noticed something odd on a screen. Invite them to guess, give them time to look, then quietly share the discovery. Avoid putting a smile or a dramatic emphasis on every line.

| Beat | Intention | Performance check |
|---|---|---|
| “That wheel’s spinning backwards, right?” | Ask for the viewer’s guess | The question sounds curious. There is room to answer |
| “Look again.” | Invite a closer look | A short reset leads into the demonstration |
| “Keep your eye on that red dot.” | Guide attention | Let the viewer find the dot before it moves |
| “Forty degrees clockwise” | Explain the observation | Forty and forty-five sound distinct. The unit belongs to the number |
| “But take the dot away…” | Leave a thought unfinished | The next clause picks up the thought without a second introduction |
| “Your eyes just switched spokes.” | Resolve the puzzle | The last word is clear and has space to land |

**Audition with context.** Render the opening, the hardest technical line and the ending in two voices. Compare at matched loudness. Listen for stressed filler words, unnatural pauses inside a phrase, repeated pitch contours, cut-off syllables and sudden changes in distance or vocal color. Choose the voice that makes the thought easiest to follow. If both stumble on the same line, rewrite it.

**Edit the breath.** Leave connected thoughts together in one take when possible. A visual cut does not require a new sentence. Audition two adjacent takes together. Count the silence already in both recordings before adding lead and tail. Keep a longer hold for an action the viewer must complete and a shorter one inside a sentence. Preserve natural breaths. Avoid extending every full stop by the same interval.

**Listen after encoding.** Check the first syllable, the fastest explanation and the last consonant on the actual MP4. Keep a less processed take whenever compression or noise reduction makes breaths pump or consonants brittle. Loudness checks cannot establish naturalness. When listening is unavailable, state that limitation and provide an audio preview.

### Text to WAV

1. Preserve a display script. In a separate synthesis copy expand symbols and context-sensitive abbreviations. “3.5 kg” becomes “three point five kilograms.” Spell initials only when pronounced separately. Record overrides in a pronunciation list. Try commas, full stops and shorter clauses before changing the engine.
2. Render a sentence or coherent phrase per file. Splitting every word destroys prosody. Compare variants, cache accepted WAVs and record voice ID, configuration and model checksum. Automatically generated takes can vary on rerun.
3. Leave 60–120 ms of lead, 120–250 ms between related thoughts and 350–700 ms at major turns as initial settings. Inspect existing silence before adding pauses. Never clip initial consonants or final breaths. Use short fades at clicks.
4. Mark the actual onset of the keyword that causes each visual change. Audition or inspect a waveform. Place the visual cue a few frames before the word when orientation is needed. Keep the completed change visible afterward. For exact mouth or word timing use verified forced alignment and correct it by ear. Sentence duration alone cannot determine a word boundary.
5. If the language changes, choose a matching local model, review its terms and supported speakers, test the font and rebuild the timeline. Preserve the meaning, units and local reading convention. Do not feed another language through an English-only voice.

### Sound design and mix

Start with clean dialogue alone. Keep speech centered. Work in uncompressed WAV, preferably 48 kHz for video. Resampling a lower-rate voice does not restore high frequencies. Remove unwanted rumble only when present, de-ess harsh syllables selectively and compress gently if dynamics hide words. Listen again after each process.

Make a cue list with exact time, source, purpose and decay. One dry click at a switch, a trailing release and a brief gap can clarify the action better than music throughout. Pick a bed with space in the speech range. Try it 15–22 dB below the voice, automate around pauses and listen on a phone speaker. Check mono compatibility. Original synthesized effects avoid sourcing ambiguity. Save attribution for every external sound.

~~~bash
# Generate a short accent from a sine wave. Use at a motivated moment.
ffmpeg -f lavfi -i "sine=frequency=660:duration=0.16:sample_rate=48000" \
  -af "afade=t=in:d=0.006,afade=t=out:st=0.03:d=0.13" tick.wav

# Place it at 2.4 s on a mono voice track, leaving headroom for mastering.
ffmpeg -i voice.wav -i tick.wav -filter_complex \
  "[1:a]adelay=2400:all=1,volume=0.32[fx];[0:a][fx]amix=inputs=2:duration=first:normalize=0,volume=0.8[m]" \
  -map "[m]" -c:a pcm_f32le premix.wav
~~~

Master the complete mix together. The included web example targets −16 LUFS integrated and −2 dBTP before AAC. Check the decoded result for overs and intelligibility. This is a house choice. Follow an actual delivery contract when given. EBU R 128 broadcast guidance uses −23 LUFS. True peak is different from sample peak. Check short loud passages even if the program average passes.

## Caption and describe

Keep accurate captions including meaningful sounds and speaker changes. Break at natural phrases, keep names, numbers and units together, prefer one or two lines and test actual pixel width. For English try 32–40 characters per line with shorter lines for portrait. BBC guidance discusses 160–180 words per minute. Slow dense or unfamiliar material. Measure every cue and avoid flashes of text. Match speech onset and disappearance. Check accented characters and right-to-left text in the final player.

The example supplies SRT sidecars. Review automatic wraps by hand. Include a transcript with important visual information, and describe silent crucial actions in narration or a separate description track as needed. Keep a clean master. If a mobile audience needs open captions, style and position them per shot. Verify with platform controls visible.

~~~bash
# Requires the FFmpeg subtitles filter and libass. Run in the render folder.
ffmpeg -i video.mp4 -vf "subtitles=captions.srt:force_style='FontName=DejaVu Sans,FontSize=19,Outline=2,MarginV=25'" \
  -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a copy captioned.mp4
~~~

## Review in passes

1. **Story.** Watch muted at thumbnail size. Name the subject, change and result. If the meaning disappears, revise staging. Listen without picture. Check claims, names, numbers, units and emotion. Compare the last frame with the first promise.
2. **Continuity.** Inspect two frames before and after every cut, the fastest move, longest subtitle, brightest highlight and darkest shot. Look for missing assets, clipping, jumps, shimmer, accidental black frames, interpenetration, unreadable labels and color shifts.
3. **Timing.** Check beginning, midpoint and tail against both the script and the waveform. A constant offset suggests a start-time issue. Growing drift suggests a rate mismatch. Check captions after every retime. Test on headphones and a small mono speaker.
4. **Technical.** Decode from start to end. Verify dimensions, frame rate and count, aspect, duration, codec, pixel format, audio channels, rate, true peak and integrated loudness. Black and freeze detectors flag candidates. An intentional hold is valid. For nonstandard delivery adapt the checks to the contract.
5. **Release.** Open the actual packaged file. Verify caption pairing, transcript, rights ledger, credits and disclosures. Store the script, project code, dependency versions and accepted audio takes. Keep credentials, private assets, model weights, caches and virtual environments out of shared source archives.

~~~bash
ffprobe -v error -show_streams -show_format -of json video.mp4
ffmpeg -v error -xerror -i video.mp4 -f null -
ffmpeg -i video.mp4 -vf "blackdetect=d=0.25,freezedetect=d=2" -an -f null -
ffmpeg -i video.mp4 -af "loudnorm=print_format=json" -vn -f null -
~~~

Use a simple release rule. Block known factual, rights, decode, clipping, missing audio or unreadable text failures. Fix those first. For creative review score clarity, curiosity, payoff, voice, framing, pacing and accessibility from 0 to 2. Redesign any zero. Record what you actually reviewed and what needs a human ear or eye.
