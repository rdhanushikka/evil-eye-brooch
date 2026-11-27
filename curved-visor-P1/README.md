# P1 — integrated curved visor / botanical almond brooch

This revision answers the packaging question: the eye and curved mesh occupy the centre, the ESP32 Sense stack sits in the left wing, the servo in the right wing, and the protected battery sits behind a reserved visor cavity. The wide almond frame carries botanical relief. It is a CAD packaging and fabrication prototype, not a finished wearable or a verified shopping list.

**Read `validation.json` before printing. Any nonempty collision or hardware issue list requires correction. Hardware envelopes are simplified reference solids, not supplier-detail models. No physical tests have been performed.**

## Size and tradeoff

Default decorative body: **100 mm wide × 66 mm high**, rear lid at z=-34 mm, front plate at z=7…9 mm. Closed retainer apex is about z=12.3 mm; total body depth is therefore about **46.3 mm**, or about **50.3 mm including the assumed clasp**. Exact exported dimensions are recorded per part. This is a substantial statement brooch, exceeding the original 60–75 × 20–30 mm target.

The eye is 26 mm across; the front viewing aperture is 29.6 mm. This reduced eye size is deliberate. Increasing the eye requires a larger-radius visor, more depth and a new layout study. The curved visor removes P0's tall parking tower but does not eliminate the cover's volume. We have not established a slim, palm-sized integrated design. A smaller final device would likely need a different actuator, reduced electronics stack, smaller battery, or electronics worn separately.

The enclosure is printable polymer with antique-gold/brass paint, not a solid metal shell. The green controller, silver battery and dark servo in cutaway images are reference envelopes. Blue, white, turquoise and pupil colors are a paint map on the fixed eye insert. Ribs shown across the closed eye support actual woven mesh; they are part of the printable mechanism, not decoration invented by a rendering model.

## Mechanism and exact coordinate convention

Front is +Z, right is +X, top is +Y. The hinge axis runs horizontally along X through Y=0, Z=-6.5. Closed is 0°. Opening rotates the cap -180° about that axis, passing through the upper cavity at 90° and parking behind the eye at 180°.

The mesh is a spherical cap of nominal radius 17.95 mm and half-angle 65°. Six thin meridional ribs and a boundary ring support it. Six mesh gores are captured by a separate outer skeleton; use thread lacing around corresponding ribs and rings. A single flat woven disk cannot become a doubly curved cap without stretching, wrinkles or cuts. `mesh_gores_APPROXIMATE.dxf` is an approximate six-gore starting pattern with seam allowance, not an exact developable unfolding. Bias-cut soft woven polyester is the first trial; stainless mesh needs independent forming trials. `mesh_forming_mandrel.stl` provides the forming reference. Do not install a badly wrinkled cap and expect the servo to flatten it.

All nominal moving cap structure stays within a sphere of radius 18.8 mm about the hinge, except the side hubs/arms. A 20 mm spherical cavity reserves a nominal 1.2 mm radial gap. The fixed opaque eye backing is a 15.6 mm radius disk at z=-3…-1.8, inside the moving shell. It masks the parked mesh in frontal projection through the 14.8 mm radius aperture. Off-axis concealment is not certified; inspect the assembled piece at wearing angles and revise the aperture/backing if rear mesh becomes visible. Eye support runs along the hinge axis, not through the rear shell. A stainless 2 mm rod inserted from the left supports the fixed eye bridge; a small set screw locks the bridge to it. The rotating visor uses a separate right servo horn and left bearing. Keep the stationary eye rod and rotating right horn distinct; do not join them as a rotating axle.

The drive is coaxial, avoiding a linkage toggle. `horn_adapter` is a flat drilled interface to a purchased factory servo horn. No spline geometry is invented. Its two 1.6 mm holes at Y=±3.5 mm are trial holes for M1.4 fasteners; measure the horn and revise/drill this plate to suit. Servo shaft origin and horn stack are assumptions until measured.

## Where the hardware goes

