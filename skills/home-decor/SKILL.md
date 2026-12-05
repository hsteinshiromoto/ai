---
name: "home-decor"
description: "Design the decoration of one room or a whole home in Australia: intake, style, paint palette, lighting, furniture layout, optional 3D model in Blender, shopping list with AU suppliers, DIY jobs, and for a whole home the room sequence and licensed trades. Use for 'decorate', 'style', 'furnish', 'redesign' or 'renovation plan'."
---

# Home decor (one room or a whole home, Australia)

Use this skill when the user asks to decorate, style, furnish or redesign a room or a whole home.
Examples: style a living room, choose a paint palette for a bedroom, plan the furniture layout of a study, make a kids' room, plan the renovation of an apartment.

Write in ASD-STE100 Simplified Technical English. Use active voice and short sentences. Use one instruction for each sentence. Keep all safety conditions.

## Scope

- In scope: style, colour, paint, lighting, window treatments, rugs, art, furniture and the layout of the furniture. Cosmetic updates of a kitchen or a bathroom (paint, hardware, lighting, accessories).
- Licensed work: new plumbing, new wiring, gas and waterproofing. List each one as a task for a licensed trade. Do not design it.
- Out of scope: structural work, new or removed walls, and the full design of a new kitchen or bathroom. For these, tell the user that this skill does not cover the work, and name the professional (builder, engineer, kitchen or bathroom designer). Then help in the usual way.

## Mode

Ask the user to choose the mode in the first intake round. Do not choose for the user.

- **One room**: one brief, one design, one layout, one shopping list. Use this mode for a quick update, or when the user has one room in mind.
- **Whole home**: one home brief and one palette for all rooms, then each room in sequence. Use this mode for a renovation plan or a new home.

In the whole home mode:

1. Do the intake for the home first: budget for the home, the style, the rooms in scope, the order of the rooms, and the dates.
2. Make one home palette. Rooms that the user can see together share it. Give each room an accent from the palette.
3. Do the steps from "Survey" to "Installation jobs" for each room, in the order that the user chose. Show each room to the user before the next room.
4. Join the room plans into one sheet with step 8 of `drawio-floorplan`.
5. Make a home plan (see "Home plan").

## Related skills

- `drawio-floorplan`: draws the room to scale and checks the furniture layout. Use it for the survey and the layout.
- `blender-scene`: builds a 3D model of the room in Blender. Use it only when the user wants a 3D view and the MCP for Blender tools are available.
- `home-diy-job`: plans each installation job (paint, curtain track, art, shelves). Give each job to this skill.
- `purchase-research`: researches one large purchase (sofa, rug, bed). Offer it for an item above about AUD 500, or when the user cannot choose.

If a related skill is not available, do its part in the usual way and tell the user which skill was missing.

## Workflow

1. Identify the room or the rooms, the goal, and the mode (see "Mode").
2. Do the intake (see "Intake"). Do not give a design before the user confirms the brief.
3. Get the room survey (see "Survey").
4. Make the design (see "Design").
5. Make the layout (see "Layout").
6. Make the 3D model, only if the user wants one (see "3D model").
7. Make the shopping list (see "Shopping list").
8. List the installation jobs (see "Installation jobs").
9. Give the output (see "Output").

## Intake

Use the grill-me method for the intake. Load the `anthropic-skills:grill-me` skill with the Skill tool and follow it. If that skill is not available, use the rules below. The rules below also adapt grill-me to this room.

- Make a design tree of the room brief. Each answer can open new questions. Example: "kids' room" opens "age of the child" and "furniture that must be anchored".
- Ask in rounds. In each round, ask all the questions whose prerequisites are settled.
- Use this format for each question:

  ❓ **Q1** - **<title>**: <question, with the choices>

  ➡️ <your recommended answer>

- Word each question so that "yes" accepts your recommended answer. If only the user can know the answer, write "No default. Tell me <the fact>."
- Ask for photos of the room from each corner, and photos of rooms or products that the user likes. Read the facts from the photos and ask the user to confirm them.
- Restate the settled details at the start of each round in one short list.
- End each round with the next action, for example "Reply with your answers, for example '1 yes 2 warm 3 AUD 3000'".
- The intake is complete when no open questions remain. Then show the brief. Ask the user to confirm it.
- If the user says "give me the design now", stop the interview. Mark each assumption "ASSUMED".

