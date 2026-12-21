# 01 / Direct a topic

A good brief gives the viewer one reason to stay. Start with the change you want in the viewer. “Explain bridges” could mean “a commuter can point to the part carrying tension” or “a child predicts which paper bridge holds more coins.” Each requires different evidence and a different camera.

## Find a film inside the topic

Write three sentences. Someone wants ____. The obstacle or puzzle is ____. By the end, the viewer can see or do ____. Then list the piece of evidence that would convince a skeptic. Build the sequence around that evidence. If factual research changes the conclusion, rewrite the opening.

For a broad topic choose one representative case with an honest scope. For personal stories preserve the speaker's point of view. For fictional work decide what the character wants and what choice will cost them something. For persuasion pick one verifiable benefit, one objection and a proportionate action.

### Audition openings

| Opening | First spoken line | What must already be visible | What pays it off |
|---|---|---|---|
| Paradox | “Why is this wheel turning backward?” | A moving wheel with a clear reference | Same view with a tracked spoke |
| Result first | “This mess becomes a searchable table in two steps.” | Actual messy input and finished result | Replay with a different row |
| Prediction | “Which paper bridge holds more coins?” | Equal spans, same paper, different folds | A fair recorded test or an explicitly modeled one |
| Human stakes | “At noon, the only road home disappeared.” | Verified place, date and a route on a map | What changed for the people affected |
| Sensory mystery | “Listen for the second echo.” | Pulse and a trace, with room for silence | Two path lengths explain the delay |
| Constraint | “Can three colors make a sunset?” | Three paint swatches or RGB values | Pull back to the finished scene |
| Silent action | No line | A tiny robot using its last charge to light a seedling | A new leaf interrupts the darkness |

Score each candidate 0–2 for immediate clarity at thumbnail size, relevance to this audience, visible evidence, curiosity and an achievable payoff. Reject misleading promises regardless of total. Tie-break on the opening that works with sound off. Do not fabricate scarcity, conflict, trials or precision. A slow opening can work if something changes and the viewer knows where to look.

### Build a sequence

- **15 seconds.** Show the result by second 2. Use seconds 2–10 for one action and its consequence. Spend the rest proving it or closing the loop. Around 25–32 spoken English words leaves space.
- **45 seconds.** Spend 0–3 on the puzzle, 3–10 on the minimum context, 10–27 showing a mechanism in two steps, 27–38 on a test or reversal, and 38–45 on a clear conclusion. Start near 85–100 words. Fit to recorded time.
- **Two to five minutes.** Open on an incident or outcome. State the question, then answer two to four smaller questions in causal order. At each boundary show what is now known and why the next test matters. Change scale or viewpoint when the question changes.
- **Long form.** Give each chapter a question, evidence, complication and local answer. Track unresolved promises in a list. Use chapter markers, short recaps and clean audio handles to make revision possible. Reuse a map, time axis or recurring object for orientation.
- **Story or atmosphere.** Let the audience observe desire, obstacle, attempt, consequence and choice. Establish one recurring image or sound. Change its meaning on the last appearance. Leave empty time after a consequential action.

These are planning estimates. A viewer must have time to read, notice a change and infer its meaning. Cut an idea before racing the narration. If the middle feels like “and then” three times in a row, replace a beat with a cause, an obstacle or a test.

## Route by what needs to be seen

