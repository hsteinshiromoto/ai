---
name: "blender-scene"
description: "Build or change a 3D scene in a live Blender through the MCP for Blender server: room model from a drawio-floorplan GLB, furniture at real sizes, paint colours and materials, daylight and lamps, cameras, renders and GLB export. Also a part for 3D printing. Claude Code only. Use for 'show the room in 3D', 'render the layout', 'model this in Blender'."
---

# Blender scene

Use this skill to make a 3D scene in Blender. The main use is a room: the floor plan from `drawio-floorplan`, the design from `home-decor`, and renders that the user can look at. A second use is a part for 3D printing.

Write in ASD-STE100 Simplified Technical English. Use active voice and short sentences. Use one instruction for each sentence.

## Requirements

This skill drives the user's live Blender through the MCP for Blender server (`ahujasid/blender-mcp`). It needs Claude Code on the user's computer. It does not work in a claude.ai chat.

Before step 1, check that the session has the MCP for Blender tools. In Claude Code they start with `mcp__blender__`. Read the tool list. Do not assume the tool names below. The server changes its tools between versions.

If the tools are not present, stop. Give the user these setup steps:

1. Install Blender. The add-on needs a supported Blender version. Read the server README for the version.
2. Add the server to Claude Code. With Nix and Home Manager, import `homeManagerModules.blender-mcp` from the `hsteinshiromoto/ai` flake, set `programs.claude-agents.blender-mcp.enable = true` and rebuild. Without Nix, run `claude mcp add blender --env DISABLE_TELEMETRY=true -- uvx mcp-for-blender`. `DISABLE_TELEMETRY=true` turns off the anonymous usage record. Content collection is off unless the user turns it on.
3. Install the add-on: `blender-mcp install-addon` with Nix, or `uvx mcp-for-blender install-addon` without Nix. In Blender, open Edit > Preferences > Add-ons and enable "Interface: MCP for Blender".
4. In Blender, start the MCP server from the add-on panel.
5. Run only one copy of the server. Do not connect Claude Desktop and Claude Code to it at the same time.

## Tools

The server version that this skill was written against has these tools:

- `get_addon_status`: Blender version, add-on version, and the asset libraries and generators that are on.
- `get_scene_info`: one line for each object. Use it for names, sizes and positions.
- `execute_blender_code`: runs Python in the live Blender with the full `bpy` API.
- `look`: an image of the viewport, the camera, a multi-view sheet or a render file.
- `search_assets` and `import_asset`: assets from Poly Haven, Sketchfab and Poly Pizza.
- `generate_3d`, `generate_image`, `generate_video`, `generate_gaussian_world`: paid generators.

## Rules

- **Asset sources.** Use only the sources that the user allowed for this project (see "Asset sources"). If the brief does not say, use Poly Haven only and ask the user.
- **Scripts in files.** Write each change as a Python script in `blender/` in the workspace folder. Name it `NN-<what>.py`, for example `03-furniture.py`. Run the content of the file with `execute_blender_code`. Do not run code that is not in a file, except a read-only query.
- **Idempotent scripts.** Each script puts its objects in one named collection. At the start, the script removes that collection and makes it again. A second run gives the same scene.
- **Script limits.** A script uses `bpy`, `mathutils` and the Python standard library for maths only. A script does not import `os`, `subprocess`, `socket`, `shutil` or `urllib`. A script does not open a network connection. A script reads and writes files only in the workspace folder. If a step needs more, stop and ask the user.
- **Save first.** Save the `.blend` file before each script run. Use a new file name for each phase, for example `room-v03.blend`. The add-on cannot stop a long operation, so a saved file is the only undo.
- **Units.** Use metric units with a unit scale of 1.0. One Blender unit is one metre. Z is up.
- **Names.** Give each object the name of the item on the shopping list or the plan. A person reads `get_scene_info`, so names must say what each object is.
- **Shader nodes.** Find a node by its type, not by its name. Node names change with the Blender language. Example: `next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")`.
- **Enum values.** Do not write an enum value from memory. Read the valid values from `bl_rna` first, for example the render engines.
- **Colour.** Put the colour on the shader node input. `material.diffuse_color` changes only the viewport.
- **Images.** Use `look` as often as you need. Use a small `max_size` to keep a long session cheap.

## Asset sources

The user chooses the allowed sources at the intake of each project. The brief or `status.md` records them under "Asset sources". Use the allowed sources in this order:

1. **Poly Haven.** HDRIs, textures and models. All CC0. No key. Use it without asking.
2. **Sketchfab and Poly Pizza.** Use them only when Poly Haven has no match for the item. Record the licence, the author and the link of each model in `scene-notes.md`. A Sketchfab licence differs for each model. A CC-BY model needs a credit to its creator. Do not use a model whose licence does not allow the use that the user plans. Before the user shares or publishes a render or a GLB, list the credits that it needs.
3. **Generators** (`generate_3d`, `generate_image`, `generate_video`, `generate_gaussian_world`). Use them only for one item at a time, and only after the user says yes to that item. Before each call, tell the user the item, the generator, the cost or the credits, and that the input goes to a third party. Do not send a photo of the home to a generator without permission.

