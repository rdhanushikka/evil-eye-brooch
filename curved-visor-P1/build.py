"""P1 integrated curved visor. Millimetres. Parametric packaging prototype, not vendor-detail CAD."""
from pathlib import Path
import json, math, itertools
import cadquery as cq
import trimesh
import numpy as np
ROOT=Path(__file__).parent
for d in ['stl','step','hardware_step','previews']: (ROOT/d).mkdir(exist_ok=True)
DEFAULT=dict(width=100.,height=66.,back_z=-34.,split_z=-32.,front_base_z=7.,front_top_z=9.,wall=2.,eye_radius=13.,eye_apex=3.,pivot_z=-6.5,mesh_radius=17.95,visor_inner=16.9,visor_outer=17.8,retainer_inner=18.1,retainer_outer=18.8,cap_degrees=65.,cavity_radius=20.,aperture_radius=14.8,open_degrees=180,servo_case=[17.3,8.3,20.],controller=[21.,17.8,15.],battery=[36.,29.,4.75],servo_travel_required=180,shaft_diameter=2.,bearing_hole=2.3)
config=ROOT/'parameters.json'
if not config.exists():config.write_text(json.dumps(DEFAULT,indent=2))
P=DEFAULT|json.loads(config.read_text());CZ=P['pivot_z'];A=P['width']/2;B=P['height']/2

def vol(s):return sum(t.Volume() for t in s.val().Solids())
def box(x,y,z,w,h,d):return cq.Workplane('XY').workplane(offset=z).center(x,y).rect(w,h).extrude(d)
def disk(x,y,z,r,h):return cq.Workplane('XY').workplane(offset=z).center(x,y).circle(r).extrude(h)
def cx(x,y,z,r,length):return cq.Workplane('YZ',origin=(x,y,z)).circle(r).extrude(length)
def hole(s,x,y,r,z=-50,h=80):return s.cut(disk(x,y,z,r,h))
def bar3(a,b,r):
 a,b=cq.Vector(*a),cq.Vector(*b);v=b-a
 return cq.Workplane().newObject([cq.Solid.makeCylinder(r,v.Length,a,v.normalized())]).union(cq.Workplane().sphere(r).translate(a.toTuple())).union(cq.Workplane().sphere(r).translate(b.toTuple()))
def lens(z,h,inset=0):
 a=A-inset;b=B-inset;rr=(a*a+b*b)/(2*b);off=rr-b
 # Two circular arcs form a pointed almond; avoids tangent Boolean seams.
 return cq.Workplane('XY').workplane(offset=z).moveTo(-a,0).threePointArc((0,b),(a,0)).threePointArc((0,-b),(-a,0)).close().extrude(h)
def rotate(s,deg):return s.rotate((0,0,CZ),(1,0,CZ),-deg)
def radial_band(r0,r1,t0,t1):
 ts=np.linspace(math.radians(t0),math.radians(t1),18)
 pts=[(r1*math.sin(t),CZ+r1*math.cos(t)) for t in ts]+[(r0*math.sin(t),CZ+r0*math.cos(t)) for t in ts[::-1]]
 return cq.Workplane('XZ').polyline(pts).close().revolve(360,(0,CZ),(0,CZ+1))
def rib(r0,r1,phi,tmax=63):
 ts=np.linspace(0,math.radians(tmax),26)
 pts=[(r1*math.sin(t),CZ+r1*math.cos(t)) for t in ts]+[(r0*math.sin(t),CZ+r0*math.cos(t)) for t in ts[::-1]]
 return cq.Workplane('XZ').polyline(pts).close().extrude(.5,both=True).rotate((0,0,CZ),(0,0,CZ+1),phi)
# Back-loadable shell and removable front; sphere reserve is the full orientation-independent keepout.
keepout=cq.Workplane().sphere(P['cavity_radius']).translate((0,0,CZ))
body=lens(P['split_z'],P['front_base_z']-P['split_z']).cut(lens(P['split_z']-.1,P['front_base_z']-P['split_z']-1.8,inset=P['wall']))
body=body.cut(keepout).cut(disk(0,0,-10,P['aperture_radius'],25))
front=lens(P['front_base_z'],2).cut(disk(0,0,5,P['aperture_radius'],8)).cut(keepout)
back=lens(P['back_z'],2)
# Four peripheral bosses, clear of sphere, boards and battery. Front and rear screws use same pilot bores.
mounts=[(-29,21),(29,21),(-29,-21),(29,-21)]
for x,y in mounts:
 body=body.union(disk(x,y,-32,3,39));body=hole(body,x,y,1.15)
 front=hole(front,x,y,1.35);back=hole(back,x,y,1.35)
