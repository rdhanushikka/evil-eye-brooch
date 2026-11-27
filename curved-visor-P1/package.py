"""Validate delivered STL files, create a CAD contact sheet and package P1. Run after build.py."""
from pathlib import Path
import json,hashlib,zipfile
import trimesh
from PIL import Image,ImageDraw
p=Path(__file__).resolve().parent
r=json.loads((p/'validation.json').read_text());mo=r['motion']
assert (p/'validation.json').stat().st_mtime>=(p/'build.py').stat().st_mtime,'Rebuild CAD after source changes'
for name,v in r['parts'].items():
 m=trimesh.load_mesh(p/'stl'/f'{name}.stl')
 assert m.is_watertight and m.volume>0 and len(m.split())==1,name
assert not mo['collisions'] and not mo['fixed_hardware_issues'] and not mo['manual_mode_collisions']
assert mo['closed_cage_retainer_overlap_mm3']<1e-5 and mo['ornament_front_overlap_mm3']<1e-5
ims=[Image.open(p/'previews'/f'{n}.png').convert('RGB') for n in ['closed','open','hardware_rear_cutaway','visor_side_cutaway']]
canvas=Image.new('RGB',(1600,1650),'#f6f6f6');draw=ImageDraw.Draw(canvas)
draw.text((25,18),'P1 CURVED VISOR | actual CAD | 100 x 66 x ~46.3 mm before clasp | untested physical prototype',fill='#222222')
for i,im in enumerate(ims):canvas.paste(im.resize((800,800)),((i%2)*800,50+(i//2)*800))
canvas.save(p/'previews'/'overview.png')
summary=f'''# Generated validation summary

- {len(r['parts'])} mechanical STL files: watertight, positive volume, one connected body each.
- {len(r['hardware'])} purchased-hardware/reference envelopes exported separately as STEP.
- Powered-layout sweep: 0–180 degrees at 2-degree samples; no detected modeled collisions.
- Alternative manual lever: 0–180 degrees at 5-degree samples; no detected modeled collisions.
- Listed fixed hardware packing checks: no detected intersections.
- Cage/retainer overlap: {mo['closed_cage_retainer_overlap_mm3']} mm³.
- Ornamental overlay/front-plate overlap: {mo['ornament_front_overlap_mm3']} mm³; overlay underside is planar.
- Nominal cavity radial gap: {mo['nominal_cavity_radial_gap_mm']:.2f} mm.
- Nominal radial mesh clamp gap: {mo['nominal_radial_clamp_gap_mm']:.2f} mm.
- Closed overall assembly bounds, including assumed clasp: {r['assembly_bounds_mm']['closed']} mm.

These are computational checks, not physical tests. They exclude real mesh sag/lacing, full fastener geometry, a routed harness, exact supplier detail, print tolerances and powered performance. Servo fit/travel and board feature origins remain unconfirmed. Read README.md and validation.json before fabrication.
'''
(p/'VALIDATION_SUMMARY.md').write_text(summary)
files=[f for f in sorted(p.rglob('*')) if f.is_file() and not any(t.startswith('.') or t=='__pycache__' for t in f.relative_to(p).parts) and f.suffix!='.zip' and f.name!='SHA256SUMS.txt']
(p/'SHA256SUMS.txt').write_text('\n'.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(p)) for f in files)+'\n')
archive=p.parent/'evil-eye-brooch-curved-P1.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+[p/'SHA256SUMS.txt']:z.write(f,Path(p.name)/f.relative_to(p))
print(f'Packaged {len(files)+1} files: {archive} ({archive.stat().st_size} bytes)')
