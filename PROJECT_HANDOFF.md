# Interactive Evil-Eye Brooch — Project Handoff

## Project goal

A wearable evil-eye talisman that records voice journal entries. Pressing a button should open a real mesh cover, then begin recording; pressing again should stop recording before the cover closes. The current work focuses on physical design, mechanisms, CAD, and fabrication. Firmware, recording integration, and speech-to-text remain future work.

## Current CAD concept

The latest detailed CAD is **P1: ornate almond frame with a curved, pivoting mesh visor**. The eye is fixed and uses concentric cobalt blue, white, turquoise, and dark pupil colors. The visor rotates around side pivots, passes through an upper pocket, and parks behind the eye. The housing places the XIAO ESP32S3 Sense stack in one side wing, a servo reference envelope in the other, and a protected LiPo envelope behind the visor cavity.

**Nominal size:** 100 × 66 mm across, approximately 46.3 mm deep before the assumed clasp and approximately 50.3 mm including it. This is a large prototype and exceeds the earlier 30 mm depth target. The compact version has not been established.

The design is a CAD/fabrication prototype, not a finished or physically validated wearable. The motion and packing checks are computational samples using simplified hardware envelopes. The selected servo, complete board feature positions, wiring, battery, fasteners, mesh behavior, clasp, comfort, and actual print tolerances still need bench verification.

## CAD and fabrication files

The P1 source and outputs are under [`curved-visor-P1/`](curved-visor-P1/):

- `build.py`, `parameters.json`: editable parametric CAD source and parameters.
- `stl/`: separate printable prototype parts, including `housing.stl`, `curved_visor_cage.stl`, `curved_mesh_retainer.stl`, `clearance_coupon.stl`, and `test_tongue.stl`.
- `step/`: editable solid exports for mechanical parts.
- `assembly_open.step`, `assembly_closed.step`: CAD assembly states.
- `previews/`: rendered open, closed, exploded, side, and hardware cutaway views.
- `mesh_gores_APPROXIMATE.dxf`: approximate six-gore pattern for a fabric sample; not a validated final mesh pattern.
- `DESIGN_REVIEW.md`, `BUILD_PLAN.md`, `VALIDATION_SUMMARY.md`, `validation.json`: assumptions, assembly sequence, and computational checks.

A prior P0 prototype and additional source files are also present in the project folder; P1 is the latest detailed integrated layout.

## Immediate print status

Bambu Studio showed a floating-region warning for `curved_visor_cage.stl` in the user’s current orientation. Do not print that visor in an orientation that still triggers the warning. The housing STL is hollow, though a top-down sliced preview can make it appear solid; inspect its layers and orient it with its broad rear face on the bed. The user exported `eye.gcode.3mf`; the exact plate contents and final slicer settings should be checked before starting the print.

For urgent prototyping, print only parts that slice without warnings and inspect their first layers. The clearance coupon is a low-cost fit test; the P1 build notes recommend printing and checking it before committing to mechanism parts.

## Laser cutting

The included DXF is an approximate pattern for cutting soft fabric mesh gores. Test it with inexpensive material and form it on the mandrel before using final mesh. The front decoration currently has an STL, not a validated laser-cut layout. Confirm all materials with the Makerlab operator; never laser cut PVC or vinyl.

## Hardware context

- Ordered controller: Seeed Studio XIAO ESP32S3 Sense, with microphone and microSD slot.
- Servo model and actual 180° usable travel remain unconfirmed; the CAD servo is a size reference.
- Protected LiPo size and connector, regulator/power details, switch, button, LED, wiring, and clasp must be measured/selected.
- Servo power needs a suitable supply and shared ground with the controller. Do not power the servo from the board’s 3.3 V output.

## Recommended next steps

1. Confirm the exact printed plate parts and orientation in Bambu Studio; resolve slicer warnings before printing.
2. Print and measure the clearance coupon; adjust fit parameters as needed.
3. Print the visor cage, retainer, and mandrel in a slicer-validated orientation; form and attach sample mesh.
4. Manually cycle the mechanism slowly through its full travel before installing a servo.
5. Measure the purchased controller, battery, servo, connectors, and wires; revise the CAD around real parts.
6. Test the clasp and garment support before wearing the assembled prototype.

## Evidence boundaries

CAD mesh validity, sampled motion clearances, and reference-envelope packing are computational checks only. No physical movement, powered servo operation, audio recording, battery safety, or wearable strength tests have been completed.
