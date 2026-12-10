# -*- coding: utf-8 -*-
"""Shot list for the real animation, cut to the exact narration (Whisper transcript).

Each shot: id, scene, characters for the keyframe collage, keyframe prompt (Qwen edit),
motion prompt (Wan 2.2 I2V). render.py makes keyframes/<id>.png and clips/<id>.mp4.
Shots with kind="canva" come from the Canva clip clips/S1_test.mp4.
"""

KF = ("Convert Image 1 into one wide cinematic 16:9 illustration in the exact drawing style of Image 2 "
      "(dark horror comic, clean ink outlines, painted shading, midnight blue and black palette, deep red accents). "
      "Scene: {scene} Keep every person's face, hairstyle and clothes exactly as in Image 1. "
      "No text, no letters, no name banners, no frames or panels.")
KF_EMPTY = ("Replace Image 1 with one wide cinematic 16:9 illustration in the exact drawing style of Image 2 "
            "(dark horror comic, clean ink outlines, painted shading, midnight blue and black palette, deep red accents). "
            "Scene: {scene} No people unless described. No text, no letters, no frames or panels.")

ALL = ["gabriela", "hristo", "pamela", "gabriela2", "hristiyana", "miroslav", "preslava", "filip", "dimitar", "lacho"]
GROUP = ("ten young friends: a girl with curly caramel hair pinned up, a guy in a backwards black cap and black hoodie, "
         "a platinum blonde girl, a girl with long burgundy-red hair in a black fishnet top, a girl with long dark brown hair in a LIGHT GREY hoodie, "
         "a bearded guy with short curly hair in a black puffer jacket, a girl with long dark wavy hair, a boy with thick brown curls in a black hoodie, "
         "a guy with a short fade and goatee in a black t-shirt, and a guy with side-swept hair and stubble")