# Left bearing pocket; rotating right hub is supported by the servo's own shaft in the powered layout.
left_support=box(-23.3,0,CZ,3.4,8,7-CZ).union(cx(-25,0,CZ,3.8,3.4))
left_support=left_support.cut(cx(-26,0,CZ,P['bearing_hole']/2,8))
body=body.union(left_support)
# Fixed eye bridge is carried by a left-entering steel axle along the visor rotation axis.
# No rear support posts are allowed to pierce the parked spherical shell.
bridge=box(0,0,CZ-2,30,5,4).cut(cx(-16,0,CZ,1.15,32))
bridge=hole(bridge,-11,0,.9,CZ-3,6)
for x in [-7,7]:
 bridge=bridge.union(disk(x,0,CZ+2,2.6,-3-(CZ+2)))
 bridge=hole(bridge,x,0,.65,-5,2.2)
# Opaque backing masks the parked mesh from the viewing aperture. Entire backing stays inside visor inner sphere.
backing=disk(0,0,-3,15.6,1.2)
for x in [-7,7]:backing=hole(backing,x,0,1.1)
# Eye sits at z=-1.8 to 3; shallow circular-arc dome, concentric colors are a paint map.
eye=cq.Workplane('XZ').moveTo(0,-1.8).lineTo(P['eye_radius'],-1.8).lineTo(P['eye_radius'],0).threePointArc((P['eye_radius']*.7,2),(0,P['eye_apex'])).close().revolve(360,(0,0),(0,1))
# Print eye/backing separately: two hidden underside locating sockets, bonded after finish.
for x in [-7,7]:eye=eye.cut(disk(x,0,-2,1.8,1.8))
# Cage: real mesh gores lie between rib framework and outer retainer. No solid transparent dome is substituted for mesh.
visor=radial_band(16.9,17.8,59,67)
retainer=radial_band(18.1,18.8,59,63)
for phi in range(0,360,60):
 visor=visor.union(rib(16.9,17.8,phi));retainer=retainer.union(rib(18.1,18.8,phi,61))
# Meridional side arms. Planar structural strips connect ring to two coaxial hinges.
edge=17.35*math.sin(math.radians(65));ez=CZ+17.35*math.cos(math.radians(65))
for sg in [-1,1]:
 ts=np.linspace(math.radians(60),math.radians(90),20)
 pts=[(sg*20.4*math.sin(t),CZ+20.4*math.cos(t)) for t in ts]+[(sg*17.2*math.sin(t),CZ+17.2*math.cos(t)) for t in ts[::-1]]
 arm=cq.Workplane('XZ').polyline(pts).close().extrude(1,both=True)
 hub=cx(19 if sg==1 else -21,0,CZ,3,2)
 visor=visor.union(arm).union(hub)
 visor=visor.cut(cx(18 if sg==1 else -22,0,CZ,1.15,5))
# Relief in retainer around curved side arms; preserves four full ring arcs and the polar rib connection.
for sg in [-1,1]:
 ts=np.linspace(math.radians(57),math.radians(93),20)
 pts=[(sg*20.7*math.sin(t),CZ+20.7*math.cos(t)) for t in ts]+[(sg*17.9*math.sin(t),CZ+17.9*math.cos(t)) for t in ts[::-1]]
 retainer=retainer.cut(cq.Workplane('XZ').polyline(pts).close().extrude(1.4,both=True))
