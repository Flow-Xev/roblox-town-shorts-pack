---
name: roblox-in-this-town
description: Know-how and workflow for making viral-quality vertical (9:16) narrated Roblox story shorts ("In this town, ..." and similar) with Claude driving Roblox Studio over MCP - what goes viral and what does not (measured), how to build places, characters, faces, acting, camera moves, effects, voice, captions and quality checks, and the known pitfalls with their fixes. Use when the user wants to make Roblox story videos, an "In this town" short, a Roblox TikTok/YouTube Short with narration, or asks how such videos are made. The user brings the story and their style; this skill gives the technical foundation and measured defaults so the production does not hold the story back.
---

# Roblox story shorts ("In this town, ...")

This skill is knowledge and a workflow, not a template. It tells you what viral Roblox story shorts have in common, what to avoid,
how to build every piece, and where things silently go wrong. You build the user's own tools, places, characters and faces with them,
in their style. Nothing here should make two users' videos look the same.

## Principles
1. **The story is king.** Hits share a production baseline (`references/viral_patterns.md`); the story decides. Protect the baseline, help
   sharpen the story, never replace the user's idea with your own.
2. **The voice is the clock.** Script -> voice -> word times -> every event anchored to a spoken word.
3. **Places, not shots, and places full of their people.** Few places, revisited; each place has the people who belong there; cut only for a
   reason. The tested default camera travels through a place like a player camera (wide lens, above head height); other camera styles are
   in `references/styles.md`.
4. **Look before you show.** Stills of every camera position, the first 3 s as a 0.25 s strip, faces at full size. The camera inside a tree,
   a wall or a person, and faces turned away from the camera (profile, backs of heads), are the most common failures.
5. **One place first.** Build and render place 1 (5-15 s), get the user's yes, then the rest. Change one thing at a time.
6. **Readable beats busy, and surprising beats flat.** In every style the viewer must see at once who, where and what happens. Within that,
   stage each sentence as boldly as it allows: bigger, funnier, stranger (`references/directing.md`). Never add story the script does not
   have. Random extras, effects and cuts that serve nothing made the author's test videos worse.
7. **Never upload images to Roblox without the user's consent, never use other creators' images, characters, scripts or videos.**

## What is fixed and what is free
Keep these three layers apart, also when you talk to the user:
1. **Technical foundation - always.** How Roblox Studio, rendering, voice and assembly break, and the fixes (`troubleshooting.md`, `pipeline.md`).
   This is not taste: a flickering body, a camera inside a wall or captions out of sync are broken in every style.
2. **Measured baseline - the default.** What viral shorts of this kind had in common in November 2026 (`viral_patterns.md`): a readable face
   early, few places, captions, a clear voice. Formats move; break a point on purpose if the user wants to, and look at the result.
3. **Style - the user's.** World, body type, faces, camera style, captions, voice, tone, graphics, music. The numbers in this skill describe
   the tested defaults, not the only way. Offer the options in `styles.md`, build one sample in the chosen style, let the user judge it.

## Workflow
**Once per user (setup)** - if the user's tools already exist, read their `TOOLS.md` and go straight to the per-video steps:
1. Check the environment: Roblox Studio with its built-in MCP server connected to Claude (Studio's Assistant settings, "MCP Servers";
   Roblox's guide: create.roblox.com/docs/studio/mcp), a place file saved under a clear name, Python 3.10+, ffmpeg.
   In that place set `StarterPlayer.AvatarJointUpgrade = Disabled` by hand (code poses need classic joints).
2. Build the user's tools in their project folder, small and testable (`references/pipeline.md` describes one proven way and its traps;
   adapt it freely): Studio client, Luau modules, plan resolver,
   stills tool, render loop, assembly, voice, quality report. Run a two-sentence story through the whole chain once, then write `TOOLS.md`.
   Reuse them for every video.
3. Agree on their style (`references/styles.md`): first the colour look as a picture choice (one sample corner rendered in three looks),
   then at most 2-3 questions about feeling and taste and links to creators they like. Change the sample until they say yes.
   Unchosen areas stay on the defaults.
4. Build their cast: if they want a recurring hero, 2-3 options in their style, shown as a sheet; the user picks; save it. Draw their face set (`references/characters_and_faces.md`).
5. Build the places their stories need (`references/world_and_light.md`). New stories add places over time.

