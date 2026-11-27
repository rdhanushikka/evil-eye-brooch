# P1 review — start here

The files contain an integrated mechanical layout with an ornate almond front, a genuinely moving curved mesh cap, hardware packing envelopes, service access and manual test parts. All previews derive from CAD. This is not the earlier AI appearance concept.

**Default size: 100 × 66 × approximately 46.3 mm before the clasp.** The large depth is the honest result of a formed curved cover, conservative Sense-stack allowance and rear battery. Shrinking this is further engineering work, not a cosmetic change.

## Read the assembly from the front

![Closed CAD](previews/closed.png)

![Open CAD](previews/open.png)

The cap rotates 180° around its horizontal side pivots and parks behind the fixed eye and opaque backing. Its 90° position occupies the upper spherical pocket. The front decoration stays fixed.

![Motion section](previews/visor_side_cutaway.png)

## Hardware placement

![Rear cutaway with labeled hardware](previews/hardware_rear_cutaway.png)

Viewed from the FRONT, the Sense controller/SD/mic are in the left wing; the servo is in the right wing. They appear mirrored in the rear view. The battery is central and behind the visor's cavity, not inside its travel. The boost board sits above the controller. Connectors, antenna, capacitor, button, power switch and recording LED have separate reference models. The shell has rear loading/service access and removable component cradles. It is not a finished routed wiring harness.

![Exploded CAD](previews/exploded.png)

## First physical trial

Print the clearance coupon and a visor/retainer/mandrel set first. Form mesh gores and check a free manual sweep before committing to the whole decorated chassis. Optional `fit_dummies/` blocks let you test component packing without using a real battery.

Read `README.md` for hardware assumptions, assembly, orientations and sourced dimensions. Follow `BUILD_PLAN.md` in order. Check `validation.json` for actual exported results. Any collision list must be empty before treating a configuration as the provided reference build.

## Decisions still requiring measured hardware

- Positional servo with verified 180° useful travel, torque and matched shaft/horn geometry. FS0307 supplies a small-case reference only; nominal travel is around 120° and expanded travel is not guaranteed.
- Actual Sense-stack microphone/SD/USB orientation and acoustic path.
- Battery and connector stock dimensions, lead exit and slack.
- Fasteners, washer stacks, mesh seams/lacing, wire routing, print tolerances and physical forces.
- Clasp attachment, total mass, garment support and comfort.

No physical tests, powered motion tests, recording software or backend implementation are included.