# Factory horn attachment pad on right; use factory spline horn, never a printed spline.
horn_adapter=cx(21.4,0,CZ,5,1.2).cut(cx(21,0,CZ,1.3,3))
for yy in [-3.5,3.5]:horn_adapter=horn_adapter.cut(cx(21,yy,CZ,.8,3))
# Adapter bolts to right arm hub with adhesive-free two-hole flange, no contact with stationary eye.
flange=cx(19,0,CZ,5,2)
for yy in [-3.5,3.5]:flange=flange.cut(cx(18,yy,CZ,.8,4))
flange=flange.cut(cx(18,0,CZ,1.15,5));visor=visor.union(flange)
# Manual fork replaces factory horn and servo; rotate only with drive disconnected.
manual=cx(21.4,0,CZ,5,2).cut(cx(21,0,CZ,1.2,4))
manual=manual.union(box(22.4,8,CZ-1,2,16,2))
for yy in [-3.5,3.5]:manual=manual.cut(cx(21,yy,CZ,.8,4))
# Right bearing pedestal for manual mode is an alternative to servo: never install both.
manual_stand=box(25.5,0,-25.5,3,8,19.5).union(cx(23.8,0,CZ,3.5,3)).cut(cx(23,0,CZ,1.15,5))
# Simple strap cradles permit later measured servo/board substitution, without claiming exact tab-hole fit.
servo_shelf=box(32,0,-25.5,22,13,1.5)
for xx in [24,39]:servo_shelf=servo_shelf.cut(box(xx,0,-26,1.5,10,3))
for xx in [21.5,43]:servo_shelf=servo_shelf.union(box(xx,0,-24,1.5,13,8))
controller_shelf=box(-30.5,0,-27.5,22,19,1.5)
for yy in [-9,9]:controller_shelf=controller_shelf.cut(box(-30.5,yy,-28,18,1.2,3))
# Pedestals bond to body floor rail and hold shelves; separate shelves are removable with straps after rear lid removal.
for xx in [-39,-22]:body=body.union(box(xx,0,-32,3,5,4.5))
for xx in [24,39]:body=body.union(box(xx,0,-32,3,5,6.5))
# Side floor webs tie the four shelf pedestals to the shell; centre remains open for visor and battery.
for xx in [-34.5,34.5]:body=body.union(box(xx,0,-32,29,4,2))
# Battery nest on rear lid: no screws penetrate pouch compartment.
for yy in [-16,16]:back=back.union(box(0,yy,-32,39,1.2,5.5))
for xx in [-19.5,19.5]:back=back.union(box(xx,0,-32,1.2,31,5.5))
back=back.cut(box(0,16,-32,9,3,6))
# Realistic but simplified hardware reference bodies; dimensions and feature origins are explicitly documented assumptions.
hardware={}
def hw(name,s):hardware[name]=s;return s
hw('left_steel_axle_assumed',cx(-25,0,CZ,1,40))
sx,sy,sz=P['servo_case'];servo=hw('servo_case_FS0307_size_reference',box(24,0,-22.5,sx,sy,sz).translate((sx/2,0,0)))
# case is x=23..40.3; tabs additional bounding stock allowance, not exact manufacturer mounting holes.
hw('servo_tabs_assumed',box(30,0,-23.5,2,8.3,24))
hw('factory_servo_horn_assumed',cx(22.8,0,CZ,5.5,.8))
hw('servo_output_shaft_assumed',cx(21.4,0,CZ,1,2.6))
xw,yw,zw=P['controller'];hw('XIAO_Sense_complete_stack_envelope',box(-30.5,0,-26,xw,yw,zw))
# Board texture references are separated STEP details inside the conservative stack envelope, not extra occupied volume.
hw('USB_C_access_reserve',box(-43,0,-19,5,10,5))
bw,bh,bt=P['battery'];hw('protected_LiPo_500mAh',box(0,0,-31.5,bw,bh,bt))
hw('battery_JST_connector_reserve',box(0,21,-31.5,8,6,4.5))
hw('5V_boost_U1V11F5_envelope',box(-34,0,-7,15,12,3))
hw('servo_decoupling_capacitor_assumed',disk(-23,14,-23,3,7))
hw('record_button_assumed',box(28,12,2,6,6,4))
hw('power_switch_assumed',box(-28,-14,3,8,4,4))
hw('record_LED_assumed',disk(-28,14,4,1.5,6))
hw('antenna_assumed',box(0,25,-12,20,8,2))
hw('brooch_clasp_assumed',box(0,0,-38,30,6,4))
# Access: rear-loaded USB board and SD extraction; remove lid then release controller strap, do not force card through ornament.
services={'SD_card_extraction_assumed':box(-30.5,17,-20,13,16,2),'controller_lift_out':box(-30.5,0,-40,23,20,14),'USB_plug_after_lid_removed':box(-48,0,-19,12,12,6)}
# Component access pockets remove roof material behind the controls.
body=body.cut(box(28,12,1.5,7,7,6)).cut(box(-28,-14,2.5,9,5,5)).cut(disk(-28,14,3,1.8,5))
# Front button/LED/switch holes and printed button cap.
front=hole(front,28,12,2.1,6,6);front=hole(front,-28,14,1.7,6,6);front=front.cut(box(-28,-14,6,4,2.5,6))
button_cap=disk(28,12,6.5,1.9,4).union(disk(28,12,6,3,.8))
for yy in [-2,2]:back=hole(back,-33,yy,.8,-35,4)
controller_shelf=hole(controller_shelf,-33,0,2,-29,4)
# Artwork: low relief vines and leaf pairs; integrated as a separate printable ornament overlay, not intruding into reserved motion volume.
ornament=None
for sg in [-1,1]:
 coords=[(sg*18,17),(sg*24,21),(sg*30,20),(sg*36,14),(sg*41,6)]
 for aa,bb in zip(coords,coords[1:]):
  stem=bar3((*aa,9.05),(*bb,9.05),.75)
  ornament=stem if ornament is None else ornament.union(stem)
 for i,(x,y) in enumerate(coords[:-1]):
  leaf=cq.Workplane('XY').workplane(offset=8.85).center(x,y+2).ellipse(1.9,4.2).extrude(1.2).rotate((x,y+2,0),(x,y+2,1),sg*(25+i*14))
  ornament=ornament.union(leaf)
 # Lower mirrored vine, connect around inner bezel side with a continuous stem.
 for aa,bb in zip(coords,coords[1:]):ornament=ornament.union(bar3((aa[0],-aa[1],9.05),(bb[0],-bb[1],9.05),.75))
 ornament=ornament.union(bar3((sg*41,6,9.05),(sg*41,-6,9.05),.75))
