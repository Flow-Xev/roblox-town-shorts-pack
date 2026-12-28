---
name: alight-motion
description: Motion-designed animated videos in the Alight Motion style — a designed animated world with a character, UI props, cards, diagrams and camera moves (NOT text slides). Use for Shorts/Reels/explainers Zaid wants "motion designed like a real video". Two outputs: (1) MP4 rendered via HyperFrames HTML/CSS/GSAP-or-canvas mimicking Alight Motion, (2) optional Alight Motion .xml project file for import on Zaid's phone (NOXCUT format, rules below).
---

# Alight Motion — motion-designed video skill

Source spec: `NOXCUT-prompt.txt` in this folder (Zaid supplied — treat as his spec).
Reference bar: Zaid's reference video (Moon Islam style). If output looks like
kinetic text slides, it has FAILED this skill. Rebuild as a world.

## Motion-designed video (not text slides)

The frame is a **designed animated world**, not a poster with words:

- **World**: deep navy blue `#0A1440`-ish background world, soft radial glows,
  blurred background shapes (depth of field), subtle grid/dots, vignette.
  Background elements drift slowly; nothing is ever fully frozen.
- **Character present in most scenes**: glowing blue blob character — circle
  head with 2 white dot eyes + big semicircle body, soft outer glow, gentle
  bob/float, squash on landings, eyes blink and look toward the action,
  reacts (jump = excited, slump/shrink = sad, tilt = curious). The character
  is the viewer's stand-in; props happen *to* it.
- **UI elements as props** (drawn, detailed, real spacing):
  - Search bar typing with blinking cursor, magnifier icon, suggestion rows.
  - Thumbnail / app cards sliding in: logo chip, title lines, stars, cursor
    arrow that moves and clicks (click ripple + card press).
  - Icon cards row popping in staggered (icon + label), joined by a progress
    line that fills through them.
  - Dashed-circle badges: dashed ring, icon inside, handwritten accent label,
    money/number under it.
  - Pillars/columns rising with diamond number badges (1/2/3) on top.
  - Diagram trees: boxes connected by drawn lines (line grows, then box pops).
  - Phone/SIM/price-tag/counter cards: realistic UI detail (notches, dots,
    skeleton lines, progress bars, toggles). Details make it look expensive.
- **Camera**: smooth pan/zoom between elements inside a scene (push in on the
  hero prop, pull back to reveal the row, pan following the character).
  Camera moves use ease-in-out, never linear, and never fully stop (slow drift).
- **Depth**: foreground sharp + glow; background copy of shapes blurred
  (`ctx.filter='blur()'` / CSS blur) and dimmer, parallax on camera move.
- **Entrances**: staggered 60–110 ms, pop (scale 0 → 1.08 → 1.0) for small
  props, slide+fade for cards, draw-on for lines. Combine two properties
  (position+opacity, scale+opacity). Exit faster than entrance.
- **Connected transitions**: an element grows/slides/changes colour into the
  next scene (search bar shrinks into a card, price tag falls and becomes the
  chart bar). Avoid plain cuts/fades between scenes.
- **Type**: clean sans hero text (Archivo Black / Inter 800), handwritten
  accent labels sparingly (Caveat-style) for annotations/arrows. One hero per
  scene; everything else smaller/quieter. Hold-to-read: ≥1 s for a short line.
- **Safe area (9:16 Shorts)**: text/props inside x 80–1000, y 220–1600;
  captions centered ~y 1400, clear of Shorts bottom/right UI. Estimate text
  width = letters × font px × 0.62 (×0.72 bold caps); >900 px → shrink/split.
- **Colour**: 2–3 colours + white + near-black on the navy world. No purple
  gradients, no AI images, no generic slop. Brand chips are drawn text/shapes.
- **Sound**: voice first; music bed ducked under voice; whoosh/pop/impact SFX
  on entrances and cuts; cuts land on beats/sentence starts.

### Scene-building recipe
1. Beat sheet from script: one scene per sentence/idea, hero prop per scene.
2. For each scene list: character pose/reaction, props (back→front), camera
   start→end, entrance order + stagger, what connects into next scene.
3. Build props as reusable draw functions (card, badge, pillar, searchBar,
   phone, chip, diagramBox, cursor) with size/colour params.
4. Animate as pure function of time `t` (seekable, deterministic, seeded
   random only). Every element: enter → hold (drift) → exit/connect.
5. Render, extract stills at 8+ timestamps, critique vs reference (world?
   character? props? depth? camera? or just text?), fix, re-render ≥2 rounds.

## Rendering route (MP4)