SHOTS = [
    # ---------- cold open
    dict(id="c01", scene=0, chars=[],
         kf="A rainy night outside an old grey Bulgarian apartment block; one window on the third floor glows cold TV-blue; wet street, a lone street lamp, fog.",
         motion="rain falls, the blue window flickers, camera slowly pushes in toward the glowing window"),
    # ---------- scene 1 (Canva clip covers the living room; these add the tape footage)
    dict(id="s1_tv", scene=1, chars=[],
         kf="Close-up of an old boxy CRT television in a dark living room; on the screen grainy distorted old footage of a foggy forest path and a single candle, rolling VHS tracking lines.",
         motion="the distorted footage on the TV screen flickers, tears and rolls, static lines crawl over it, camera slowly pushes in"),
    dict(id="s1_red", scene=1, chars=[],
         kf="Extreme close-up of an old CRT television screen in a dark room glowing deep blood red, empty, with faint static lines.",
         motion="the red screen pulses slowly and flickers with static, red light throbs on the dark cabinet"),
    # ---------- scene 2: morning
    dict(id="s2_cafe", scene=2, chars=ALL,
         kf=f"The next morning: {GROUP} sit together at a long wooden table in a small cafe with fogged windows and cold grey-blue morning light, coffee cups in front of them, tired, talking quietly and nervously.",
         motion="the friends sip coffee and talk quietly, small head turns and gestures, steam rises from the cups, camera slowly dollies in"),
    dict(id="s2_phones", scene=2, chars=[],
         kf="Close-up across a wooden cafe table: several smartphones lying among coffee cups, all their screens lit up glowing red at the same time.",
         motion="all the phones vibrate on the table and their red screens glow brighter, camera slides slowly along the table"),
    dict(id="s2_read", scene=2, chars=["gabriela", "hristo", "filip", "dimitar", "hristiyana"],
         kf="In the cafe, these five friends each hold a phone glowing red in their hands and stare at the screens in shock; the girl in the grey hoodie covers her mouth.",
         motion="the friends stare at their glowing phones, their faces turn pale and serious, they slowly look up at each other"),
    # ---------- scene 3: exorcist
    dict(id="s3_door", scene=3, chars=ALL,
         kf=f"{GROUP} step cautiously through a heavy old wooden door into a dark stone room lit by many tall candles on iron stands.",
         motion="the friends walk slowly into the candlelit room looking around, candle flames flicker, camera pushes in"),
    dict(id="s3_exo", scene=3, chars=["exorcist"],
         kf="Low-angle shot: the old exorcist with long grey hair and grey beard in a black cassock stands among tall candles and raises a large ornate golden cross.",
         motion="the exorcist slowly raises the golden cross and stares down, candle flames flicker, camera tilts up slowly"),
    dict(id="s3_talk", scene=3, chars=["exorcist"],
         kf="Close-up of the old exorcist's stern face with long grey hair and grey beard, lit by warm candlelight from one side, a gold cross on his chest.",
         motion="the exorcist speaks gravely, his lips moving slowly, his eyes narrow, natural blinking, candlelight flickers on his face"),
    dict(id="s3_items", scene=3, chars=[],
         kf="Top-down view of an old wooden table under candlelight with four ritual objects in a row: a dry shed snake skin, a pale old dog skull, a small closed wooden box sealed with dark red wax, and a glass jar of dark grave earth. Nothing graphic.",
         motion="candlelight moves over the four objects, smoke drifts across the table, camera slides slowly along the row"),
    dict(id="s3_listen", scene=3, chars=["filip", "dimitar", "preslava", "hristiyana", "miroslav"],
         kf="Over the shoulder of the old exorcist in black: these five friends listen carefully in candlelight, uneasy; the boy with thick curls and the man with the short fade exchange a wary look.",
         motion="the friends listen in silence and exchange wary glances, candle flames flicker on their faces"),
    dict(id="s3_back", scene=3, chars=ALL,
         kf=f"Wide shot from behind: {GROUP} walk along a forest road at dusk carrying a dark burlap bag, heading back, fog between the trees.",
         motion="the friends walk away along the road, the bag swings, fog drifts, camera tracks slowly behind them"),
    # ---------- scene 4: fortune teller
    dict(id="s4_path", scene=4, chars=ALL,
         kf=f"{GROUP} walk in a line along a narrow forest path in heavy fog at night with flashlights.",
         motion="the friends walk forward through the fog, flashlight beams sweep the trees, camera tracks with them"),
    dict(id="s4_witch", scene=4, chars=[],
         kf="An old fortune teller woman with silver hair under a dark burgundy headscarf and a layered black shawl holds a small brass lantern on a foggy forest path at night, her worried eyes looking at the viewer.",
         motion="the old woman raises the lantern, her face becomes worried and she speaks a warning, lips moving, fog drifts"),
    dict(id="s4_turn", scene=4, chars=["hristo", "miroslav", "pamela", "lacho", "gabriela2"],
         kf="On the foggy forest path at night these five friends exchange suspicious looks under lantern light, then glance deeper into the dark forest.",
         motion="the friends look at each other with suspicion, then turn and walk away deeper into the dark forest"),
    # ---------- scene 5: cursed book
    dict(id="s5_book", scene=5, chars=["hristiyana"],
         kf="The young woman with long dark brown hair in the light grey hoodie kneels among twisted tree roots in a dark foggy forest at night and opens an old dusty leather book whose pages glow with faint red symbols.",
         motion="she slowly opens the book, dust lifts from the pages, the red symbols begin to glow, wind moves her hair"),
    dict(id="s5_temple", scene=5, chars=ALL,
         kf=f"Seen from behind, {GROUP} stand at the edge of the dark forest looking at a huge abandoned stone temple with broken columns rising out of the fog under the moon.",
         motion="fog rolls slowly around the temple, the friends stand still, camera cranes up slowly to reveal the temple"),
    # ---------- scene 6: temple
    dict(id="s6_inside", scene=6, chars=ALL,
         kf=f"Inside an ancient abandoned temple: broken stone columns, cobwebs, dust in moonlight shafts, old candles; {GROUP} discover an open chest of tarnished gold coins and chalices glinting in candlelight, amazed.",
         motion="the friends step closer to the treasure in amazement, gold glints, dust floats in the moonlight, camera dollies in"),
    dict(id="s6_book2", scene=6, chars=["dimitar", "hristiyana"],
         kf="In the candlelit abandoned temple, the man with the short fade and goatee opens a second ancient book on a stone altar next to the young woman in the light grey hoodie; the pages show strange diagrams.",
         motion="he turns the heavy page, both lean closer reading, their faces show realisation, candlelight flickers"),
    # ---------- scene 7: the nun
    dict(id="s7_shadow", scene=7, chars=["nun"],
         kf="Low-angle view down the nave of the dark abandoned temple: the pale nun in a black habit stands at the far end between broken columns, half in shadow, candles guttering.",
         motion="a candle flickers, the nun slowly steps forward into the candlelight, shadows stretch across the columns"),
    dict(id="s7_nun", scene=7, chars=["nun"],
         kf="Close-up of the frightening nun: pale grey face, dark sunken eyes, wide unsettling grin, black habit with white band, gold cross necklace, lit by candlelight.",
         motion="the nun speaks slowly, her grin widening, eyes fixed on the viewer, candlelight flickers on her pale face"),
    dict(id="s7_looks1", scene=7, chars=["gabriela", "filip", "gabriela2"],
         kf="Close shot in the candlelit temple of these three friends looking at each other in fear and confusion.",
         motion="they slowly look at each other in fear, eyes moving, nobody speaks, natural blinking"),
    dict(id="s7_looks2", scene=7, chars=["miroslav", "pamela", "lacho"],
         kf="Close shot in the candlelit temple of these three friends, anxious and hesitant, avoiding each other's eyes.",
         motion="they glance at each other with suspicion and hesitation, one swallows nervously, candlelight flickers"),
    dict(id="s7_wide", scene=7, chars=ALL,
         kf=f"Wide shot inside the dark temple: {GROUP} stand frozen in a semicircle, the pale nun in a black habit in the shadows behind them.",
         motion="nobody moves, only candle flames flicker and dust drifts, camera pushes in very slowly"),
    # ---------- scene 8: the decision
    dict(id="s8_nod", scene=8, chars=["hristo", "hristiyana", "miroslav"],
         kf="In the candlelit temple these three friends look at each other with serious, decided faces.",
         motion="they exchange a long look and slowly nod together, determined, candlelight flickers"),
    dict(id="s8_chain", scene=8, chars=["nun"],
         kf="The pale nun in a black habit sits on an old wooden chair in the dark temple, wrapped with heavy iron chains around her and the chair, an old TV on a stone altar in front of her.",
         motion="the heavy chains tighten and clink around the chair, the nun stays still with an eerie stare, candles flicker"),
    dict(id="s8_vcr", scene=8, chars=[],
         kf="Close-up of a hand pushing an old black VHS cassette into an old VCR standing on a stone altar under a small CRT TV, candlelight.",
         motion="the hand pushes the cassette into the VCR, the slot closes and a small red light turns on"),
    dict(id="s8_face", scene=8, chars=["nun"],
         kf="Close-up of the pale nun's face lit only by the flickering cold blue light of a TV screen in front of her, darkness around.",
         motion="flickering TV light plays across her pale face, her eyes fixed on the screen, she does not blink"),
    dict(id="s8_friends", scene=8, chars=ALL,
         kf=f"{GROUP} stand in the darkness of the temple watching something off-screen, their tense faces lit blue by a TV glow.",
         motion="the friends watch tensely, the blue TV light flickers on their faces, camera pans slowly across them"),
    dict(id="s8_end", scene=8, chars=["nun"],
         kf="Wide final shot of the dark abandoned temple: a chained figure in a black habit on a chair before a glowing TV on the altar, candles around, deep darkness.",
         motion="the camera slowly pulls back, the candles go out one by one, only the TV glow remains"),
]
