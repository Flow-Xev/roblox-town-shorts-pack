# Hold On: render and assemble (Ubuntu 24.04, CPU only)

    sudo apt install blender ffmpeg xvfb libgl1-mesa-dri fonts-dejavu-core python3-numpy
    cd hold-on
    python3 tools/story_check.py                  # also rewrites voice/story.txt

## 1. Voice first (it is the clock)
Make your TTS from `voice/story.txt` (leave out the [MARKERS]), kid/teen voice, save as `voice/voice.wav`. Then ONE of:

    python3 tools/timing.py --voice voice/voice.wav   # best with: pip install --break-system-packages faster-whisper
    python3 tools/timing.py --words words.json        # word times from your TTS
    python3 tools/timing.py                           # estimate only, 71 s

Without faster-whisper, --voice only stretches the estimate, so captions will drift.

## 2. Check, then render
    export LIBGL_ALWAYS_SOFTWARE=1
    R="xvfb-run -a blender -b --factory-startup -noaudio -P render.py --"
    $R --stills --res 270x480 --samples 4 && python3 tools/shot_sheet.py stills   # out/shot_sheet.png
    $R --res 720x1280 --samples 8                 # full render; --step 2 halves the time (15 fps motion)
    $R --shots s12,s33                            # only some shots

Finished frames are skipped, so you can stop and rerun. After editing a shot, delete renders/<id>.
Speed measured here: about 10 s per 720x1280 frame on 1 core. On 4 cores I expect 3-5 s (not measured),
so roughly 2-3 hours for 2142 frames.
`--engine cycles` needs no xvfb, but is much slower and grainy.

## 3. Sound and assembly
    python3 tools/make_sound.py                   # synthesised music + effects (listen before posting)
    python3 tools/assemble.py                     # out/hold_on.mp4, 1080x1920, captions, -14 LUFS
    python3 tools/assemble.py --preview           # quick animatic from the stills
    $R --thumb --res 1080x1920 --samples 16       # renders/thumb/0001.png

## Posting
Title: Everyone is born holding a red balloon... 🎈 #shorts
Caption: In this world, everyone is born holding a red balloon, and if you let go, you disappear. 🎈 #roblox #robloxstory #robloxanimation #fyp
Check YouTube's current "altered or synthetic content" question in Studio and answer it for your TTS voice.

## Files
STORY.md, voice/ (story.txt, phrases.tsv = edit text here, shots.tsv), shots/act1-3.py (one function per shot),
lib/ (bodies, faces, sets, light), tools/, captions/ (.ass, .srt).
If you change a phrase in phrases.tsv, rerun story_check.py and timing.py.