| Item | CAD placement / envelope | Evidence and status |
|---|---|---|
| XIAO ESP32S3 Sense complete stack | Left wing, centre X=-30.5, Y=0; 21 × 17.8 × 15 mm, Z=-26…-11 | Vendor-published full-stack envelope; conservative even if camera is omitted. Detailed microphone, USB and SD feature origins must be measured. |
| microSD and microphone | On the Sense expansion board, inside that envelope | Not separate large modules. SD extraction reserve lies toward +Y provisionally; board can be lifted out for service. |
| Servo | Right wing, X=24…41.3, Y=±4.15, Z=-22.5…-2.5 | FS0307-sized 17.3 × 8.3 × 20 mm case, oriented shaft along X. Tabs, output origin and horn are assumptions, not exact vendor features. |
| Protected LiPo | Rear centre, 36 × 29 × 4.75 mm, Z=-31.5…-26.75 | Adafruit 1578 size reference. 0.5 mm support-foam allowance over lid; verify actual pouch/protection dimensions and connector. |
| Battery connector | Rear upper centre | 8 × 6 × 4.5 mm assumed block, separate from pouch. Lead exit notch in battery fence. |
| 5 V servo boost regulator | Above controller, X=-34, Y=0, Z=-7…-4 | Pololu U1V11F5 15 × 12 × 3 mm size reference. Current/thermal compatibility has not been established for the chosen servo. |
| Decoupling capacitor | Left upper wing | 6 mm diameter × 7 mm height assumption, not an electrical value recommendation. |
| Momentary record button | Right front, X=28, Y=12 | 6 × 6 × 4 mm assumed switch with printable cap. Match force/travel after selecting switch. |
| Power switch | Left lower front, X=-28, Y=-14 | 8 × 4 × 4 mm assumption; actuator slot in front. |
| Record LED | Left upper front, X=-28, Y=14 | 3 mm lens assumption and opening. LED resistor lives in wiring space; not a finished circuit. |
| Antenna | Upper rim, X=±10, Y=21…29, Z=-12…-10 | 20 × 8 × 2 mm planning envelope; actual supplied antenna must be measured. Keep rear antenna window unpainted/nonmetallic. |
| Brooch clasp | Outside rear lid | 30 × 6 × 4 mm assumed commercial pin-back. Mounting and garment load still require testing. |

The camera is not needed for journaling, but the 15 mm full Sense-stack envelope is deliberately retained until the actual camera-free stack is measured. Electronics are solid packing envelopes; internal PCB/component overlap within each envelope is not a separate collision. Factory horn/shaft/tab reference solids intentionally overlap their parent servo interface. Wires are not modeled as a complete routed harness: peripheral paths, a battery lead exit and assembly slack are reserved conceptually. Verify bend radii and solder/connector protrusions on the bench; do not route wires through the spherical keepout.

## Sources checked for this revision

- Seeed full Sense stack size and onboard functions: https://www.seeedstudio.com/XIAO-ESP32S3-Sense-p-5639.html and https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/
- Sense SD expansion board: https://wiki.seeedstudio.com/xiao_esp32s3_sense_filesystem/
- Servo case size/reference and travel caveat: https://www.pololu.com/product/3420 and its linked manufacturer drawing. Pololu states about 120° normal operation; its expanded 180° test is **not a manufacturer guarantee**. Do not force the shaft or assume an arbitrary FS0307 meets this design's 180° requirement. This remains an actuator-selection dependency.
- Protected 500 mAh cell size: https://www.adafruit.com/product/1578
- Boost regulator size: https://www.pololu.com/product/2562

These parts are packaging references, not a claim that the complete electrical system has been selected. Confirm a positional 180° servo with matching dimensions, useful torque at the chosen voltage, measured shaft origin and a factory horn before finalizing the drive cradle.

## Deliverables

