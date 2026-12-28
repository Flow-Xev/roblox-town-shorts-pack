# Import into rustudio (web.rustudio.org)

Why manual: rustudio imports FBX/OBJ (README) and GLB/glTF in editor UI, but a hand-written .rbxlx cannot embed a local mesh — MeshPart.MeshId must be a Roblox asset/content ID; rustudio generates `rbxtemp://rustudio/import/...` refs only during editor import. MCP `insert_model` takes .rbxm/.rbxmx only; local GLB/FBX via MCP is an open feature request (rustudio-org/rustudio#305, 2026-12-24).

Steps:
1. Open `../hold-on-models.rbxlx` in rustudio. Folder `CC0ModelPlaceholders` = 60 translucent neon guides (18 trees, 8 houses, 13 road tiles + crossing, 18 lamps, stop sign, traffic light), each with StringValues SourceFile / ImportScale / License.
2. File > Import (3D model) -> pick file from this folder (try .glb first; if web build rejects, use .fbx sibling). Keep `Textures/colormap.png` in place for Suburban/Roads models or colors break.
3. Scale imported model by placeholder's ImportScale (trees x7.5 -> ~10 studs tall; houses x13 -> ~11 studs; road tile x14 -> 14x14 studs; lamp x10.4). Kenney units are ~1 unit = 1 tile, origin at ground center, so position = placeholder X/Z, Y=0.
4. Move/rotate onto placeholder, duplicate for repeats (same model reused), delete placeholder. Houses: rotate to face road (left side +90deg, right side -90deg in placeholder CFrame).
5. Anchor imported parts, CastShadow on. Delete old Part trees/houses/road only after replacement looks right in Play stills.
6. Save place. Note: imported meshes may not survive publish to Roblox without asset upload/login — fine for local recording.

Measured GLB sizes (units, tris): tree_detailed 0.85x1.33x0.76/402, tree_oak 0.64x1.23x0.74/196, building-type-a 1.3x0.83x1.03/1174, building-type-b 1.83x1.14x1.14/1748, road-straight 1x0.02x1/44, light-curved 0.05x0.68x0.23/92. Low-poly stylized, not photoreal — matches Roblox look, far lighter than Part-built versions.