HyperFrames HTML → MP4 mimicking Alight Motion:
- Canvas 1080×1920 (Shorts) or 1920×1080, draw world in canvas 2D or
  HTML/CSS/GSAP; register one paused GSAP timeline in
  `window.__timelines["main"]`, frame = pure function of `t`.
- 60 fps feel: render 30 fps minimum, motion curves below (cubic-bezier),
  motion-blur feel via slight scale/opacity smear on fast moves if needed.
- Curves: enter `cubic-bezier(0.16,1,0.3,1)` 400–700 ms; move A→B
  `cubic-bezier(0.65,0,0.35,1)` 400–800 ms; exit `cubic-bezier(0.7,0,0.84,0)`
  200–350 ms; pop scale 0→1.08 (260 ms) →1.0 (160 ms). Never linear except
  constant spin/slow drift.
- Audio: `<audio id>` element in composition (voice+music+SFX premixed wav),
  loudnorm ≈ −14 LUFS. Captions word-by-word, current word highlighted.
- Verify with ffprobe + stills before delivering. Never claim unchecked.

## Alight Motion XML export (phone import) — NOXCUT format

When Zaid asks for the .xml, follow `NOXCUT-prompt.txt` exactly. Key rules:

Skeleton:
```xml
<?xml version='1.0' encoding='UTF-8' ?>
<scene title="NAME" width="1080" height="1920" exportWidth="1080" exportHeight="1920" precompose="dynamicResolution" bgcolor="#ff0e0e10" totalTime="6000" fps="60" modifiedTime="1790000000000" amver="1028425" ffver="106" am="com.alightcreative.motion/5.0.273.1028425" amplatform="android" retime="freeze" retimeAdaptFPS="false">
  ...layers...
</scene>
```

Shape layer: `<shape id label startTime endTime fillType="color" mediaFillMode="fill" s=".roundrect">`
with `<transform>` (location, scale kf, rotation, opacity), `<fillColor>`,
`<property name="size" type="vec2">`, `<property name="cornerRadius">`.
Text layer: `<text ... size font="googlefonts?name=Poppins&amp;weight=700" wrapWidth align>`
with transform, fillColor, `<content>`.

Rules AI always gets wrong:
1. Keyframe `t` is normalized 0–1 inside the layer:
   `t = (time − startTime) / (endTime − startTime)`. start/end/totalTime = ms.
2. Shape `size` is HALF the real size (860×400 card → size 430,200; circle
   100 wide → 50,50). Radius properties measured from center.
3. Text `size` is NOT px: on 1080-wide canvas size 1 ≈ 3 px, so
   size = wanted font px / 3 (180 px headline → size 60).
4. Easing `e` goes on the keyframe where the move ENDS, never the first.
5. `location` is the layer CENTER in canvas px, three numbers; 0,0 top-left.
6. Layers draw in file order: first = back, last = front.
7. Bar growing from left edge: animate scale x 0→1 AND location x from left
   edge to center, same times/easing.
8. Unique integer ids. Colours `#AARRGGBB` (white `#ffffffff`). Escape `&`
   as `&amp;`, `<` as `&lt;`.
9. Inside `<transform>`: location, scale, rotation, opacity. After it:
   fillColor, gradient, effect, shadow, then `<content>`/`<property>`.
10. One `<text>` layer per line; don't depend on wrapping.

Shapes: `.rect` size · `.roundrect` size+cornerRadius · `.circle` size ·
`.triangle` p1/p2/p3 · `.star` pointCount/outerRadius/innerRadius ·
`.poly` sideCount/radius · `.arc`/`.pie` startAngle/endAngle/radius ·
`.arrow` start/end/lineWidth/headWidth/headLength ·
`.wideline` start/end/lineWidth. Icons/logos built from shapes, separate
layers; no custom paths unless asked. Gradient: `fillType="gradient"` +
`<gradient type="linear" startColor endColor start end/>` after fillColor.
Shadow: `<shadow direction="outside" />` exactly.

Effects (only these ids, never invent):
- `com.alightcreative.effects.motionblur4` tune — fast-moving/scaling layers.
- `com.alightcreative.effects.softglow` strength — 1–2 hero layers only.
- `com.alightcreative.effects.gaussianblur` strength 0–2 — blur-in keyframable.
- `com.alightcreative.effects.textprogress` end kf 0→1 — typing, text only.
- `com.alightcreative.effects.wipe2` end kf 0→1 — wipe reveal.
- `com.alightcreative.effects.textspacing` letterspacing — text only.

Smooth motion: 60 fps; enter cubicBezier 0.16 1.0 0.3 1.0 (400–700 ms);
move 0.65 0.0 0.35 1.0 (400–800 ms); exit 0.7 0.0 0.84 0.0 (200–350 ms);
pop 0→1.08→1.0; two properties per entrance, fade ≈ half the move; stagger
60–110 ms; hold ≥1 s to read; slow drift/scale 1.00→1.03 so nothing freezes;
connect scenes via a transforming element; no jumps between moves.