# Link both halves across top with a thin brass-look vine. This makes overlay one printable body.
for aa,bb in [((-18,17),(0,23)),((0,23),(18,17))]:ornament=ornament.union(bar3((*aa,9.05),(*bb,9.05),.75))
# All ornament rests on face; trim screw access paths. Relief penetrates face slightly as an intended bonded joint.
for x,y in mounts:
 ornament=ornament.union(disk(x,y,8.6,3.5,1)).cut(disk(x,y,8,2,4))
# Plane-trim the underside: the overlay must sit ON the front, not interpenetrate it.
ornament=ornament.intersect(box(0,0,9,120,90,10))
assert vol(ornament.intersect(front))<1e-5, 'Ornament overlaps front plate'
# Clearance coupons and forming tool, independent of assembly.
coupon=box(0,0,0,30,12,3)
for i,d in enumerate([2.,2.15,2.3,2.45]):coupon=hole(coupon,-10.5+7*i,0,d/2)
for i,g in enumerate([.2,.3,.4,.5]):coupon=coupon.union(box(-11+7*i,10,0,6,8,3).cut(box(-11+7*i,11,0,2+2*g,8,4)))
tongue=box(0,0,0,2,16,3)
mr=P['mesh_radius'];zc=CZ+mr*math.cos(math.radians(P['cap_degrees']))
mandrel=cq.Workplane().sphere(mr).translate((0,0,CZ)).intersect(box(0,0,zc,50,50,30)).union(disk(0,0,zc-2,mr*math.sin(math.radians(65))+3,2)).translate((0,0,-zc+2))
parts=dict(housing=body,ornate_front=front,botanical_overlay=ornament,rear_lid=back,eye_bridge=bridge,opaque_eye_backing=backing,eye_insert=eye,curved_visor_cage=visor,curved_mesh_retainer=retainer,horn_adapter=horn_adapter,manual_lever=manual,manual_bearing_stand=manual_stand,servo_strap_cradle=servo_shelf,controller_strap_cradle=controller_shelf,button_cap=button_cap,clearance_coupon=coupon,test_tongue=tongue,mesh_forming_mandrel=mandrel)
# Optional sacrificial fit blocks are isolated from the actual printable mechanical parts.
(ROOT/'fit_dummies').mkdir(exist_ok=True)
for key in ['XIAO_Sense_complete_stack_envelope','servo_case_FS0307_size_reference','protected_LiPo_500mAh']:
 cq.exporters.export(hardware[key],str(ROOT/'fit_dummies'/f'{key}_DUMMY.stl'))