| Scenario | Visual and renderer | Shot progression | Common failure to remove |
|---|---|---|---|
| Mechanism or science | Python cross-section or Blender cutaway | Whole object → isolate part → trace force or flow → restore whole | Unlabeled changes of scale |
| Mathematical proof | Manim or vector geometry | Pose conjecture → preserve shared shapes through transform → test boundary | Algebra jumping several steps |
| Data or finance | Python plots with source data | Highlight comparison → reveal baseline and time → show uncertainty | Truncated bar axes, missing denominators |
| History or geography | Dated map and licensed records | Establish place → trace one route → quote one source → show consequence | Modern borders presented as historical |
| Software tutorial | Scripted local browser or authorized recording | Show success → reproduce actions → verify saved state | Fake UI, private account data, tiny cursor |
| Product or craft | Blender studio or licensed macro footage | Silhouette → material detail → real use → result | Claiming simulated performance as measured |
| Service or business | Concrete customer journey and process diagram | Bottleneck → one change → observable outcome | Generic smiling stock imagery or fake metrics |
| News or documentary | Logged footage plus restrained labels | Verified event → context → competing explanation → what remains unknown | Reconstruction passed off as evidence |
| Character short | Pose-based 2D rig or 3D armature | Establish desire → failed attempt → reaction close-up → decisive pose | Floating feet and identical acting beats |
| Children or beginner learning | Large manipulable shapes, warm voice | Predict → pause → count or sort together → repeat with variation | Simultaneous instructions and distractions |
| Music or abstract loop | Procedural geometry or shader | Motif → controlled variation → return with matching velocity | Every parameter following raw amplitude |
| Interview or podcast | Speaker video, diagrams or typographic excerpts | Strong quote → identify speaker → relevant cutaway → return | Waveform carrying the whole explanation |
| Safety or health | Verified diagrams with qualified sources | Identify issue → low-risk action → limits and escalation | Universal advice from a single anecdote |
| Portrait social clip | Recompose in a tall canvas | Object high in frame → one vertical comparison → held payoff | Cropped labels and platform controls covering text |
| Immersive environment | Blender landscape and layered ambience | Establish scale → foreground reveal → sustained observation | Constant camera drift without a destination |

Combine methods when each has a job. For example, demonstrate a real button in a browser, cut to a diagram of the queue behind it, then return to the same screen showing completion. Keep cursor location, naming and colors consistent.

## Write for ears and eyes

Read every line at performance speed. Give the voice the reason or consequence and the image the physical detail. Describe decisive visual information in the narration for someone listening alone. Replace “as you can see here” with “the blue path arrives first.” Start each sentence with familiar information, end on the new noun, and land its visual cue on that noun. Use contractions when appropriate. Separate pronunciation text from display spelling. Delete greetings, generic teasers and repeated summaries unless the format needs them.

Choose the ending during scripting. A tutorial ends on a successful check. An explanation returns to the puzzle with the hidden variable exposed. An argument states what would change the conclusion. A story shows the consequence of a choice. A promotional piece can end on one specific next action. Hold it long enough to perform or read. A seamless loop should reach the start pose on the first frame of the next cycle.

## Production notes to save

~~~text
brief.md
Topic / intended viewer / change in understanding / language
Channel / dimensions / fps / runtime / access needs / budget
Three hooks and scores / choice / concrete proof / ending
Visual motif / palette roles / type / movement rule / voice direction
sources.csv
claim_or_asset,creator,url_or_path,date_checked,rights_or_basis,shot,qualification
shots.csv
id,goal,spoken_line,first_pose,key_action_and_cue,last_pose,cut,sound,source
~~~

### Worked edit decision

For the wheel, “Here is temporal aliasing” needs prior knowledge. “How fast is this wheel?” implies a speed measurement the film never makes. “That wheel’s spinning backwards, right? Look again.” matches the opening and invites a visible answer. Eight equally spaced spokes repeat every 45°. A 40° clockwise step has the same unmarked silhouette as a 5° counterclockwise step. Mark one spoke to break the symmetry. Remove the mark to restore it. Show the sequence again. This example illustrates one sampling condition, with no claim about every speed, camera or lighting setup.

The 30 fps file holds each sampled orientation for two output frames. The diagram stretches one sample interval over several seconds to explain it. A different story requires different staging. For a tutorial about recovering a deleted paragraph, open with the recovered paragraph, show the real version history in a disposable document, then verify the restored text remains after reopening. Preserve every meaningful click and omit the wheel's visual motif.