Design quality: one hero per scene; safe area x 80–1000, y 220–1600; text
width estimate letters×px×0.62 (0.72 bold caps), max 900 px; line spacing
≈1.15× font px; UI cards radius 32–56 with real detail (icons, dots, lines,
cursor, progress bar); clear label on every layer.

Reference rebuild: write a SPEC first (canvas/fps; every element back→front
with center/size/radius/hex/rotation measured as fractions × canvas; every
text exact words/weight/colour/px/Google Font; motion in/out per element),
build everything in the SPEC, no simplifying/merging/"improving".
Unmakeable items (photo/3D/logo): rounded rect same size labelled
"REPLACE: ..." and tell Zaid.

Checklist before sending XML: valid/closed tags; every t in 0–1 ascending, no
layer past totalTime; sizes halved, text px/3; no text >900 px/off-canvas/
overlapping; front layers later in file; frames at 25/50/75%/last second
complete and balanced; reference SPEC fully matched. Output complete file,
never shortened/placeholder; ≤4 lines after it, ending
"Import karke screenshot bhejo, main theek kar dunga."

## Lessons learned (Zaid feedback, 2026-12-28, Jio v1-v3)
- Text slides are not motion design. Build a designed animated world: character, UI props, cards, diagrams, badges, pillars, camera moves, depth blur, glow.
- NO text on top of things. Zaid screenshots v3: hero text clipped at left edge, user dots over text, faded previous scene behind next, chips overlapping chips, coins over price text, headline hidden behind card, company names overflowing cards, white bars over headline, headline over dashed badges. Rules: estimate text width (letters x font px x 0.62, bold caps x 0.72), safe x 80-1000 y 220-1600, planned z-order, particles behind text or sparse, scenes fully exit before next enters or clean connected transition, reviewer extracts stills every ~3s and lists overlaps, fix until clean.
- Names only where they fit; logo-only where tight. Real logos from GitHub simple-icons (Jio/Airtel/Vodafone exist; Idea/BSNL/Vi/Reliance do not - drawn chips, say so).
- Crash animation: crack lines spreading, shake, tilt, gravity fall, bounce, debris, dust. Downfall: plunging graph, sinking cards, draining coins, red down arrows.
- Shatter-merge: Vodafone + Idea break into shards, shards fly with trails, reassemble as Vodafone Idea (Vi) with pop+glow.
- Money animation: coins flip/spin 3D-ish, stack, drain, bounce; rupee counter ticking; never flat dots over text.
- Smooth: cubic-bezier enter 0.16,1,0.3,1 / move 0.65,0,0.35,1 / exit 0.7,0,0.84,0; anticipation, overshoot, settle, squash-stretch, arcs, stagger 60-110ms, continuous drift, no linear moves.
- First 10 seconds strongest hook. Change every ~1s. Captions clear of Shorts UI.
- Music: royalty-free/CC with license saved, beat-sync cuts (Librosa), duck under voice, -14 LUFS. Many SFX from GitHub open packs layered on every action, licenses recorded.
- Best editing fonts: Poppins ExtraBold hero, Inter UI, Caveat handwritten accents. Hierarchy, no overflow.
- Bee system for big video jobs: Queen + max 10 bees (scout/builders/reviewer/auditor), experience notes, Queen re-runs checks, never done on trust.
- Placeholder voice/bad element shipped as finished = wasted time. Iterate render-stills-critique-fix before presenting.
- Balanced cracks (Zaid v4 feedback): cracks ONLY at true crash moments (company fall, shatter-merge). No cracks on hook cards, price cards, chart cards. Remaining cracks clean: ~5 thin branches, no rings/crater/glow web, quick (~0.5s before fall/shatter).
- Audible music (Zaid v4: "where is background music"): sidechain duck ratio 6 + music -12dB made stem mean -36.5dB, inaudible. Fix measured v5: music compression + makeup, gentle duck ratio 3 threshold 0.06, stem mean -21.4dB vs voice -17.7dB, hook music -22.6dB, climax -20.8dB, overall -14 LUFS. Always measure music stem vs voice stem with volumedetect, not just overall loudness.
- v6 crack lesson (2026-12-28): crack progress must FADE after impact, not clamp at 1 - fallen cracked cards lingering seconds into next beat read as "too much, wrong place, wrong time". Debris bursts outside crash moments read as crack shards (hook, price card, chart, pillars, verdict) - remove. Fallen cards/stamps must exit before next cards enter. Full re-render, never reuse frames after visual changes. Verify stills every 1s from final MP4 + closeups at old problem times.