# Conservative hardware blocks go only in hardware_step. Do NOT print electronic reference geometry.
for name,s in hardware.items():cq.exporters.export(s,str(ROOT/'hardware_step'/f'{name}.step'))
report={'parts':{},'hardware':{},'motion':{},'limitations':['Hardware is dimensioned envelope CAD, not vendor-detail CAD.','Servo shaft origin, tabs, antenna and small switch locations must be measured.','FS0307 nominal travel is approximately 120deg; 180deg expanded travel is not guaranteed.','No physical test. Formed mesh, wires and fasteners need inspection.']}
for name,s in parts.items():
 assert s.val().isValid(),name
 cq.exporters.export(s,str(ROOT/'step'/f'{name}.step'))
 path=ROOT/'stl'/f'{name}.stl';cq.exporters.export(s,str(path),tolerance=.045,angularTolerance=.1)
 m=trimesh.load_mesh(path);m.update_faces(m.nondegenerate_faces());m.remove_unreferenced_vertices();m.export(path)
 report['parts'][name]={'valid_solid':True,'watertight':bool(m.is_watertight),'positive_volume':bool(m.volume>0),'volume_mm3':float(m.volume),'bodies':len(m.split()),'extents_mm':m.extents.tolist(),'bounds_mm':m.bounds.tolist()}
 assert m.is_watertight and m.volume>0 and len(m.split())==1,(name,report['parts'][name])
# Fixed members vs moving cage, retainer, horn adapter; include electronics, cradles, fixed eye and opaque backing.
fixed=dict(housing=body,front=front,ornament=ornament,back=back,eye_bridge=bridge,backing=backing,eye=eye,servo_cradle=servo_shelf,controller_cradle=controller_shelf)
# Hardware reference overlaps that are intentional are grouped: horn and shaft must contact at the coupling.
for key,s in hardware.items():
 if key not in ['factory_servo_horn_assumed','servo_output_shaft_assumed','USB_C_access_reserve','brooch_clasp_assumed']:fixed[key]=s
bounds=[];collisions=[]
# Full spherical keepout collision with hardware is a stronger orientation-independent check than sampled surface checks.
for name,s in hardware.items():
 bb=s.val().BoundingBox();report['hardware'][name]={'bounds_mm':[[bb.xmin,bb.ymin,bb.zmin],[bb.xmax,bb.ymax,bb.zmax]],'volume_mm3':vol(s)}
# Motion query uses spatial bounds to avoid unnecessary expensive Boolean calls.
def overlap_bbox(a,b):
 aa,bb=a.val().BoundingBox(),b.val().BoundingBox()
 return aa.xmin<bb.xmax-1e-6 and aa.xmax>bb.xmin+1e-6 and aa.ymin<bb.ymax-1e-6 and aa.ymax>bb.ymin+1e-6 and aa.zmin<bb.zmax-1e-6 and aa.zmax>bb.zmin+1e-6
for deg in range(0,P['open_degrees']+1,2):
 moved={'cage':rotate(visor,deg),'retainer':rotate(retainer,deg),'horn_adapter':rotate(horn_adapter,deg)}
 for name,s in moved.items():
  for fn,fs in fixed.items():
   if overlap_bbox(s,fs):
    vv=vol(s.intersect(fs))
    if vv>1e-4:collisions.append([deg,name,fn,round(vv,5)])
 bb=moved['cage'].val().BoundingBox();bounds.append([bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax])
# Fixed hardware pair checks exclude intentional connector interfaces and access reserves.
fixed_issues=[]
for name,s in hardware.items():
 if name in ['USB_C_access_reserve','brooch_clasp_assumed','factory_servo_horn_assumed','servo_output_shaft_assumed']:continue
 for fn,fs in dict(housing=body,back=back,bridge=bridge,backing=backing,servo_cradle=servo_shelf,controller_cradle=controller_shelf).items():
  if overlap_bbox(s,fs):
   vv=vol(s.intersect(fs))
   if vv>1e-4:fixed_issues.append([name,fn,round(vv,5)])
for (na,sa),(nb,sb) in itertools.combinations(hardware.items(),2):
 if 'reserve' in na+' '+nb:continue
 if {na,nb}<=set(['servo_case_FS0307_size_reference','servo_tabs_assumed','factory_servo_horn_assumed','servo_output_shaft_assumed']):continue
 if overlap_bbox(sa,sb):
  vv=vol(sa.intersect(sb))
  if vv>1e-4:fixed_issues.append([na,nb,vv])
for na,sa in [('servo_cradle',servo_shelf),('controller_cradle',controller_shelf)]:
 vv=vol(sa.intersect(body))
 if vv>1e-4:fixed_issues.append([na,'housing',vv])
