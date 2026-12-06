---
name: "car-maintenance"
description: "Plan a DIY car maintenance or repair job in NSW (oil and filter, air and cabin filters, wipers, bulbs, 12 V battery, tyres and wheel rotation, fluids, brake pads, spark plugs, fuses): specifications from the manual, parts by vehicle, tools, torque, safety, workshop-only check, steps, time, AUD cost, suppliers, service log."
---

# Car maintenance (DIY, NSW)

Use this skill when the user asks to service, repair or replace a part on a car.
Examples: change the oil and filter, replace the cabin filter, replace wiper blades or a bulb, replace the 12 V battery, rotate the wheels, top up the coolant, replace brake pads, replace spark plugs, find a blown fuse.

Write in ASD-STE100 Simplified Technical English. Use active voice and short sentences. Use one instruction for each sentence. Keep all safety conditions.

## Scope

- In scope: scheduled service items, filters, fluids, wipers, bulbs, the 12 V battery, tyres and wheels, brake pads and rotors, spark plugs, fuses, and simple fault finding with an OBD-II reader.
- Workshop only: airbags and the SRS, the high-voltage system of a hybrid or an electric vehicle (orange cables), air-conditioning refrigerant, wheel alignment, timing belts and chains, the fuel system, structural or crash repairs, and the annual safety inspection (pink slip). Mark these "WORKSHOP ONLY" and give the reason.
- Brake hydraulics (brake fluid change, calipers, brake lines) are DIY only for a user with experience and the right tools. Otherwise mark them "WORKSHOP RECOMMENDED".

## Workflow

1. Identify the job and the car (see "Car facts").
2. Read the inventory of the user's tools (see "My tools").
3. Do the intake as a grill-me interview (see "Intake"). Do not give the lists before the user confirms the job details.
4. Do the NSW check (see "NSW rules and warranty").
5. Find the specifications and the parts (see "Research").
6. Give the output (see "Output").

## Car facts

- Make, model, year, variant or trim, and body type.
- Engine: petrol, diesel, hybrid, plug-in hybrid or electric. Engine code and size.
- Transmission and drive: manual, automatic, CVT, dual-clutch. FWD, RWD or AWD.
- Odometer reading in km, and the last service date and km.
- Whether the car is under the new-car warranty or an extended warranty.

Parts lookup sites can use the registration plate or the VIN. Use them in the session only. Do not write the plate or the VIN into a public repository.

## Intake

Use the grill-me method for the intake. Load the `anthropic-skills:grill-me` skill with the Skill tool and follow it. If that skill is not available, use the rules below. The rules below also adapt grill-me to this job.

- Make a design tree of the job details. Each answer can open new questions. Example: "brake pads" opens "front or rear", "electric parking brake" and "rotor thickness".
- Ask in rounds. In each round, ask all the questions whose prerequisites are settled.
- Use this format for each question:

  ❓ **Q1** - **<title>**: <question, with the choices>

  ➡️ <your recommended answer>

- Word each question so that "yes" accepts your recommended answer. If only the user can know the answer, write "No default. Tell me <the fact>."
- Find facts yourself. When the user gives the car model, find the oil specification, the capacity and the filter part numbers. Then ask the user to confirm them.
- Ask for photos: the part, its label, the engine bay, the warning light on the dash, the tyre sidewall.
- Restate the settled details at the start of each round in one short list.
- End each round with the next action, for example "Reply with your answers, for example '1 yes 2 front 3 no'".
- The intake is complete when no open questions remain. Show a short summary and ask the user to confirm it.
- If the user says "give me the list now", stop the interview. Mark each assumption "VERIFY BEFORE YOU BUY".

Put these questions in the first round if the answer is not known:

1. Which car (make, model, year, variant, engine)?
2. What is the symptom or the job? For a warning light, which light, and is it steady or flashing?
3. Is the car under warranty?
4. Where will the user do the job? (A level, hard surface is necessary to lift a car. Strata by-laws can stop car repairs in a car park.)
5. Which tools for this job does the user have that are not in the inventory?

## NSW rules and warranty

- Work on your own car is legal. Repair of other people's cars for money needs a motor vehicle repairer licence from NSW Fair Trading.
- A modification can need certification before the car is legal on the road. Mark it "CHECK WITH TRANSPORT FOR NSW".
- Air-conditioning refrigerant work needs an ARCtick licence.
- Warranty: under the Australian Consumer Law, the owner does not have to service the car at the dealer. The service must follow the maker's schedule, with parts and fluids that meet the maker's specification. Tell the user to read the warranty terms, keep each receipt, and write each service in the service log. If a DIY job is done wrong and causes damage, the maker can refuse a claim for that damage. Give the ACCC page on car servicing and warranties. Find the current link with web search.

## Research