- `parameters.json`: editable primary dimensions. `build.py` reads it; delete nothing to change configuration. Secondary feature locations remain explicit in source and need checking after major resizing.
- `build.py` / `render.py`: editable CadQuery source and CAD triangle renderer. Run `../.venv/bin/python build.py` from this folder, or use absolute paths. Requires the pinned `requirements.txt`. For a standalone extraction, create `.venv`, install with `.venv/bin/pip install -r requirements.txt`, then run `.venv/bin/python build.py`.
- `stl/`: 18 individual printable parts. Slicer units mm; parts keep assembly coordinates—orient separately and drop each to the bed.
- `step/`: corresponding CAD solids.
- `fit_dummies/`: optional sacrificial controller, servo and battery size blocks for an unpowered packing trial; these are not functional parts.
- `hardware_step/`: separate **nonprintable reference** envelopes for purchased hardware.
- `assembly_closed.step`, `assembly_open.step`: complete powered-layout assembly with reference hardware.
- `motion_and_service_keepouts.step`: spherical motion cavity and provisional service reserves.
- `previews/`: actual CAD closed/open, side, section, exploded and hardware rear cutaway images. Mesh and paint appearance are annotations.
- `mesh_gores_APPROXIMATE.dxf`: initial mesh cutting pattern; cut a fabric sample before laser use. Confirm material suitability with the laser operator.
- `validation.json`: generated mesh validity, bounds, motion and packing results; read actual outcomes, not just this guide.

## Print and assembly order

1. Print `clearance_coupon` and `test_tongue`. Four holes left-to-right: 2.0 / 2.15 / 2.3 / 2.45 mm. Four sliding slots left-to-right: 0.2 / 0.3 / 0.4 / 0.5 mm per side around a 2 mm tongue. Select a free bearing fit for the measured steel rod. Default hole is 2.3 mm.
2. Print a visor cage, retainer and forming mandrel before the whole enclosure. The curved cage/retainer are thin, support-sensitive parts: tough resin or a tuned 0.25 mm FDM nozzle is preferable. Orient cap axis tilted 25–40°, support the rib undersides lightly, keep supports off mesh seating surfaces and bearing bores. Ream bores after curing/printing. The forming mandrel prints flat base down with dome up.
3. Form six bias-cut mesh gores on the mandrel, trim seams under ribs, dry-fit with outer retainer, and lace matching ribs/rings with fine polyester thread. Do not fill clearance with glue blobs. Nominal radial gap is 0.3 mm for approximately 0.2 mm mesh plus assembly allowance. Check that no mesh or thread projects beyond the intended shell envelope.
4. Print housing rear opening down, front up; the upper spherical cavity is a large overhang and may need removable internal support. Rear access permits support removal. Print rear lid flat with battery fence up. Print front plate flat. The botanical overlay has a planar underside at the front-plate surface; print that underside down and bond it to the face after clean-up. Its relief is thin, so tough resin or a small nozzle is preferable. Print eye flat underside down, curved face up. Print backing, bridge, shelves and coupons on their largest flat faces. Print horn adapter/manual lever flat in their YZ plane (rotate 90° in slicer); print manual bearing stand with its base down. Use 0.12–0.16 mm layers and 3–4 perimeters as a trial, not a strength certification.
5. Insert bridge and eye backing through the open rear. Slide a deburred 2 mm steel rod from the left bearing into the bridge bore; lock the bridge with the small set screw. Fasten backing to the two bridge pads using two low-profile M1.6 × approximately 3 mm screws in the modeled pilot holes. The eye underside has 3.6 mm diameter head pockets; check head height before bonding. Bond the eye insert onto backing after aligning it. Paint concentric radii 13 / 9.3 / 6.3 / 3.2 mm, outer cobalt → white → turquoise → dark pupil.
6. Insert the completed mesh cap from the rear **before** the battery and controller. Fit left pivot on the stationary rod with a thin thrust washer. Fit right horn adapter without tightening a misaligned servo into place. The front and rear access are removable, but the cap will not pass through the small front viewing window.
7. For manual tests, omit the servo, factory horn and servo cradle. Use `manual_lever` and `manual_bearing_stand` in the right bay with a separate M2 axle. Clamp or tack the manual stand to the shell for the bench test; its base position is a jig placement, not a validated fastening pattern. Move cap slowly from 0° through 90° to 180°. Leave housing rear open, controls accessible, and mark endpoints. There are no validated mechanical stops; never overtravel. Do not back-drive an installed servo.
8. Only after repeated free manual movement, fit the measured servo and factory horn, revise the adapter holes as needed, and strap the servo into its cradle. Use foam/shims to establish the measured shaft axis; the default shelf is an adjustable strap fixture, not a precision servo mount. A servo unable to reach 180° must be replaced or the drive redesigned; do not expand pulses until it strains.
9. Install controller cradle/stack and boost board in the left bay, capacitor in its upper pocket, and controls through the front plate. Retain boards with thin nonconductive straps/foam rather than drilling the PCBs. Add adhesive/strap anchors where measured. Recheck cable clearance through all cap positions. Install battery on the padded rear lid last. Its fence locates it loosely; retain with a removable nonconductive strap, no compression fit or screws through the pouch region.
10. Attach front and rear plates with eight M2.5 × approximately 6–8 mm plastic-compatible screws in the four peripheral boss positions (four screws per side). Pilot holes are 2.3 mm and lid clearances 2.7 mm; test screw/material fit. Bond decorative overlay to the front, keeping screw paths accessible. Attach the commercial pin-back to the lid only after testing the lid and garment load; its pictured block is not a validated clasp attachment. Remove rear lid and release controller strap for USB/SD service; there is no claimed usable fixed USB socket through the pointed side wall.

