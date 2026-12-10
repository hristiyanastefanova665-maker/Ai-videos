# 7 ДНИ – production package (2D animated horror short)

| File | What it is |
|---|---|
| `out/animatic.mp4` | **Timing animatic**, 3:09, 1920x1080, 24 fps: every shot as a card, with your narration laid out at final film timing. This is a timing reference, not the final animation. |
| `SHOTLIST.md` | Narration timeline, 54 shots with timecodes, camera, action, cast and sound, plus one ready-to-use video prompt per shot |
| `shots.json` | The same data in machine-readable form, for batch generation and assembly |
| `shots.py` | The single source of truth. Edit it, then run `python3 build.py` |
| `assets/character-sheet.png`, `assets/chars/*.png` | Your reference sheet and one crop per character, to attach to each generation |
| `assets/voiceover.mp3` | Your narration, unchanged |

## 1. Character sheet analysis (character bible)

The style is a dark horror comic: hand-inked, painted rendering, midnight blue and black backgrounds, a red brushstroke name plate and warm candle accents. Each character's locked description is in `shots.py → CHARACTERS` and is repeated in every prompt.

| # | Name (as on sheet) | Must never change |
|---|---|---|
| 1 | Габриела | caramel curly hair **pinned up**, hoop earrings, gold necklace, black strappy top |
| 2 | Христо | **backwards black cap**, thin mustache + goatee, black hoodie |
| 3 | Памела | very long **platinum-blonde** wavy hair, black tank top |
| 4 | Габриела №2 | long straight dark hair with **burgundy-red** sheen, **black fishnet** top |
| 5 | Християна | long wavy dark-brown hair, **light grey hoodie** (the only one in grey) |
| 6 | Мирослав | short dark **curly** hair, **full beard**, black quilted puffer jacket |
| 7 | Преслава | long dark wavy hair over one shoulder, black strappy top |
| 8 | Филип | **thick voluminous curls**, clean-shaven, black hoodie |
| 9 | Димитър | **short fade, no curls**, thin mustache/goatee, black crew-neck tee |
| 10 | Лъчо | short side-swept hair, light stubble, black tee |
| 11 | Екзорсист | long grey hair, grey-white beard, black cassock, large golden cross |
| 12 | Монахиня | pale grey face, sunken dark eyes, wide grin, black habit, white coif, gold cross |

**Telling Филип and Димитър apart:** Филип has big curls and no facial hair, and wears a hoodie. Димитър has a short fade and a goatee, and wears a t-shirt. Both rules are written into every prompt.

To build the turnaround sheet (front, side, expressions and full body), generate it per character from its crop with this prompt: *"Character turnaround sheet of [locked description], front view, 3/4 view, side view, full body, plus 6 facial expressions (neutral, smile, bored, shock, fear, suspicion), dark horror comic style, plain dark-blue background, same face, hair and clothes as the reference image."*

## 2. Workflow to produce the final animated film

1. Approve the open points below.
2. Make the 12 turnaround sheets plus the fortune teller (one image generation each).
3. For each of the 54 shots in `SHOTLIST.md`, generate a keyframe image from the crops of everyone in the shot and the prompt. Then animate it image-to-video for 4–10 s.
4. Save the clips as `clips/S1.01.mp4` and so on. Trim each one to the duration in `shots.json`, concatenate them, and put `out/vo_timeline.wav` (built by `build.py`) under the picture. Then add the score and sound effects listed in each shot.
5. QC against the checklist in section 10 of your brief.

## 3. Open points (need your answer)

- **Exact narration text.** This environment couldn't transcribe the MP3, because the transcription services are blocked by the network settings. Scenes are mapped to narration blocks by pause timing, which makes the mapping provisional. Paste the Bulgarian script and the mapping can be locked line by line.
- **Length.** The narration is 1:56. To reach 3–4 minutes, the plan adds silence between narration blocks: a cold open, a held shock moment, the object-gathering montage, the long silence before the nun and a 12 s final hold. Nothing is cut or reworded. Runtime is 3:09.
- **Гледачката (fortune teller)** is in the story but not on the sheet. Her design in `shots.py → FORTUNE_TELLER` is a proposal that needs your approval, or a reference image from you.
- **Name spelling.** The sheet says **Лъчо** and **Християна**. The brief says *Лючо* and *Христиана*. The sheet spelling is used here; tell me if the brief is right instead.
- **Who does what.** The story doesn't say who finds or inserts the cassette, so those shots show hands only. Християна opens the first book, as in your brief. Димитър is shown opening the second book; change it in `shots.py` if that's wrong.