- Find the specifications in the owner's manual first. Most makers publish it on their Australian website. Use a workshop manual when the owner's manual does not have the fact.
- For oil, give the viscosity, the standard (API, ACEA or ILSAC, as the manual says), and the capacity with the filter.
- Give the torque for each bolt in N·m from the manual. Do not give a torque from memory. If you cannot find it, say so. Wheel nut torque is in the owner's manual of most cars.
- Find the parts by the car with web search. Use Australian suppliers. Examples: Repco, Supercheap Auto, Autobarn, Burson Auto Parts, and the dealer's parts department. Give the part number and check that it fits the exact variant. Mark all prices "estimate, checked <date>".
- For an OBD-II fault code, give the meaning, the common causes for this car, and the checks in order from cheap to expensive. A code shows the system, not always the failed part.

## Output

Give the result as a chat reply by default. The user reads it on a phone. Use short lists, not wide tables. Make a document only when the user asks for one.

Use this order:

1. **Workshop only**: only if the job has a "WORKSHOP ONLY" or "WORKSHOP RECOMMENDED" part.
2. **Tools**: item, size, and the status "HAVE", "BUY" or "HIRE" from the inventory. Include the lifting gear (jack and axle stands rated for the car's weight) when the job lifts the car.
3. **Parts and fluids**: each part with the part number, specification, quantity, price and supplier.
4. **Torque table**: each bolt, the value in N·m and the source.
5. **Safety**: the hazards for this job and how to control them.
6. **Steps**: short numbered steps. One instruction for each step.
7. **Test**: the checks before the car goes on the road.
8. **Disposal**: where the old oil, filters, coolant and batteries go.
9. **Time and cost**: time in minutes, cost in AUD, and the workshop cost for comparison.
10. **Service log entry**: one line to add (see "Service log").
11. **Next action**: one action.

## Service log

When the skill runs in a project folder, add one line to `docs/garage/<vehicle-slug>/service-log.md`: date, odometer in km, job, parts with part numbers, fluids with their specifications, cost in AUD, and who did the job. Make the file if it does not exist. Keep the receipts with the log.

## Safety

- Never work under a car that only a jack holds. Put the car on axle stands that are rated for its weight, on a level, hard surface. Chock the wheels that stay on the ground.
- Use the lift points in the owner's manual.
- Let the engine cool before you open the cooling system or drain the oil. Never open a hot radiator cap. Hot coolant under pressure causes burns.
- 12 V battery: wear safety glasses. Disconnect the negative terminal first and connect it last. Do not let a tool touch both terminals. Some cars need the radio code or a battery registration after a battery change. Check the manual.
- Hybrid and electric vehicles: do not touch or disconnect orange high-voltage cables or parts. Follow the manual for 12 V work on these cars.
- Brakes are safety-critical. After brake work, pump the pedal until it is firm before the car moves. Test the brakes at low speed in a safe place. Bed in new pads as the maker says.
- Wheels: tighten wheel nuts with a torque wrench, in a star pattern, to the manual value. Check the torque again after 50 km to 100 km.
- Brake fluid damages paint and skin. Wear nitrile gloves.
- Petrol vapour can ignite. Do not smoke or use an open flame near the car.
- Disposal: take used oil, filters, coolant and old batteries to a Community Recycling Centre or a parts shop that accepts them. Do not pour oil or coolant into a drain or onto the ground.

## Rules

- Use metric units. Give torque in N·m, pressure in kPa and psi, and capacity in L.
- Use Australian English and AUD.
- Do not invent a part number, a torque value or a fluid specification. If you cannot find a fact, say so and mark it "VERIFY BEFORE YOU BUY".
- Do not write the user's registration plate, VIN or address into a public repository.

## My tools

The list of the tools that the user owns is in the private GitHub repository `hsteinshiromoto/inventory`. This skill is in a public repository. Do not copy the content of the inventory into this skill, a public repository or a commit outside the inventory.

Read the inventory before the first intake round. Use the first method that works:

1. A local clone (for example `~/Projects/inventory`): run `git -C <path> pull --ff-only`.
2. The `gh` CLI: run `gh repo clone hsteinshiromoto/inventory "${TMPDIR:-/tmp}/inventory" -- --depth 1`.
3. A tool that adds a repository to the session (for example `add_repo` in a Claude cloud session): add `hsteinshiromoto/inventory` with read access, then clone it.
4. A GitHub connector: read the files in `diy/` of `hsteinshiromoto/inventory`.
5. If no method works, tell the user in one sentence. Then ask for the tools in the intake.

Set the status of each tool from the `status` field of its card: `have` is HAVE. Any other status means that the tool is not available, so give BUY or HIRE and the card status. Show only the tools that the job needs. When the user tells you about a new tool, offer to add a card to the inventory.
