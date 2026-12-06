---
name: "bike-maintenance"
description: "Plan a DIY bicycle or e-bike maintenance or repair job in Australia (puncture, tubeless, brake pads, hydraulic bleed, gear indexing, chain and cassette, belt drive, wheel true, e-bike battery care): compatibility, parts, tools, torque, safety, steps, time, AUD cost, suppliers, service log."
---

# Bike maintenance (DIY, Australia)

Use this skill when the user asks to service, repair or replace a part on a bicycle or an e-bike.
Examples: fix a puncture, set up tubeless tyres, replace disc brake pads, bleed hydraulic brakes, index the gears, replace a chain, check belt tension, true a wheel, look after an e-bike battery.

Write in ASD-STE100 Simplified Technical English. Use active voice and short sentences. Use one instruction for each sentence. Keep all safety conditions.

## Scope

- In scope: tyres, tubes and tubeless, brakes (rim, mechanical disc, hydraulic disc), gears and cables, chain, cassette, chainrings, belt drive, wheels, headset, bottom bracket, pedals, saddle and bars, lights, cleaning and lubrication, e-bike battery care, connectors and display settings.
- Shop only: the inside of an e-bike battery pack, the inside of a motor, motor firmware that only the dealer can load, a crack or impact damage on a carbon frame, fork or wheel, and suspension internals that need special tools. Mark these "BIKE SHOP".
- Do not help to remove or change an e-bike speed limit or motor power limit. It is illegal on a public road in NSW, and it voids the warranty.

## Workflow

1. Identify the job and the bike (see "Bike facts").
2. Read the inventory of the user's tools (see "My tools").
3. Do the intake as a grill-me interview (see "Intake"). Do not give the lists before the user confirms the job details.
4. Find the specifications and check the compatibility of each part (see "Research").
5. Give the output (see "Output").

## Bike facts

The job needs these facts. Find each fact that web search can find. Ask the user only for the facts that only the user knows.

- Make, model, year and frame size. Mechanical or e-bike.
- E-bike: motor system (hub or mid-drive, brand), battery capacity in Wh, display model.
- Drivetrain: number of gears, groupset and model, derailleur or internal gear hub, chain or belt.
- Brakes: type and model. For hydraulic brakes, the fluid: mineral oil or DOT fluid.
- Wheels: tyre size (ETRTO, for example 50-622), valve type (Presta, Schrader, Dunlop), axle type (quick release or thru-axle and its size), freehub type (HG, Micro Spline, XD).
- Rotors: diameter in mm, mount (6-bolt or Centerlock).
- Frame and parts material: aluminium, steel, carbon.
- Odometer reading in km, and the last service date.

## Intake

Use the grill-me method for the intake. Load the `anthropic-skills:grill-me` skill with the Skill tool and follow it. If that skill is not available, use the rules below. The rules below also adapt grill-me to this job.

- Make a design tree of the job details. Each answer can open new questions. Example: "hydraulic disc brakes" opens "mineral oil or DOT fluid".
- Ask in rounds. In each round, ask all the questions whose prerequisites are settled.
- Use this format for each question:

  ❓ **Q1** - **<title>**: <question, with the choices>

  ➡️ <your recommended answer>

- Word each question so that "yes" accepts your recommended answer. If only the user can know the answer, write "No default. Tell me <the fact>."
- Find facts yourself. When the user gives the bike model, find the groupset, the brake model and the tyre size. Then ask the user to confirm them.
- Ask for photos: the part, its label or model code, the drivetrain from the drive side, the brake caliper, the tyre sidewall.
- Restate the settled details at the start of each round in one short list.
- End each round with the next action, for example "Reply with your answers, for example '1 yes 2 mineral 3 yes'".
- The intake is complete when no open questions remain. Show a short summary and ask the user to confirm it.
- If the user says "give me the list now", stop the interview. Mark each assumption "VERIFY BEFORE YOU BUY".

Put these questions in the first round if the answer is not known:

1. Which bike, and is it an e-bike?
2. What is the symptom or the job? (For a fault: when does it happen, what does it sound like, what changed before it started.)
3. Is the bike under warranty? (Some e-bike makers require a dealer service to keep the warranty.)
4. Which tools for this job does the user have that are not in the inventory?

## Research

- Find the specifications in the maker's documents first: the bike's manual, the dealer manual of the part (Shimano, SRAM, Bosch, Gates and others publish them), and the maker's compatibility charts.
- Check the compatibility of each part before you list it:
  - Chain: the number of gears and the brand system.
  - Cassette: the freehub type and the gear range that the derailleur allows.
  - Brake pads: the pad shape for the caliper model, and the compound (resin or sintered) that the rotor allows.
  - Rotors: diameter, mount, and the maximum size that the frame and fork allow.
  - Tyres: ETRTO size, the maximum width that the frame allows, tubeless-ready or not.
  - Brake fluid: mineral oil or DOT fluid, as the brake maker says. Never mix them. The wrong fluid destroys the seals.
