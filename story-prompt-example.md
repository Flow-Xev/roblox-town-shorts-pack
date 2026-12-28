You are going to make an "In this world" Roblox story Short video for me, following the attached skill files (in-this-world SKILL.md + STYLE_BIBLE.md, roblox-in-this-town SKILL.md, youtube-shorts SKILL.md).

Constraints:
- No Roblox Studio, no PC. The video is built in Blender (Python) on a Linux machine: 4 CPUs, no GPU, ffmpeg + numpy available, Blender to be installed (Ubuntu 24.04, apt blender).
- Vertical 9:16, about 60-90 seconds (shorter than the skill's 2 min example, because CPU rendering).
- English narration, kid/teen narrator style, ~3.6-4.4 words/sec. TTS will be generated separately; give me voice/story.txt with beat markers and shots.tsv timing.
- Hero: a blocky Roblox-style kid, blue hoodie, black hair.

Deliver as downloadable files (one zip if possible, else separate files):
1. STORY.md - the rule, three rules of the world, cast with monsters, twist.
2. voice/story.txt - narration 250-350 words with [HOOK] [YOU SEE] [BUT] [TURN] [ESCALATION] [TWIST] [PAYOFF] [END] markers. First line starts "In this world,".
3. shots/ - one Blender Python script per shot (or one build script with shot functions), using a lib/ you write (R6 bodies, faces, props, sets, light) based on the skill. Every shot shows its phrase literally.
4. render + assemble commands (blender -b -P ..., ffmpeg) and a README with exact steps to render on CPU at 720x1280, low samples, and assemble with captions.
5. Captions file (.srt or .ass) synced to the narration timing.

Pick the world rule yourself: concrete, visual, one impossible rule about everyone, with a twist that turns line 1 around. Make it original - do not copy "The Hunting Card" example.

Start with STORY.md + story.txt, show them to me, then continue with code in the same reply if possible.
