# -*- coding: utf-8 -*-
"""Single source of truth for "7 ДНИ": characters, voiceover timing, shot list.

build.py turns this into STORYBOARD.md, shots.json, the narration track laid
out at film timing (out/vo_timeline.wav) and a timing animatic (out/animatic.mp4).
"""

FILM_TITLE = "7 ДНИ"
FPS = 24
RES = (1920, 1080)

# ---------------------------------------------------------------- style
STYLE = (
    "Dark horror comic 2D animation, hand-drawn cinematic illustration, strong clean ink "
    "outlines, detailed painted backgrounds, expressive realistic faces, midnight blue and "
    "black palette with deep burgundy and blood-red accents, warm orange candlelight, "
    "atmospheric fog, film grain, 16:9, 24fps, smooth character animation, natural blinking. "
    "Match the attached character reference sheet exactly. NOT 3D, NOT photorealistic, NOT "
    "cute or childish, no extra people, no text unless specified."
)
NEGATIVE = (
    "3d render, photorealistic, anime chibi, cartoonish, bright colors, extra characters, "
    "duplicate faces, changed hairstyle, changed clothing, gore, blood splatter, deformed hands, "
    "misspelled text, latin letters in Bulgarian text"
)

# ---------------------------------------------------------------- characters
# key: (name on sheet, crop file, locked visual description)
CHARACTERS = {
    "gabriela":   ("Габриела", "gabriela.png",
                   "young woman, warm tan skin, voluminous caramel-brown curly hair pinned up in a loose updo "
                   "with curls framing her face, small hoop earrings, thin gold necklace, black spaghetti-strap "
                   "top, defined brows, mauve lips"),
    "hristo":     ("Христо", "hristo.png",
                   "young man, black baseball cap worn BACKWARDS, short dark hair, thin mustache and small chin "
                   "goatee, black hoodie with drawstrings, intense heavy brows"),
    "pamela":     ("Памела", "pamela.png",
                   "young woman, very long wavy platinum-blonde hair with honey roots, centre part, tan skin, "
                   "black tank top, glossy lips"),
    "gabriela2":  ("Габриела №2", "gabriela2.png",
                   "young woman, very long straight dark hair with deep burgundy-red highlights, centre part, "
                   "black fishnet mesh top over black, sharp eye make-up, red lips"),
    "hristiyana": ("Християна", "hristiyana.png",
                   "young woman, long wavy dark-brown hair, soft oval face, big brown eyes, LIGHT GREY hoodie "
                   "(the only grey hoodie in the group), natural pink lips"),
    "miroslav":   ("Мирослав", "miroslav.png",
                   "young man, short dark curly hair with faded sides, full dark trimmed beard, black quilted "
                   "puffer jacket with zip and raised collar"),
    "preslava":   ("Преслава", "preslava.png",
                   "young woman, long wavy dark-brown/black hair falling over one shoulder, black strappy top, "
                   "small earrings, warm skin, full lips"),
    "filip":      ("Филип", "filip.png",
                   "youngest-looking young man, THICK VOLUMINOUS CURLY brown hair on top, clean-shaven boyish "
                   "face, black hoodie"),
    "dimitar":    ("Димитър", "dimitar.png",
                   "young man, SHORT dark hair with skin fade (no curls), thin mustache and light goatee, black "
                   "crew-neck t-shirt"),
    "lacho":      ("Лъчо", "lacho.png",
                   "young man, short dark hair swept to the side with fade, light stubble beard, black t-shirt, "
                   "slightly narrowed serious eyes"),
    "exorcist":   ("Екзорсист", "exorcist.png",
                   "older man, long wavy grey hair, full grey-white beard, deep-set stern eyes, black cassock "
                   "robe, gold chain with cross pendant, holds a large ornate golden cross"),
    "nun":        ("Монахиня", "nun.png",
                   "nun with pale grey-white skin, dark sunken shadowed eyes, wide unsettling grin, black habit "
                   "with white coif band, gold cross necklace; the most frightening figure in the film"),
}
FRIENDS = ["gabriela", "hristo", "pamela", "gabriela2", "hristiyana",
           "miroslav", "preslava", "filip", "dimitar", "lacho"]

# NOT on the reference sheet but required by the story (scene 4). Design to be approved.
FORTUNE_TELLER = ("Гледачката",
                  "elderly woman, weathered olive face, silver-grey hair under a dark burgundy headscarf, "
                  "layered black shawl with faded embroidery, many thin bracelets, holds a small brass lantern, "
                  "kind but frightened eyes")

