# Evil-eye brooch — mechanical prototype P0

This is an oversized, manually operated mechanism demonstrator, not a production-ready wearable. No physical prototype has been tested. Electronics, servo mount, pin-back, wiring, battery retention and ornamental frame are intentionally not installed in this first mechanical chassis. Do not wear it with exposed fasteners or fit a LiPo among moving parts.

## Files and regeneration

- `build.py`: editable CadQuery 2.8 solid CAD, exports individual STEP and STL files and CAD-derived previews.
- `parameters.json`: assumptions snapshot written by the generator. Edit the `P` dictionary in `build.py`; several construction dimensions are explicit in the source. Component envelopes are planning values only, not fitted cavities. Changing dimensions requires rerunning all checks.
- `stl/`: individual printable parts, millimetres; shared assembly coordinates. In your slicer orient each separately and drop it onto the bed.
- `mesh_retainer_1mm.dxf`: actual CAD retainer outline for optional 1 mm laser-cut sheet; compensate kerf at the machine and use the same mesh stack-up.
- `assembly_closed.step` / `assembly_open.step`: assembled inspection models.
- `step/`: corresponding editable solids for import into another CAD application.
- `validation.json`: actual computed dimensions, manifold checks and sweep results.
- `previews/`: assembled closed/open, open cutaway and exploded CAD renders. Mesh lines and eye paint colors are appearance annotations; woven mesh is supplied separately.

Run from this folder: `.venv/bin/python build.py`. Recreate environment with `python3 -m venv .venv` then `.venv/bin/pip install -r requirements.txt`.

## Mechanism decision

A helmet visor is possible only with a cover whose curvature and axis give clearance over the complete eye, then a pocket containing the complete rotated cover. A concentric spherical shell can rotate around a diameter into the rear hemisphere, but that consumes rear electronics space and requires a formed mesh shell, accurate side bearings and assembly around the eye. A shallow tilted flat mesh would sweep into the dome. We have not geometrically validated the proposed curved visor and do not claim it is impossible.

P0 instead rotates a **flat circular mesh shutter in its own plane**, about a pivot 25 mm above the eye center. The eye stays fixed. At 150° the cover center is (-12.5, 46.65) mm; its 22 mm radius clears the 23 mm aperture by approximately 3.30 mm in projection. An opaque upper bezel conceals it completely. The intermediate sideways excursion, not just the final position, determines the housing width.

The chassis is 82 × 102 × 28 mm, before screw heads. This exceeds the provisional jewelry footprint. It establishes a practical mesh capture and sweep before deciding whether to accept a larger ornate botanical surround or return to a more difficult compact curved visor. The present rectangular frame is a mechanism jig, not the final aesthetic design.

The output and input axes are (0,25) and (18,25) mm. Equal 8 mm cranks with an 18 mm coupler form a parallelogram. Both crank angles travel from 165° to 15°, staying 15° away from the collinear toggle configurations. Maintain this assembly branch; do not reverse the coupler. The printed input crank is a manual stand-in for a servo horn, not a universal servo adapter.

## Nonprinted hardware

- Fine woven polyester or stainless mesh, about 0.15–0.25 mm thick, cut as a 43–44 mm disk. Deburr metal mesh edges. No heat forming is required. Mesh must not sag more than the available eye clearance.
- Three M1.2 × approximately 4 mm self-tapping screws for the mesh retainer; 1.3 mm pilot holes and 1.7 mm clearance holes. Test in your material first. Tiny screws and this narrow clamp are better suited to resin or a well-tuned small FDM nozzle. As an alternative, tack the mesh and retainer with tiny adhesive dots away from sliding surfaces; allow full cure before testing.
- Two M3 countersunk pivot bolts with smooth bearing sections where possible, washers and rear locking nuts for the main pivots. Aim for a smooth bearing surface through the plastic rather than threaded steel rubbing on it. The main pivot heads must sit flush at or below z=8 in the modeled 6.4 mm diameter countersinks, so the coupler can pass above them at z=8.5. Finish these countersinks carefully; a proud main-pivot head will bind the mechanism. Axle lengths depend on head/nut choice; buy M3 × 25/30 mm and trim/space as needed. Housing pivot towers extend from z=-10 to +4, shutter bearing to z=8.
- Two M3 × approximately 8 mm low-profile screws, washers and locking nuts for coupler joints. Printed crank thickness 2 mm, nominal axial gap 0.5 mm, coupler thickness 2 mm. Use a thin 0.5 mm washer in that gap. Hardware above the coupler must finish below z=14; maximum head protrusion 2 mm (leaving 1.5 mm nominal clearance). Nut ends below the crank must clear the shutter. Verify the chosen hardware with the bezel off; hardware geometry was not included in the collision check.
- Six M3 × approximately 6–8 mm plastic-thread-forming screws: four for front bezel, two for eye mounting. Check screw engagement against the printed 2.5 mm pilot holes and avoid splitting bosses.
- PTFE/nylon washers, light dry lubricant compatible with the print material, optional thin brass shim washers. No lubricant on fabric/mesh or future microphone.
- Later: selected positional submicro servo with measured horn geometry and travel, XIAO ESP32S3 Sense, momentary button, LED, power switch, protected LiPo and suitable servo power supply with shared ground. Fit is unverified. Planning envelopes in `P` are **23 × 13 × 25 mm servo, 24 × 22 × 12 mm controller stack, 30 × 20 × 6 mm battery**, not manufacturer specifications. There is no validated packing arrangement for them in this chassis.