manual_issues=[]
manual_fixed={k:v for k,v in fixed.items() if k not in ['servo_cradle','servo_case_FS0307_size_reference','servo_tabs_assumed']}|{'manual_stand':manual_stand}
for deg in range(0,P['open_degrees']+1,5):
 mv=rotate(manual,deg)
 for fn,fs in manual_fixed.items():
  if overlap_bbox(mv,fs):
   vv=vol(mv.intersect(fs))
   if vv>1e-4:manual_issues.append([deg,fn,vv])
vv=vol(manual_stand.intersect(body))
if vv>1e-4:manual_issues.append(['manual_stand','housing',vv])
report['motion']={'manual_mode_collisions':manual_issues,'step_degrees':2,'range':[0,P['open_degrees']],'collisions':collisions,'fixed_hardware_issues':fixed_issues,'swept_cage_bounds_mm':np.array(bounds).tolist(),'closed_cage_retainer_overlap_mm3':vol(visor.intersect(retainer)),'eye_backing_within_radius_mm':math.hypot(15.6,max(abs(-3-CZ),abs(-1.8-CZ))),'nominal_radial_clamp_gap_mm':P['retainer_inner']-P['visor_outer'],'ornament_front_overlap_mm3':vol(ornament.intersect(front)),'opaque_backing_covers_aperture':15.6>P['aperture_radius'],'nominal_cavity_radial_gap_mm':P['cavity_radius']-P['retainer_outer'],'note':'2deg sampled exact B-rep checks; excludes woven mesh sag, elastic deformation and actual fastener heads.'}
(ROOT/'validation.json').write_text(json.dumps(report,indent=2))
print('MOTION COLLISIONS',collisions,flush=True);print('FIXED HARDWARE ISSUES',fixed_issues,flush=True)
assert report['motion']['closed_cage_retainer_overlap_mm3']<1e-5, 'Retainer interferes with cage'
assert not collisions and not fixed_issues and not manual_issues, 'Resolve interference; see validation.json'
# Assembly exports include all reference envelopes and the powered layout, not the alternative manual pedestal.
def pose(deg):
 return dict(housing=body,ornate_front=front,botanical_overlay=ornament,rear_lid=back,eye_bridge=bridge,opaque_eye_backing=backing,eye_insert=eye,servo_strap_cradle=servo_shelf,controller_strap_cradle=controller_shelf,button_cap=button_cap,curved_visor_cage=rotate(visor,deg),curved_mesh_retainer=rotate(retainer,deg),horn_adapter=rotate(horn_adapter,deg))|hardware
report['assembly_bounds_mm']={}
for label,deg in [('closed',0),('open',P['open_degrees'])]:
 ass=cq.Assembly(name='P1_'+label)
 allbb=[s.val().BoundingBox() for s in pose(deg).values()]
 report['assembly_bounds_mm'][label]=[[min(getattr(b,k) for b in allbb) for k in ['xmin','ymin','zmin']],[max(getattr(b,k) for b in allbb) for k in ['xmax','ymax','zmax']]]
 for name,s in pose(deg).items():ass.add(s,name=name)
 ass.export(str(ROOT/f'assembly_{label}.step'))
ass=cq.Assembly(name='clearance_reserves')
ass.add(keepout,name='spherical_motion_keepout')
for name,s in services.items():ass.add(s,name=name)
ass.export(str(ROOT/'motion_and_service_keepouts.step'))
(ROOT/'validation.json').write_text(json.dumps(report,indent=2))
# Renderer imported below; preview frames are generated from the exported solids, not invented artwork.
exec((ROOT/'render.py').read_text())
for name,deg,mode in [('closed',0,'front'),('open',180,'front'),('side_open',180,'side'),('hardware_rear_cutaway',180,'rear'),('visor_side_cutaway',90,'section'),('exploded',0,'exploded')]:render(name,deg,mode)
# Simplified flat mesh gore pattern for bias-cut woven fabric. Not an isometric sphere unfolding.
import ezdxf
D=ezdxf.new();D.units=4;ms=D.modelspace()
thetas=np.linspace(0,math.radians(65),30)
for i in range(6):
 xoff=i*24;pts=[(xoff+(mr*math.sin(t)*math.pi/6+1),mr*t) for t in thetas]+[(xoff-(mr*math.sin(t)*math.pi/6+1),mr*t) for t in thetas[::-1]]
 ms.add_lwpolyline(pts,close=True)
D.saveas(ROOT/'mesh_gores_APPROXIMATE.dxf')
print('Done. Physical testing and actuator confirmation still required.',flush=True)