Do not let the add-on choose a paid generator on its own. Call a generator only after the user says yes.

The API keys for Sketchfab, Poly Pizza and the generators belong in the add-on preferences or in the user's secret store. Do not write a key into a script, a note or a repository.

Poly Pizza downloads can fail on a VPN or a cloud IP address. If a download fails, tell the user. Do not retry in a loop.

## Inputs

Read these files from the workspace folder before step 1. For a room, the folder is `docs/home/<project-slug>/`, or `docs/home/<project-slug>/<room-slug>/` for one room of a whole home.

- `brief.md`: the room, the keeps and the measured ceiling height.
- `layout/`: the plan SVG and `brief.json` from `drawio-floorplan`.
- `design.md`: the palette with paint codes, the materials and the lighting.
- `shopping-list.md`: the products and their dimensions.

If the plan has no GLB, make one with `export.py` of `drawio-floorplan`. Give `--height` the measured ceiling height. If nobody measured it, ask. Do not use a default height as a fact.

## Steps for a room

1. **Status.** Call `get_addon_status` and `get_scene_info`. Write the Blender and add-on versions in `scene-notes.md`. If Poly Haven is off, tell the user. Continue with plain materials.
2. **Shell.** Import the GLB of the plan in `01-shell.py`. Put the origin at the internal corner that the plan uses as its origin. Read the room size back with `get_scene_info`. Compare it with the keeps in `brief.json`. The tolerance is 10 mm. If a keep fails, stop and report the difference.
3. **Blockout.** In `02-blockout.py`, make a box for each piece of furniture at its real W x D x H from the shopping list, at its position in the plan. Use a neutral grey material. Check the layout with `look` from above and from the door. Show the blockout to the user before the next step.
4. **Models.** Replace a box with a model only when a model of the same type exists. Search the allowed sources in the order of "Asset sources". Call `search_assets`, then `import_asset` with `target_size` set to the largest dimension of the product in metres. Then scale the model to the exact W x D x H of the product. Keep the box for each product that has no matching model, and say so in `scene-notes.md`.
5. **Materials.** In `03-materials.py`, make the paint colours as Principled BSDF materials. Convert the published RGB or hex value of each paint colour to linear colour. Use the sheen of the paint for the roughness (flat 0.9, low sheen 0.7, semi-gloss 0.4, gloss 0.2). Use Poly Haven textures for timber floors, stone and fabric. Mark each colour "approximate" in `scene-notes.md`.
6. **Light.** In `04-lighting.py`, add a Poly Haven HDRI for daylight. Add a sun lamp from the direction of the main window. In the southern hemisphere, the midday sun comes from the north. Add each lamp from `design.md` with its colour temperature (Blackbody node) and its brightness in lumens converted to watts for Blender.
7. **Cameras.** In `05-cameras.py`, put one camera at each main view: the door, the main seat and the window. Use a camera height of 1600 mm for a standing view or 1100 mm for a seated view. Use a focal length of 24 mm to 28 mm.
8. **Check.** Call `look` through each camera. Compare each image with `design.md` and the layout. Fix the faults before the render.
9. **Render.** Render a draft with EEVEE. Render the final images with Cycles only when the user approves the draft. Save the renders as PNG in `renders/`.
10. **Export.** Export the scene as GLB to `renders/<room-slug>.glb` with `bpy.ops.export_scene.gltf`. Use Y-up for the GLB, because other tools expect it.
11. **Notes.** Complete `scene-notes.md` (see "Output").

## Steps for a 3D-printed part

1. Get the dimensions of the part, the printer bed size, the material and the nozzle size from the user or the project.
2. Model in millimetres. Set the unit scale to 0.001 and the length unit to millimetres.
3. Keep each wall at least two nozzle widths thick.
4. Check that the mesh is manifold. Use the 3D Print Toolbox add-on if it is enabled.
5. Export STL or 3MF to the project folder. Give the file name, the size and the volume in the reply.
6. Write the printer, material, nozzle, clearances, orientation and supports in `print-notes.md`.

## Output

`scene-notes.md` in the workspace folder holds:

- Blender version, add-on version and the date.
- The `.blend` file name of each version.
- The scripts in run order, with one line each.
- The keeps check: each keep, the measured value and the difference in mm.
- Each product: model or box, and the source, asset id, author, licence and link of each model.
- The credits that a shared render or GLB needs.
- Each generator call: item, generator, cost, and the date that the user approved it.
- Each colour: paint name, code, RGB value used, and the word "approximate".
- Each render and export: file path and the camera.
- Open faults and assumptions.

In the reply, give the render paths and show the renders with `look`. Say that a render is an illustration. It is not a measurement, and its colours are not paint colours.

## Safety

- `execute_blender_code` runs any Python in the user's Blender. Follow "Script limits" for every script.
- Do not download assets from a source that the user did not allow.
- Do not send the user's floor plan, photos or address to a generator or another online service without the user's permission.