## Print and assemble

1. Print `clearance_coupon` and `test_tongue` first. Hole diameters left to right are 3.0, 3.2, 3.3, 3.4, 3.6 mm. Comb gaps left to right are 0.2, 0.3, 0.4, 0.5, 0.6 mm per side around the 3 mm tongue. Choose a free sliding fit, then adjust the source or drill/ream actual pivot holes. Nominal pivot holes are 3.3 mm for M3 hardware.
2. Print housing floor down with cavity up. Print front bezel flat. Print eye flat mounting surface down, dome up. Print rim flat at z=4.2 after dropping to bed; its upper crank creates a small bridge—use local supports only if needed, keeping bearings clean. Print retainer, input crank, coupler, spacers and coupons flat. Start at 0.12–0.16 mm layers and 3–4 perimeters. The narrow mesh retainer and tiny screw pilots may require resin or a 0.25 mm FDM nozzle. Avoid brittle resin for repeatedly flexed or loaded parts.
3. Remove supports and burrs. Dry fit axles and linkage before painting. Apply antique brass/gold finish to the frame and clamp; mask holes, bearing faces, screw seats and moving gaps. Paint the fixed eye concentric cobalt blue (outer radius 21 mm), white (radius 15), turquoise (radius 10), dark pupil (radius 5). The previews illustrate this paint scheme; the insert is one printable solid.
4. Fix eye to the two lower bosses. Clamp mesh between lower rim and retainer; clear mesh away from retainer screw holes. The model provides 0.25 mm separation for mesh thickness. Trim a matching small notch in the mesh around the upper pivot boss; the retainer already has this clearance notch. Trim all mesh tails flush; keep the aperture taut without warping the ring.
5. Assemble shutter on the left pivot and input crank on the right pivot. Main tower tops are z=4.0; rim underside is z=4.2. Provide a measured 0.2 mm thrust shim or adjust spacer/washer stack to maintain clearance. Input crank underside is z=6.0, requiring a 2 mm printed spacer above its tower. Print `pivot_spacer` once for this location and extras for experimentation. Fit the countersunk heads flush to the upper surface and place the retaining nuts behind the housing. Do not clamp the rotating plastic tightly with nuts; maintain free rotation and slight axial clearance.
6. In the closed position, the output crank pin lies left and slightly above its pivot (angle 165°). Input crank points the same way. Fit coupler above both cranks using 0.5 mm washers. Keep joint hardware low-profile and verify its underside clears the ring. Ensure all fasteners stay tight while the joints rotate freely.
7. **Manual operation:** leave front bezel off and move the input crank's extra finger tab through 150° clockwise, viewed from the front. Test gradually and never force a tight spot. Fully open shutter is concealed only after the bezel is installed; use the cutaway preview to understand its pocket. Remove bezel again for manual access. This P0 does not include an externally accessible control knob or automatic end stops. Mark closed/open angles on the jig and do not overtravel toward a toggle.
8. Fit the bezel only after repeated free manual sweeps and checks of screw heads (including their full swept paths), washer stacks and mesh sag. Reopen it for adjustment. Four front screws provide service access; install linkage before bezel. Test at least 50 slow manual cycles, inspect for rub marks and loose fasteners, then add a measured servo mount in a subsequent revision.

## Servo and smooth movement — next revision

No servo should be purchased on torque claims from this CAD. Measure the actual assembled breakaway force with a small spring scale at a known lever arm; torque = force × arm. Select a servo with margin at the actual regulated supply voltage, measured useful travel ≥150°, known case dimensions and a horn that can place the pin exactly 8 mm from its shaft. Replace the input crank with that horn and place the servo axis at (18,25); the servo body must be kept behind the moving plane, with a mount and shaft path designed for the chosen model. Check mounting screws, wire exits, torque and full travel again.

Initial commanded opening: 1 second, angle θ(t)=150°·(3u²−2u³), u=t/1s from 0 to 1, with clamped endpoints. This provides zero velocity at each endpoint; a positional hobby servo's own control loop still determines actual motion and noise. Record only after opening finishes and settles. Stop recording before beginning the reverse profile. Firmware and audio backend are deferred.

## Verification limits

See `validation.json` for the actual results. Checks cover valid CAD solids, closed positive-volume STL meshes, part bounds, sampled CAD intersections with fixed bodies, and full-open aperture clearance. Nominal axial eye-to-rim clearance is 2.2 mm; woven mesh clearance depends on tension and stack-up. This is a discrete 1° motion study, not a continuous collision proof. Fasteners, mesh sag, paint, tolerances, wear, forces, clothing interaction, servo performance and electronics fit require physical or subsequent CAD testing. Full-body component packing and an integrated wearable clasp remain open design work.