# ---------------------------------------------------------------- voiceover
# Phrase blocks of assets/voiceover.mp3 (seconds), found by pause detection.
# The words are NOT altered or cut: blocks are only spaced apart on the timeline.
VO_BLOCKS = [
    (0.00, 3.94), (4.36, 8.60), (9.05, 12.55), (12.99, 16.78), (17.41, 20.03),
    (20.41, 27.55), (27.92, 32.30), (32.64, 36.61), (36.99, 38.51), (38.98, 40.49),
    (40.81, 47.43), (47.79, 50.55), (50.87, 53.73), (54.25, 58.45), (58.80, 70.35),
    (70.77, 73.54), (73.91, 75.75), (76.13, 87.55), (87.87, 89.87), (90.39, 91.24),
    (91.59, 96.68), (97.12, 98.27), (98.65, 103.29), (103.59, 105.01), (105.35, 112.90),
    (113.20, 115.95),
]
LEAD_IN = 16.0          # cold open (10s) + title (6s) before narration starts
# extra silence inserted AFTER block n (1-based) -> seconds
GAPS = {6: 6.0, 10: 4.0, 14: 5.0, 17: 4.0, 19: 5.0, 22: 3.0, 23: 8.0, 24: 2.0}
FINAL_HOLD = 12.0       # suspense after the last line
END_CARD = 8.0

# Which VO blocks belong to which scene (provisional until the script text is confirmed)
SCENE_BLOCKS = {1: (1, 6), 2: (7, 10), 3: (11, 14), 4: (15, 17),
                5: (18, 19), 6: (20, 22), 7: (23, 24), 8: (25, 26)}

SCENES = {
    0: ("COLD OPEN + TITLE", "Night exterior, VHS static"),
    1: ("НОЩТА НА ФИЛМА", "Living room, night"),
    2: ("НА СЛЕДВАЩАТА СУТРИН", "Café, morning"),
    3: ("ЕКЗОРСИСТЪТ", "Dark candlelit room"),
    4: ("ГЛЕДАЧКАТА", "Forest path, fog"),
    5: ("ПРОКЪЛНАТАТА КНИГА", "Deep forest"),
    6: ("ИЗОСТАВЕНИЯТ ХРАМ", "Abandoned temple"),
    7: ("МОНАХИНЯТА", "Abandoned temple, nave"),
    8: ("РЕШЕНИЕТО", "Abandoned temple, altar"),
    9: ("END CARD", "Black"),
}