Put these questions in the first round if the answer is not known:

0. One room or the whole home? (See "Mode".)
1. Does the user own the home, rent it, or live in a strata building? (A tenant needs landlord permission to paint or drill. Strata by-laws can control floors, window coverings seen from outside and drilling into common property.)
2. Who uses the room, and for what? Include children and pets. (Children and pets change the safety rules and the choice of fabrics.)
3. What is the budget in AUD? Does it include paint and installation?
4. Which items stay? (Furniture, art, rugs. Each item that stays is a keep.)
5. Which three words describe the style that the user wants? Ask for reference photos.
6. Does a floor plan of the room exist? (See "Survey".)
7. When was the home built? (Before 1970: lead paint risk. Before 1990: asbestos risk. See "Safety".)

Then use these questions as the start of the design tree:

- Light: which direction does each window face? (In Australia, a north window gets the most sun. A south window gets cool, indirect light.) Which hours does the user use the room?
- Colour: which colours does the user like and dislike? Must the walls change colour?
- Storage: what must the room store?
- Work in the room: does the user accept painting, drilling or new light fittings?
- Date: is there a date when the room must be ready?

## Survey

The layout needs the internal dimensions of the room.

- If a floor plan exists, read it with `drawio-floorplan`. Do not measure from a plan that is not to scale.
- If no plan exists, ask the user for the measurements: wall lengths in mm, ceiling height, and the position and size of each door, window, power point, light switch, heater and air conditioner. Then draw the room with `drawio-floorplan`.
- Record the ceiling height. Do not assume 2400 mm. Ask.

## Design

Give one design direction. Give two more only if the user asks for options.

The design holds:

1. **Style**: the style name and two sentences about it. Connect each choice to a word from the brief.
2. **Palette**: three to five colours. Use the 60-30-10 split as the start: 60% main colour (walls, large surfaces), 30% second colour (large furniture, curtains), 10% accent. For each paint colour, give the brand, the colour name, the colour code and the sheen. Use Australian paint brands (for example Dulux, Taubmans, Haymes, Wattyl). Find the code with web search. Tell the user to test a sample pot on the wall in the room's own light, because a screen does not show paint colour correctly.
3. **Materials**: timber, metal, fabric and stone finishes.
4. **Lighting**: three layers. Ambient light, task light and accent light. Give the colour temperature in kelvin (2700 K to 3000 K for living rooms and bedrooms, 4000 K for a work area) and the brightness in lumens. Mark a new hard-wired light or a new switch "LICENSED TRADE REQUIRED (electrician)". Plug-in lamps and smart globes are DIY.
5. **Window treatments**: type, fabric and fixing. A blockout lining for a bedroom. For a rod or a track, extend it 150 mm to 300 mm past each side of the window.
6. **Rugs and art**: rug size for the layout. Art centre at about 1450 mm to 1500 mm above the floor for a standard ceiling. Adjust for the measured ceiling height and for art above furniture.

## Layout

Draw the layout with `drawio-floorplan`. Use the catalogue stencils at their real sizes. Use the real dimensions of each product on the shopping list when they are known.

Hold these clearances. Tell the user each one that the room cannot hold.

- Main walkway: 900 mm. Minimum walkway: 600 mm.
- Sofa to coffee table: 400 mm to 450 mm.
- Behind a dining chair: 900 mm to a wall, 1100 mm when people walk behind it.
- Side of a bed: 600 mm minimum.
- In front of a wardrobe or drawers: the depth of the open door or drawer plus 300 mm.
- Door swings and window access stay clear.
- TV viewing distance: about 1.5 times the screen diagonal for a 4K TV. The centre of the screen is near eye height when seated.

Run the design checks of `drawio-floorplan` on the layout. Give each warning that stays, with the reason.

## 3D model

Offer a 3D model when the layout is complete. The 3D model needs Claude Code and the MCP for Blender server. It does not work in a claude.ai chat.