**Per video:**
| # | Step | Read |
|---|---|---|
| 1 | Story: idea -> script. Rule stories: rule, hero, planted details, escalation, twist; other stories keep their own shape. **User approves.** | `story.md`, `viral_patterns.md` |
| 2 | Voice and word times (local text-to-speech or the user's recording) | `pipeline.md` 7 |
| 3 | Places and cast needed by this story (reuse, add what is missing), each place with its own people and the story's props | `world_and_light.md`, `characters_and_faces.md` |
| 4 | Plan **place 1 only**: per sentence what the viewer sees and the idea that makes it worth watching, camera route, beats per character, effects | `directing.md`, `camera_and_shots.md`, `animation_and_effects.md`, `pipeline.md` 6 |
| 5 | Measure composition (people in frame, close-up share, field of view), one stills sheet; fix in one pass | `troubleshooting.md`, `pipeline.md` 9 |
| 6 | Render place 1 + assemble, look at it yourself -> **user approves**. While they watch, build and check place 2 (do not render it yet) | `pipeline.md` 2, 8 |
| 7 | Plan the other places the same way (measure, one sheet each), render all in the background, assemble, quality report, fix, show | `pipeline.md` 9 |

## Token and time budget
In the author's runs (toolkit already built) most of the time went into the model reading and writing, not into the scripts: the first
video took 48 minutes to the approved first place. With the rules below, the next one (74 s, 4 places, 46 shots) took 30 minutes to that
point and 76 minutes in total, 32 of them rendering.
- **One video = one fresh chat.** Never continue a long conversation or fork one: every step re-reads the whole history.
- **Keep a one-page command sheet** (`TOOLS.md`) next to the user's tools: commands, measured times, existing places and anchors, cast
  options. Read it instead of the source code (reading the whole source once cost about 15 minutes, and it stays in context).
- **Plan place by place.** Write the plan for place 1 only, take stills, render it, get the user's yes, then plan the rest. A whole
  50-shot plan in one message was the biggest single cost, and every fix after the stills rewrote it.
- **Short plans through good defaults:** the scene code's default framing is the player camera; write sizes only for accents.
  Fix plans with small edits, not with scripts that rewrite the file.
- **Measure before you render:** the composition check (people in frame, close-up share, field of view) runs in seconds from the plan and
  finds "too close, only one person" before a 15-minute render does.
- **Stills: one sheet per place** (8-12 frames), fix everything you see on it in one pass, then confirm only the frames you changed.
  Looked-at pictures are the biggest token cost of a video; keep sheets small (about 1400 px wide is enough to judge).
- Read a reference when you reach its step, not all at once. `craft.md` (film craft with sources, long) only for specific questions: search it.
- Never pose and capture frames one tool call at a time: the render loop is a script running in the background (~0.3-0.9 s per frame;
  a 60-75 s video takes ~15-35 minutes). Wait for it to finish; do not poll.
- Read the quality report as text first. Things made once per user (tools, hero, face set, places in the saved place file) are reused, never rebuilt.

## Talking to the user
- Talk in their language. Ask once which language the video's voice and on-screen text should be in, and keep it.
- Ask about feelings and choices they can judge ("should the shock feel bigger?", "which hero?"), never about technique; give one recommendation.
- After criticism: measure and look first, then change one thing, then show the same moment again. Keep every version; never overwrite an approved one.

## References
- `references/styles.md` - the style menu: options per area (world, body, faces, camera, captions, voice, tone, graphics, music) and how to choose
- `references/directing.md` - staging each sentence so it is funny, exciting, mysterious, eerie or warm, without adding story
- `references/viral_patterns.md` - what hits do and weak videos do not (story, hook, places, camera, look, cast, faces, captions, sound)
- `references/story.md` - structure, writing rules, hook check
- `references/camera_and_shots.md` - shot size per sentence, move or cut, routes, distances, 9:16 framing, keeping the camera out of things
- `references/world_and_light.md` - finding and loading kits safely, building places, life, mood light, colour
- `references/characters_and_faces.md` - dressing R6 by code, the cast system, drawing a face set, sharp faces in Studio, dosing
- `references/animation_and_effects.md` - stepping animations, poses, acting timing, flicker-free effects
- `references/pipeline.md` - what to build and how it fits together, with code for the traps (Studio MCP, rendering, camera, faces, light, voice, assembly, QA)
- `references/craft.md` - film craft research with sources (cutting, moves, framing math, acting, light)
- `references/troubleshooting.md` - every known bug and its fix

## rustudio route (learned 2026-12-27, no-PC users)
- **rustudio** (github.com/rustudio-org/rustudio, GPL-3.0): native Roblox Studio rewritten in Rust — Linux/Windows/macOS/Android/iOS/**Web**. Web build at **web.rustudio.org** loads full editor (Explorer/Properties/Output/Play, R15 Play session verified 2026-12-27, v0.11.4, ~69MB download, 6-23fps in cloud browser) **without Roblox login** for built-in templates/local places. Cloud/template download + publish need Roblox sign-in.
- This replaces BloxStack (2 free hrs but iPhone/iPad-once Quick Login setup + beta approval), Winlator/Wine (Hyperion anti-cheat, no verified recipe, main-account flag risk), and cloud Windows (card/purchase gates) for no-PC users. Official Studio is Windows/Mac only.
- **Workflow:** generate `.rbxlx` place file by code (XML: `<roblox version="4">`, Item class/referent, CoordinateFrame, Vector3 size, Color3uint8 ARGB, ProtectedString Source; Part shape Ball=0/Block=1, Material SmoothPlastic=272/Glass=1568) -> open in rustudio web (Open file) -> Play -> record vertical crop -> overlay voice.wav + captions in ffmpeg. Server Script for cutscene/captions, LocalScript in StarterPlayerScripts for camera (server can't move player camera).
- **Unverified in rustudio:** legacy property names (size/shape vs Size/Shape), Model:ScaleTo/PivotTo/GetPivot (guard pcall), BillboardGui rendering (ScreenGui fallback), rbxasset Sky resolution. Test place 1 stills before full render, per principle 5.
- rustudio has MCP integration for AI editor control — investigate before manual browser clicking for large builds.
- First place built this way: Hold On town (279 instances, 322KB rbxlx, 12 caption beats/72s loop, 7 camera shots) at ~/workspace/roblox-video/hold-on/rustudio/hold-on.rbxlx.
- **Avatar JSON -> rbxlx (2026-12-27):** town-story-engine `avatars/<name>.json` = {height, body_colors{head/torso/arms/legs hex}, outfit{top{style,color,inner?,tie?}, bottom{style,color,shoes}}, face, accessories[Roblox asset IDs]}. Convert to R6 Model: classic sizes x height scale (Legs/Arms 1x2x1, Torso 2x2x1, Head 1.2 cube; feet at y=0, facing -Z), Torso=top color, Arms=skin for tee else top color, Legs=bottom color, plus detail Parts (ShirtFront/Tie/Skirt/Shoes/Hair), Humanoid RigType=0, PrimaryPart=Torso Ref, classic face Decal `rbxasset://textures/face.png` Face=5 (Front) — no external creator assets. Accessory asset IDs need Roblox login/asset fetch, skip offline. Child characters: override height scale (Pip=lily at 0.65 despite json height 1.0). Keep Model names + balloon sub-models so cutscene PivotTo scripts keep working. Avatar outfit may differ from story description (engine milo = purple tee, not blue hoodie) — flag to user. Hold On cast converted this way: Milo/milo, Pip/lily, Mayor/mayor, Teacher/teacher, MrPorter/gary; 288 instances, XML validated, rustudio load still to verify.
- **Realistic look (2026-12-27):** Materials carry Roblox's built-in PBR textures — prefer Material tokens over Texture/Decal asset IDs (no login, no creator assets; only verified built-in path is `rbxasset://textures/face.png`, other `rbxasset://textures/*` paths unverified in rustudio). Tokens: Plastic256 SmoothPlastic272 Neon288 Wood512 WoodPlanks528 Marble784 Slate800 Concrete816 Limestone820 Granite832 Pavement836 Brick848 Pebble864 Cobblestone880 Rock896 Sandstone912 Metal1088 Grass1280 LeafyGrass1284 Sand1296 Fabric1312 Asphalt1376 Glass1568. Recipe: ground LeafyGrass, road Asphalt, sidewalk Pavement, walls Brick, roofs Slate, doors/porch WoodPlanks, trunks Wood, lamp posts Metal + Neon heads + PointLight (Shadows=false for perf, every 3rd lamp), windows Glass Reflectance0.35 Transparency0.25.
- **Lighting:** GlobalShadows=true, ClockTime ~15.2 (long shadows), Brightness2.6, ShadowSoftness0.35, EnvironmentDiffuseScale0.65/EnvironmentSpecularScale0.8, FogStart120/FogEnd650, Atmosphere Density0.32/Haze1.6/Glare0.35, Bloom(0.35/24/1.1)+ColorCorrection(+0.03/+0.12/+0.18)+SunRays(0.06)+DepthOfField. Set BOTH legacy `Technology` token (Compatibility0/Voxel1/ShadowMap2/Future3) and Unified Lighting `LightingStyle` (Soft0/Realistic1, replaced Technology July 2025; Future=Realistic+PrioritizeLightingQuality) — which rustudio 0.11.4 honors is unverified, load-test and check shadows actually appear; if fps tanks (web was 6-23fps), drop to ShadowMap/Soft and remove DoF/Bloom first. CastShadow=true on all parts.
- **Real-look trees (no meshes):** trunk = Cylinder shape token2 + Wood, canopy = existing Leaves sphere + 5 offset Foliage spheres (varied greens, LeafyGrass, 0.55-0.85x canopy size) + branch cylinder. Houses: porch+posts+roof, white window frames + glass, picket fence, bushes (LeafyGrass spheres) + flower spheres. Clouds: extra translucent white sphere puffs. Hold On place went 288->674 items this way; watch web fps, foliage count is first cut if slow.
- **CC0 web models (2026-12-27):** Kenney kits are the safe source — Nature Kit 2.1, City Kit Suburban 2.0, City Kit Roads 2.2, all CC0 (verify BOTH pack page + in-zip License.txt; Poly Pizza/Quaternius are per-model license, check each). Download: kenney.nl/assets/<slug> -> Download -> continue without donating; scripted fetch needs same-site Referer or endpoint returns forbidden, signed zip URL expires. Keep GLB+FBX siblings; Suburban/Roads GLBs reference relative `Textures/colormap.png` (keep folder), Nature uses vertex colors. Kenney scale ~1 unit/tile, ground-center origin: trees x7.5=10 studs, houses x13, road tile x14. Low-poly stylized (42-1757 tris), not photoreal.
- **Mesh import limit:** rustudio editor imports FBX/OBJ (README) + GLB/glTF (UI), generating `rbxtemp://rustudio/import/...` refs, but hand-written .rbxlx CANNOT embed local meshes (MeshPart.MeshId needs Roblox asset/content ID) and MCP insert_model is .rbxm/.rbxmx only (local GLB/FBX MCP import = open issue rustudio-org/rustudio#305). Workflow: placeholder place (translucent neon Parts named IMPORT_<model>_<n> + StringValues SourceFile/ImportScale/License at final positions) -> editor-import each model once -> scale/move/duplicate onto placeholders -> delete placeholders + old Part versions after Play stills. Imported meshes may need asset upload/login to publish; local recording fine. Hold On: models/ + LICENSES.md + IMPORT.md + hold-on-models.rbxlx (60 placeholders) in ~/workspace/roblox-video/hold-on/rustudio/.

### rustudio native headless render (verified 2026-12-27)
- Linux x86_64 release tarball (54MB, sha256 verified) runs on Ubuntu VM. `--help` is full CLI: `--headless --play-only --window WxH --screenshot OUT.png --shots T1,T2 --from-play`, `--fixed-dt`, `--luau`, `--result JSON`, `rustudio mcp`, `--dump-scripts`, `--install-studio-content`.
- Headless needs a Vulkan adapter: VM has none by default (`Adapter selection failed: 0 found`); `apt install mesa-vulkan-drivers` gives llvmpipe software Vulkan and headless rendering works. No Xvfb needed.
- Run `--install-studio-content` once (~90s) or Play character is a faceless stand-in with no camera scripts; after install, R15 MeshParts + classic faces render.
- **Client freeze bug:** Play client panics (`f64 min>max`, min~0.111 max=0.11) and frames freeze after ~12-14s in one run. Workaround verified: render in 12s segments, each a copy of the place with cutscene/camera scripts time-offset by segment start, shots every 0.25s from 1.5s (49 frames/segment), concatenate. 6 segments x ~30s each for 72s.
- `--fixed-dt` stalled on asset polling in this VM; realtime shots worked (~1.5x realtime at 540x960).
- Video prep edits on a copy: blank banner GUI, disable BillboardGui/ScreenGui (Enabled=false inserted), Humanoid DisplayDistanceType token 2 (None) + HealthDisplayType 2, hide local character in camera LocalScript, front-facing camera shots (characters face -Z; camera must be at lower Z looking +Z or you film backs), burn captions in ffmpeg (ASS) not in-engine.
- Assemble: 4fps PNG sequence -> scale 720x1280, fps=24, ASS captions, voice.wav AAC. minterpolate too slow on 4-core VM (>4min, killed); plain fps duplication used. Result hold-on-rustudio.mp4: 73.5s, 720x1280, 24fps, 6.6MB.
- Check script syntax after regex edits: a stray `}` silently froze all frames identical — always md5-compare frames at 5s/30s/60s and grep log for Error.