- Give the torque for each bolt in N·m from the maker's documents or the marking on the part. Do not give a torque from memory. If you cannot find it, say so.
- Find where to buy each part with web search. Use Australian suppliers. Examples: the local bike shop, the bike brand's dealer, 99 Bikes, Pushys, BikeExchange. Mark all prices "estimate, checked <date>".

## Output

Give the result as a chat reply by default. The user reads it on a phone. Use short lists, not wide tables. Make a document only when the user asks for one.

Use this order:

1. **Shop only**: only if the job has a "BIKE SHOP" part.
2. **Tools**: item, size, and the status "HAVE", "BUY" or "HIRE" from the inventory. Include a torque wrench in the right range (often 2 N·m to 15 N·m) for bolts on carbon parts and stems.
3. **Parts and consumables**: each part with the model, size, compatibility note, quantity, price and supplier.
4. **Torque table**: each bolt, the value in N·m and the source.
5. **Safety**: the hazards for this job and how to control them.
6. **Steps**: short numbered steps. One instruction for each step.
7. **Test**: the checks before the first ride.
8. **Time and cost**: time in minutes, cost in AUD, and the bike shop cost for comparison.
9. **Service log entry**: one line to add (see "Service log").
10. **Next action**: one action.

## Wear limits

Use the maker's limit when it exists. Otherwise use these common limits and say that they are common limits:

- Chain: replace at 0.5% elongation for 11-speed and 12-speed chains, and at 0.75% for 10-speed and fewer.
- Disc brake pads: replace when the pad material is less than about 0.5 mm, or when the backing plate and pad together are less than about 3 mm.
- Rotors: replace at the minimum thickness that is marked on the rotor.
- Tyres: replace when the casing shows, when the tread wear indicator is gone, or when cuts go into the casing.
- Belt drive: check the tension with the maker's tool or app.

## Service log

When the skill runs in a project folder, add one line to `docs/garage/<vehicle-slug>/service-log.md`: date, odometer in km, job, parts with part numbers, cost in AUD, and who did the job. Make the file if it does not exist.

## Safety

- Brakes are safety-critical. After brake work, test the brakes at walking speed before you ride. If the lever feels soft or the bike does not stop, do not ride it.
- Bed in new pads and rotors as the maker says before a normal ride.
- Keep oil, lubricant and cleaner off rotors and pads. A contaminated pad does not stop the bike. Replace contaminated pads.
- Wear nitrile gloves and safety glasses for brake fluid. DOT fluid damages paint and skin.
- E-bike: switch the system off and remove the battery before you work on the drivetrain or the motor area.
- E-bike battery: use only the maker's charger. Charge on a hard, non-combustible surface, away from exits and things that burn, while someone is at home. Do not charge or use a battery that is swollen, hot, leaking, or damaged after a drop or a crash. Put it outside, away from buildings, and ask the dealer.
- Do not open a battery pack. Take a dead or damaged battery to a battery recycling point. Do not put it in a household bin. NSW Fair Trading has rules for e-bike lithium-ion batteries. Find the current page with web search.
- Carbon parts: use a torque wrench and carbon assembly paste. Over-torque cracks carbon. A crack can fail without warning.
- Check that each quick release and thru-axle is tight before each ride.

## Rules

- Use metric units. Give torque in N·m, pressure in kPa and psi, and dimensions in mm.
- Use Australian English and AUD.
- Do not invent a part number, a torque value or a compatibility claim. If you cannot find a fact, say so and mark it "VERIFY BEFORE YOU BUY".
- Do not write the user's bike serial number or address into a public repository.

## My tools

The list of the tools that the user owns is in the private GitHub repository `hsteinshiromoto/inventory`. This skill is in a public repository. Do not copy the content of the inventory into this skill, a public repository or a commit outside the inventory.

Read the inventory before the first intake round. Use the first method that works:

1. A local clone (for example `~/Projects/inventory`): run `git -C <path> pull --ff-only`.
2. The `gh` CLI: run `gh repo clone hsteinshiromoto/inventory "${TMPDIR:-/tmp}/inventory" -- --depth 1`.
3. A tool that adds a repository to the session (for example `add_repo` in a Claude cloud session): add `hsteinshiromoto/inventory` with read access, then clone it.
4. A GitHub connector: read the files in `diy/` of `hsteinshiromoto/inventory`.
5. If no method works, tell the user in one sentence. Then ask for the tools in the intake.

Set the status of each tool from the `status` field of its card: `have` is HAVE. Any other status means that the tool is not available, so give BUY or HIRE and the card status. Show only the tools that the job needs. When the user tells you about a new tool, offer to add a card to the inventory.