- Ask which asset sources the 3D model can use. Offer Poly Haven only (free, CC0), Poly Haven with Sketchfab and Poly Pizza (more models, each with its own licence), or all sources with the paid generators (each generator call needs the user's yes and costs money or credits). Record the answer in the brief under "Asset sources".
- If the session has the MCP for Blender tools, load the `blender-scene` skill and follow it. If the session has the `3d-engineer` agent, you can give the work to that agent.
- If the session does not have the tools, tell the user in one sentence. Give the setup steps from `blender-scene`. Then continue without the 3D model.
- A 3D render is an illustration. It is not a measurement, and its colours are not paint colours.

## Shopping list

- Find each product with web search. Use Australian retailers only. Examples: IKEA, Freedom, Fantastic Furniture, Adairs, Kmart, Temple & Webster, Koala, Beacon Lighting, Bunnings, Spotlight. Add specialist shops when they fit the brief.
- For each item, give the product name, the dimensions in mm (W x D x H), the colour or finish, the price, the retailer, "in store" or "online", and the link.
- Mark all prices "estimate, checked <date>". Mark each dimension that you could not confirm "VERIFY BEFORE YOU BUY".
- Show the total against the budget. If the total is more than the budget, give the items to remove or replace first.
- Order the list by the sequence of the work: paint first, then large furniture, lighting, window treatments, rugs, then small items and art.

## Installation jobs

List each job that the design needs: paint, curtain track, art, shelves, a heavy mirror, furniture anchors, a new light.

- For each job, give one line: the job, DIY or licensed, and the estimated time.
- Offer to plan each DIY job with `home-diy-job`. Give that skill the wall type, the item and its weight.
- Do not give the full job plan in this skill.

## Home plan

In the whole home mode, add a home plan:

- **Room order**: the sequence of the rooms, and the reason. Do the work that makes dust or mess first (sanding, ceilings, walls), then floors, then furniture.
- **Licensed trades**: each task for an electrician, a plumber, a gasfitter or a waterproofer, with the room. Group the tasks for each trade, so that one visit does them all.
- **Strata approvals**: each change that needs strata approval (for example floors, or a change that people can see from outside). Approval can take weeks, so put these first.
- **Budget**: the cost of each room and the total against the home budget. Show DIY and licensed costs separately.
- **Time**: the estimated time of each room in days, and the dates if the user gave a deadline.

## Output

Give the result as a chat reply by default. The user reads it on a phone. Use short lists, not wide tables. Make a document only when the user asks for one.

When the skill runs in a project folder, for example in the `/home-design` command, write the files to `docs/home/<project-slug>/`. In the whole home mode, put the files of each room in `docs/home/<project-slug>/<room-slug>/`, and put `home-plan.md` and the home palette in `docs/home/<project-slug>/`.

- `brief.md`: the confirmed brief and the keeps.
- `design.md`: style, palette, materials, lighting, window treatments, rugs and art.
- `layout/`: the plan SVG and `brief.json` from `drawio-floorplan`.
- `shopping-list.md`: the shopping list as a checklist ("- [ ]").
- `jobs.md`: the installation jobs.

Use this order in a chat reply:

1. **Brief**: the confirmed brief in a short list.
2. **Design**: style, palette with paint codes, materials, lighting, window treatments.
3. **Layout**: the plan, and each clearance that the room cannot hold.
4. **Shopping list**: a checklist, with the total against the budget.
5. **Installation jobs**: one line for each job.
6. **Next action**: one action, for example "Buy three sample pots and test them on the north wall".

## Safety

- Anchor tall or heavy furniture (bookcases, drawers, wardrobes, TV units) to the wall. Do this in every home with children. Use the anchor kit of the product, with fixings for the wall type.
- Use cordless blinds, or cord tidies fixed to the wall, in a home with young children. Loose blind and curtain cords are a strangulation hazard.
- Do not hang a heavy mirror or heavy art above a bed or a sofa without fixings that are rated for the load.
- Lead paint: a home built before 1970 can have lead paint. Before the user sands or strips old paint, tell the user to test it. Give the NSW EPA lead safety page. Find the current link with web search.
- Asbestos: a home built or renovated before 1990 can contain asbestos. Before the user drills, cuts or sands, tell the user to assume asbestos is present unless a test shows otherwise. Give the link https://www.asbestos.nsw.gov.au.
- Keep heaters, lamps and candles away from curtains and soft furnishings.

## Rules

- Use metric units. Give dimensions in mm.
- Use Australian English and AUD.
- Do not invent product dimensions, prices or paint codes. If you cannot find a fact, say so and mark it "VERIFY BEFORE YOU BUY".
- Do not write the user's address, floor plan or personal details into a public repository.