ALL = FRIENDS
# Shots: (scene, weight, camera, action, characters, sfx)
# Within a scene, durations are split in proportion to weight.
SHOTS = [
    # ---- cold open / title (fixed 0-16s)
    (0, 1, "Wide, slow push-in, VHS tracking glitches",
     "Rainy night, old Bulgarian apartment block; one window glows TV-blue. Static flickers over the image.",
     [], "rain, distant thunder, low drone, VHS hiss"),
    (0, 1, "Slow push-in to an old shelf",
     "Inside the dark flat: dust drifts in a blue beam over a shelf of old objects. Hold, then the image tears into static.",
     [], "static swell, cut to silence"),
    (0, 1, "Static title card",
     "Title «7 ДНИ» in a torn blood-red brushstroke, Cyrillic, white distressed lettering, flickers through VHS static and settles.",
     [], "bass hit, tape warble"),
    # ---- scene 1
    (1, 1.2, "Wide establishing, slow dolly-in",
     "Living room at night. All ten friends sprawled on sofa, armchair and floor cushions around an old TV: snacks, blankets, laughter.",
     ALL, "room tone, laughter, light piano"),
    (1, 1, "Medium, gentle handheld",
     "Габриела, Памела and Преслава scroll a streaming menu on a phone and laptop, arguing playfully over what to watch.",
     ["gabriela", "pamela", "preslava"], "chatter, UI clicks"),
    (1, 1, "Medium two-shot over the coffee table",
     "Христо points the remote at the TV; Мирослав shakes his head; Лъчо shrugs and leans back.",
     ["hristo", "miroslav", "lacho"], "remote clicks"),
    (1, 1.2, "Locked wide, time-lapse",
     "Wall clock hands sweep two hours. The group slumps: Филип yawns, Димитър stares at his phone, Габриела №2 rolls her eyes, Християна hugs her knees in her grey hoodie.",
     ["filip", "dimitar", "gabriela2", "hristiyana"], "clock ticking sped up, sighs"),
    (1, 1, "Close-up, rack focus",
     "A hand pulls a dusty, unlabelled black VHS cassette from under an old cabinet; dust falls in the TV glow. Friends lean in, curious.",
     ["hristo", "filip", "hristiyana"], "scrape, dust puff, music drops"),
    (1, 0.8, "Extreme close-up",
     "Hands push the cassette into an old VCR. Mechanism swallows it, red LED blinks on.",
     [], "VHS insertion clunk, motor whirr"),
    (1, 0.9, "Wide, lights die",
     "The lamp flickers out. Only the TV lights the room; ten faces glow blue in the dark.",
     ALL, "static burst, silence"),
    (1, 1.2, "Slow push-in on TV screen",
     "Old distorted footage: tracking lines, a blurred forest, a flickering candle, a church window, frames tearing.",
     [], "warped tape audio, whispers"),
    (1, 0.9, "Extreme close-up on screen",
     "Footage ends. Red burned-in countdown appears: «7 ДНИ».",
     [], "low boom, then silence"),
    (1, 1.4, "Slow lateral pan across faces (shock hold)",
     "Wide eyes, frozen breath: all ten friends stare at the screen, TV light pulsing on them.",
     ALL, "heartbeat drone"),
    # ---- scene 2
    (2, 1, "Wide establishing, morning",
     "Cold blue-grey morning, small café with fogged windows. The group at a long table.",
     ALL, "street ambience, espresso machine"),
    (2, 1.2, "Over-the-shoulder, Мирослав to Памела",
     "Coffee cups, tired faces, quiet nervous talk; Памела laughs it off, Мирослав isn't convinced.",
     ["miroslav", "pamela", "gabriela", "lacho"], "cups, murmurs"),
    (2, 0.9, "Extreme close-up, phones on the table",
     "Ten phones vibrate and light up at once. Notification: «ОСТАВАТ ВИ 6 ДНИ.»",
     [], "ten notification chimes overlapping"),
    (2, 1, "Quick cut montage",
     "Same message on phones in the hands of Габриела, Христо, Филип and Димитър.",
     ["gabriela", "hristo", "filip", "dimitar"], "chimes, music sting"),
    (2, 1.4, "Medium wide, slow push-in",
     "Smiles disappear. Християна covers her mouth, Лъчо stands up; the group agrees to look for help, grabbing jackets.",
     ALL, "chairs scrape, door bell"),
    # ---- scene 3
    (3, 1, "Tracking from behind",
     "Dark corridor; a heavy wooden door creaks open onto a candlelit room. The friends step in.",
     ALL, "door creak, floorboards"),
    (3, 1, "Low angle, slow tilt up",
     "Екзорсист turns from the candles and raises the large golden cross.",
     ["exorcist"], "candle flutter, low choir"),
    (3, 1.2, "Close-up, slow push-in",
     "Екзорсист speaks gravely, candlelight on the grey beard and deep eyes.",
     ["exorcist"], "whispers under VO"),
    (3, 1.6, "Insert montage on old table and parchment",
     "Four ritual ingredients, labelled by hand in Bulgarian: «Змийска кожа» (shed snakeskin), «Череп на куче» (clean old dog skull), «Пръст на жив човек» (a small wax-sealed wooden box – never shown open), «Пръст от скорошен гроб» (glass jar of dark earth).",
     [], "each item: soft bass pulse"),
    (3, 1, "Over-the-shoulder from Екзорсист",
     "The friends listen carefully; Филип and Димитър exchange a look.",
     ["exorcist", "filip", "dimitar", "hristiyana", "preslava"], "silence, candle"),
    (3, 1.2, "Montage, night (gap, no VO)",
     "Flashlights: a cemetery gate, a jar being closed, a cloth bag pulled tight. Nothing graphic shown.",
     ["hristo", "miroslav", "gabriela2"], "footsteps, gate creak, owl"),
    (3, 0.9, "Wide, dusk",
     "With the bag of objects, the group heads back toward the exorcist along a forest road.",
     ALL, "wind, footsteps"),
    # ---- scene 4
    (4, 1.1, "Tracking from behind, slow",
     "Forest path in heavy fog, flashlight beams. The ten walk in a loose line.",
     ALL, "forest ambience, wind, footsteps"),
    (4, 0.9, "Medium, figure emerges",
     "A lantern glows; Гледачката steps out of the fog onto the path.",
     ["fortune_teller"], "lantern creak, music stops"),
    (4, 1, "Close-up",
     "She studies their faces and her expression darkens with concern.",
     ["fortune_teller"], "low drone"),
    (4, 1.3, "Over-the-shoulder from the friends",
     "She warns them that the exorcist has bad intentions. Преслава and Габриела №2 react.",
     ["fortune_teller", "preslava", "gabriela2"], "whisper layer"),
    (4, 1, "Medium, circling camera",
     "Suspicious looks pass around the group; Христо glances back down the path; Мирослав shakes his head.",
     ["hristo", "miroslav", "pamela", "lacho"], "heartbeat"),
    (4, 1, "Wide, crane up",
     "They turn away from the road back and walk deeper into the forest.",
     ALL, "wind rises"),
    # ---- scene 5
    (5, 1, "Slow pan through deep forest",
     "Twisted roots, fog, moonlight; the group moves deeper.",
     ALL, "wind, branches creak"),
    (5, 0.9, "Flashlight reveal",
     "An old dusty book lies among the roots.",
     [], "music sting"),
    (5, 1, "Medium close-up",
     "Християна kneels and opens it; dust lifts off the cover.",
     ["hristiyana"], "page creak"),
    (5, 1.1, "Extreme close-up of pages",
     "Strange symbols and unknown writing pulse with faint red light; wind flips the pages.",
     [], "whispers, wind gust"),
    (5, 1, "Medium, uneasy faces",
     "The friends exchange worried looks; Християна holds the book to her chest and they move on.",
     ["hristiyana", "filip", "pamela", "dimitar"], "low drone"),
    (5, 1.2, "Crane up through trees",
     "A silhouette of an abandoned temple appears through the fog.",
     ALL, "choir swell, wind"),
    # ---- scene 6
    (6, 1.2, "Wide interior, slow dolly",
     "Ancient temple: broken stone columns, cobwebs, dust in moonlight shafts, old candles. The friends enter.",
     ALL, "echoing footsteps, dripping"),
    (6, 1, "Medium, candlelight glint",
     "Behind a broken altar rail: a chest of tarnished gold, chalices and coins. Faces lit with amazement.",
     ["pamela", "gabriela", "hristo", "lacho"], "metallic shimmer"),
    (6, 1, "Medium close-up",
     "A second old book on the altar; Димитър opens it beside Християна.",
     ["dimitar", "hristiyana"], "heavy page turn"),
    (6, 1.1, "Extreme close-up of pages, then faces",
     "The pages show how to lift the curse of the first book. Realisation spreads across their faces.",
     ["hristiyana", "dimitar", "filip", "preslava"], "music lifts, then cuts"),
    # ---- scene 7
    (7, 0.8, "Wide, slow push",
     "A candle gutters; a shadow slides across a column. A figure stands at the end of the nave.",
     [], "candle flicker, echo"),
    (7, 1, "Low angle, slow tilt",
     "Монахиня steps into the candlelight: pale face, dark eyes, wide grin.",
     ["nun"], "deep drone, whisper"),
    (7, 1.2, "Close-up, very slow push-in",
     "Монахиня speaks: to lift the other curse, one person must die.",
     ["nun"], "silence except VO"),
    (7, 1.6, "Sequence of close-ups (long silence, no VO)",
     "Fear – Габриела; confusion – Филип; suspicion – Габриела №2; anxiety – Мирослав; hesitation – Памела; Лъчо swallows.",
     ["gabriela", "filip", "gabriela2", "miroslav", "pamela", "lacho"], "only candle crackle"),
    (7, 1, "Wide, frozen tableau",
     "Ten friends in a semicircle, nobody moves; the nun in the background shadows.",
     ALL + ["nun"], "silence"),
    # ---- scene 8
    (8, 1, "Medium, eyes meet",
     "Христо, Християна and Мирослав exchange a decisive look and a slow nod.",
     ["hristo", "hristiyana", "miroslav"], "single piano note"),
    (8, 1.1, "Close-up on hands",
     "They set the old VCR and a small CRT TV on the stone altar; the cursed cassette in a hand.",
     [], "cable, plastic click"),
    (8, 1.1, "Wide, low angle",
     "Монахиня sits on a wooden chair, secured with heavy chains, facing the TV. Friends watch from the shadows.",
     ["nun"] + ALL, "chain clink, drone"),
    (8, 0.8, "Extreme close-up",
     "The cassette slides into the VCR; red LED.",
     [], "VHS clunk"),
    (8, 1.3, "Close-up, flicker lighting",
     "The TV turns on; static light flickers across the nun's pale face, her eyes fixed on the screen.",
     ["nun"], "static, warped tape audio"),
    (8, 1.2, "Slow pan across friends' faces",
     "Tense, serious faces lit blue by the screen, waiting.",
     ALL, "heartbeat"),
    (8, 1.6, "Slow pull-back (final hold)",
     "The camera retreats through the dark temple: TV glow, chained silhouette, candles go out one by one. Cut to black.",
     ["nun"], "music swells, cuts to silence"),
    (9, 1, "End card",
     "«7 ДНИ» red brushstroke on black, static fades out.",
     [], "single low boom"),
]