Acoustic access and antenna details need the physical board. Rear vent positions, if present, are provisional; align them after inspecting the microphone orientation. An enclosed mic with no sound path will record poorly. Keep the rear antenna window free of metallic paint; RF performance still needs testing. The front button/LED/switch positions are explicit trial placements, not complete electronics specifications.

## Hardware and control checklist for the bench

- 2 mm steel rod, approximately 40 mm long for the fixed eye support; separate M2 axle for manual right bearing; thin thrust washers, retaining collars/clips selected after fit tests.
- Two M1.6 screws for backing and a small M2 bridge locking set screw; two M1.4 screws/nuts for trial horn flange; eight M2.5 shell screws. Measure lengths against your print and prevent any head or nut entering moving-shell clearance. Full fastener solids are not modeled.
- Fine flexible woven mesh and polyester lacing thread; nonconductive straps and 0.5–1 mm foam/shim material; polymer-safe finishing adhesive.
- Selected protected LiPo, ESP32S3 Sense stack, verified 180° servo, power regulation/decoupling, switch, LED/resistor and momentary button. The boost converter is a size reference; measure servo peak current and verify supply behavior under real load before powered operation. Servo power and controller share ground; do not assume the controller's 3.3 V output powers the motor.
- Initial motion profile: 180° × (3u²−2u³), u=0…1 over approximately 1 second, then a settling interval. Open first, then start recording; stop recording first, then close. No firmware/backend is supplied here.

## Verification boundaries

The builder checks valid B-rep solids; watertight positive-volume STL meshes; part extents; moving cage/retainer/adapter against fixed modeled geometry and component envelopes at 2° samples; selected fixed packing checks; cage/retainer separation, alternative manual mode at 5° samples, and nominal radial cavity gap. Read the generated report for exclusions. Contact surfaces and mating interfaces intentionally touch; simplified supplier envelopes cannot establish exact screw access or electrical connections.

This is not a continuous collision proof or a physical test. Actual mesh sag/seams/lacing, fastener heads, print distortion, paint thickness, wire loops, bearing friction, torque, audio, radio, power integrity, battery expansion and clasp strength must be tested. Perform at least 50 slow manual cycles with witness marks before adding power; stop at any tight spot. The final acceptance decision is a measured assembly, not a attractive rendering.
