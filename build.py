"""Parametric CadQuery mechanism prototype. Units mm. Run using .venv/bin/python build.py."""
from pathlib import Path
import math,json
import cadquery as cq
import trimesh
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
ROOT=Path(__file__).parent
for d in ['stl','step','previews']: (ROOT/d).mkdir(exist_ok=True)
P=dict(eye_r=21, aperture_r=23, rim_ro=22, rim_ri=19.5,pivot_y=25,shaft_spacing=18,crank_r=8,open_deg=150,pin_hole=3.3, housing_xmin=-50,housing_xmax=32,housing_ymin=-29,housing_ymax=73,wall=2,back_z=-12,face_z=14,servo_envelope=[23,13,25],controller_envelope=[24,22,12],battery_envelope=[30,20,6])
(ROOT/'parameters.json').write_text(json.dumps(P,indent=2))
def disk(x,y,r,z,h):return cq.Workplane('XY').workplane(offset=z).center(x,y).circle(r).extrude(h)
def box(x,y,w,h,z,t):return cq.Workplane('XY').workplane(offset=z).center(x,y).rect(w,h).extrude(t)
def solid_volume(s): return sum(v.Volume() for v in s.val().Solids())
def hole(s,x,y,r,z=-20,h=50):return s.cut(disk(x,y,r,z,h))
def bar(a,b,r,z,h):
 dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
 s=box(0,0,L,2*r,z,h).rotate((0,0,0),(0,0,1),math.degrees(math.atan2(dy,dx))).translate(((a[0]+b[0])/2,(a[1]+b[1])/2,0))
 return s.union(disk(*a,r,z,h)).union(disk(*b,r,z,h))
xmin,xmax,ymin,ymax=(P[k] for k in ['housing_xmin','housing_xmax','housing_ymin','housing_ymax']); W=xmax-xmin; H=ymax-ymin; CX=(xmin+xmax)/2; CY=(ymin+ymax)/2; WALL=P['wall']; BZ=P['back_z']; FZ=P['face_z']
py=P['pivot_y']; D=P['shaft_spacing']; R=P['crank_r']; hr=P['pin_hole']/2
# Body tray; eye screws and pivot towers all grow from its floor.
body=box(CX,CY,W,H,BZ,FZ-BZ).cut(box(CX,CY,W-2*WALL,H-2*WALL,BZ+WALL,FZ-BZ))
for x,y in [(-18,-18),(18,-18)]: body=body.union(disk(x,y,3.5,-10,9));body=hole(body,x,y,1.25)
for x in [0,D]:body=body.union(disk(x,py,3.5,-10,14));body=hole(body,x,py,hr)
# removable face, blind screw towers outside moving envelope
screws=[(-46,-25),(28,-25),(-46,69),(28,69)]
for x,y in screws:body=body.union(disk(x,y,3,-10,FZ+10));body=hole(body,x,y,1.25)
face=box(CX,CY,W,H,FZ,2)
face=hole(face,0,0,P['aperture_r'])
for x,y in screws:face=hole(face,x,y,1.7)
# fixed shallow domed eye: spherical cap with plane underside plus removable mounting feet.
eye=cq.Workplane('XZ').moveTo(0,-1).lineTo(P['eye_r'],-1).lineTo(P['eye_r'],0).threePointArc((P['eye_r']*.7102857,1),(0,2)).close().revolve(360,(0,0),(0,1))
for x in [-18,18]:eye=eye.union(bar((x,-18),(x,-12),3,-1,1));eye=hole(eye,x,-18,1.7)
# closed shutter: actual woven mesh is clamped at z=5.4 between these rings.
rim=disk(0,0,P['rim_ro'],4.2,1.2).cut(disk(0,0,P['rim_ri'],4,2))
rim=rim.union(bar((0,20),(0,25),4,4.2,1.2)).union(disk(0,25,4,4.2,3.8))
a=(R*math.cos(math.radians(165)),py+R*math.sin(math.radians(165)))
rim=rim.union(bar((0,py),a,3,6,2));rim=hole(rim,0,py,hr);rim=hole(rim,*a,hr)
retainer=disk(0,0,P['rim_ro'],5.65,1).cut(disk(0,0,P['rim_ri'],5.5,2)).cut(disk(0,py,4.5,5,3))
for deg in [30,150,270]:
 x,y=20.8*math.cos(math.radians(deg)),20.8*math.sin(math.radians(deg))
 rim=hole(rim,x,y,.65);retainer=hole(retainer,x,y,.85)
# input crank and finger tab share the same kinematics as a future servo horn.
b=(D+a[0],a[1]); crank=bar((D,py),b,3,6,2)
crank=crank.union(bar((D,py),(D-7,py-2),3,6,2))
for q in [(D,py),b]:crank=hole(crank,*q,hr)
link=bar(a,b,3,8.5,2)
for q in [a,b]:link=hole(link,*q,hr)
# Flush countersunk main-pivot heads stay below the coupler's swept plane.
for label in ['rim','crank']:
 center=(0,py) if label=='rim' else (D,py)
 recess=cq.Workplane('XY').newObject([cq.Solid.makeCone(hr,3.2,1.55,cq.Vector(center[0],center[1],6.45))])
 if label=='rim':rim=rim.cut(recess)
 else:crank=crank.cut(recess)
# Printed spacer sleeves; metal shafts supply bearing surfaces.
spacer=disk(0,0,2.7,0,2).cut(disk(0,0,1.7,-1,4))
coupon=box(0,0,40,15,0,3)
for i,d in enumerate([3.0,3.2,3.3,3.4,3.6]):coupon=hole(coupon,-15+i*7.5,0,d/2)
# Gap-comb gives 0.2/0.3/0.4/0.5/0.6 sliding gaps around 3mm tongues.
for i,g in enumerate([.2,.3,.4,.5,.6]):
 x=-16+i*8
 coupon=coupon.union(box(x,12,7,9,0,3).cut(box(x,13,3+2*g,8,0,4)))
tongue=box(0,0,3,18,0,3)
parts=dict(housing=body,front_bezel=face,eye_insert=eye,mesh_rim=rim,mesh_retainer=retainer,input_crank=crank,coupler=link,pivot_spacer=spacer,clearance_coupon=coupon,test_tongue=tongue)
report={}
for name,s in parts.items():
 assert s.val().isValid(),name
 cq.exporters.export(s,str(ROOT/'step'/f'{name}.step'))
 # STL keep assembly coordinates; slicer can drop to bed.
 cq.exporters.export(s,str(ROOT/'stl'/f'{name}.stl'),tolerance=.06,angularTolerance=.12)
 m=trimesh.load_mesh(ROOT/'stl'/f'{name}.stl')
 # Remove zero-area tessellation triangles at the revolved dome pole; no hole filling.
 m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); m.export(ROOT/'stl'/f'{name}.stl')
 report[name]=dict(watertight=bool(m.is_watertight),positive_volume=bool(m.volume>0),bodies=len(m.split()),bounds_mm=m.bounds.tolist(),extents_mm=m.extents.tolist())
 assert m.is_watertight and m.volume>0,name
# Sweep exact CAD solids at 1 degree. Retainer moves with shutter; linkage analytically follows equal cranks.
fixed=body.union(face).union(eye).union(spacer.translate((D,py,4)))
assert solid_volume(body.intersect(eye))<1e-5, 'eye mounting interference'
min_eye_gap=4.2-2
collisions=[]; bounds=[]; aperture_overlap=[]
clamp_overlap=solid_volume(rim.intersect(retainer))
assert clamp_overlap<1e-5, ('clamp interference',clamp_overlap)
for deg in range(P['open_deg']+1):
 moving=rim.union(retainer).rotate((0,py,0),(0,py,1),-deg)
 cr=crank.rotate((D,py,0),(D,py,1),-deg)
 ar=math.radians(165-deg); shift=(R*math.cos(ar)-a[0],py+R*math.sin(ar)-a[1],0)
 lk=link.translate(shift)
 for label,s in [('shutter',moving),('input',cr),('coupler',lk)]:
  v=solid_volume(s.intersect(fixed))
  if v>1e-5:collisions.append([deg,label,v])
 for la,sa,lb,sb in [('shutter',moving,'input',cr),('shutter',moving,'coupler',lk),('input',cr,'coupler',lk)]:
  v=solid_volume(sa.intersect(sb))
  if v>1e-5:collisions.append([deg,la+' vs '+lb,v])
 bb=moving.val().BoundingBox();bounds.append([bb.xmin,bb.xmax,bb.ymin,bb.ymax])
# separate projected rim at open against aperture cylinder (mesh disk same outer radius for conservative check)
open_disk=disk(0,0,P['rim_ro'],4.2,2.45).rotate((0,py,0),(0,py,1),-P['open_deg'])
open_overlap=solid_volume(open_disk.intersect(disk(0,0,P['aperture_r'],4,4)))
report['motion']={'sample_step_degrees':1,'range_degrees':[0,P['open_deg']],'collisions':collisions,'rim_retainer_overlap_mm3':clamp_overlap,'open_cover_aperture_overlap_mm3':open_overlap,'open_projected_gap_mm':2*py*math.sin(math.radians(P['open_deg']/2))-P['rim_ro']-P['aperture_r'],'eye_to_rim_min_z_gap_mm':min_eye_gap,'sweep_xy_bounds_mm':[np.min(bounds,axis=0).tolist(),np.max(bounds,axis=0).tolist()],'mesh_assumed_thickness_mm':.25,'link_plane_gap_mm':.5,'eye_housing_overlap_mm3':solid_volume(body.intersect(eye)),'note':'Exact B-rep intersections at discrete poses; no fastener, mesh sag, flex or physical testing.'}
(ROOT/'validation.json').write_text(json.dumps(report,indent=2))
def pose(deg):
 ar=math.radians(165-deg)
 return dict(housing=body,front_bezel=face,eye_insert=eye,pivot_spacer=spacer.translate((D,py,4)),mesh_rim=rim.rotate((0,py,0),(0,py,1),-deg),mesh_retainer=retainer.rotate((0,py,0),(0,py,1),-deg),input_crank=crank.rotate((D,py,0),(D,py,1),-deg),coupler=link.translate((R*math.cos(ar)-a[0],py+R*math.sin(ar)-a[1],0)))
colors={'pivot_spacer':'#c0c0c0','housing':'#967339','front_bezel':'#b69855','eye_insert':'#1648ba','mesh_rim':'#d2b16a','mesh_retainer':'#bba15c','input_crank':'#e6ac49','coupler':'#ce752d'}
def render(name,deg,exploded=False,cutaway=False):
 from PIL import Image,ImageDraw
 from matplotlib.colors import to_rgb
 size=1000
 # Orthographic camera, all triangles share one depth buffer (correct occlusion through holes).
 view=np.array([-.6,-.8,1.] if exploded else ([.22,-.42,1.] if cutaway else [0.,0.,1.]));view/=np.linalg.norm(view)
 right=np.cross([0,1,0],view);right/=np.linalg.norm(right);up=np.cross(view,right)
 basis=np.array([right,up,view]).T
 items=[]
 ordered=pose(deg)
 if exploded:ordered={k:ordered[k] for k in ['housing','eye_insert','pivot_spacer','mesh_rim','mesh_retainer','input_crank','coupler','front_bezel']}
 for i,(key,s) in enumerate(ordered.items()):
  if cutaway and key=='front_bezel':continue
  vs,fs=s.val().tessellate(.12)
  v=np.array([[p.x+(i*8+(70 if key=='front_bezel' else 0) if exploded else 0),p.y,p.z+(i*25 if exploded else 0)] for p in vs]);f=np.array(fs)
  items.append((key,v,f,v@basis))
 av=np.concatenate([q[3] for q in items]);lo=av[:,:2].min(0);hi=av[:,:2].max(0);scale=850/max(hi-lo);mid=(hi+lo)/2
 def proj(v):
  q=v@basis
  return np.column_stack(((q[:,0]-mid[0])*scale+500,500-(q[:,1]-mid[1])*scale,q[:,2]))
 rgb=np.full((size,size,3),246,dtype=np.uint8);depth=np.full((size,size),-np.inf)
 for key,v,f,q in items:
  pp=proj(v)
  for ids in f:
   t=pp[ids];w=v[ids];xmin,ymin=np.maximum(np.floor(t[:,:2].min(0)).astype(int),0);xmax,ymax=np.minimum(np.ceil(t[:,:2].max(0)).astype(int),size-1)
   if xmin>xmax or ymin>ymax:continue
   x,y=np.meshgrid(np.arange(xmin,xmax+1)+.5,np.arange(ymin,ymax+1)+.5)
   den=(t[1,1]-t[2,1])*(t[0,0]-t[2,0])+(t[2,0]-t[1,0])*(t[0,1]-t[2,1])
   if abs(den)<1e-9:continue
   aa=((t[1,1]-t[2,1])*(x-t[2,0])+(t[2,0]-t[1,0])*(y-t[2,1]))/den
   bb=((t[2,1]-t[0,1])*(x-t[2,0])+(t[0,0]-t[2,0])*(y-t[2,1]))/den;cc=1-aa-bb
   zz=aa*t[0,2]+bb*t[1,2]+cc*t[2,2]
   zregion=depth[ymin:ymax+1,xmin:xmax+1];mask=(aa>=-1e-7)&(bb>=-1e-7)&(cc>=-1e-7)&(zz>zregion)
   normal=np.cross(w[1]-w[0],w[2]-w[0]);normal/=max(np.linalg.norm(normal),1e-10)
   light=.65+.35*abs(normal@view);color=np.array(to_rgb(colors[key]))*255*light
   target=rgb[ymin:ymax+1,xmin:xmax+1]
   if key=='eye_insert':
    wx=aa*w[0,0]+bb*w[1,0]+cc*w[2,0];wy=aa*w[0,1]+bb*w[1,1]+cc*w[2,1];rr=np.sqrt(wx*wx+wy*wy)
    paint=np.empty((*rr.shape,3));paint[:]=np.array(to_rgb('#1648ba'))*255*light
    for rad,col in [(15,'#f7f3df'),(10,'#29b9c9'),(5,'#101626')]:paint[rr<rad]=np.array(to_rgb(col))*255*light
    target[mask]=paint[mask].astype(np.uint8)
   else:target[mask]=color.astype(np.uint8)
   zregion[mask]=zz[mask]
 # Illustrative fine mesh strands at the real clamp plane, z-tested against the CAD.
 if not exploded:
  ang=math.radians(-deg)
  for axis in [0,1]:
   for off in np.arange(-19,20,1.8):
    half=math.sqrt(19.5**2-off**2);t=np.linspace(-half,half,500)
    x=np.full_like(t,off) if axis==0 else t;y=t if axis==0 else np.full_like(t,off)
    wx=x*math.cos(ang)-(y-py)*math.sin(ang);wy=py+x*math.sin(ang)+(y-py)*math.cos(ang)
    pts=proj(np.column_stack((wx,wy,np.full_like(t,5.55))))
    for px,pp_y,z in pts:
     ix,iy=int(px),int(pp_y)
     if 0<=ix<size and 0<=iy<size and z>=depth[iy,ix]-.02:rgb[iy,ix]=[85,72,48];depth[iy,ix]=z
 im=Image.fromarray(rgb);draw=ImageDraw.Draw(im);draw.text((25,20),name.replace('_',' ').upper()+' | actual CAD; mesh and paint illustrated',fill='#222222')
 if exploded:
  for idx,(key,v,f,q) in enumerate(items):
   p=proj(v).mean(0);draw.text((int(p[0]),int(p[1])),str(idx+1),fill='#000000',stroke_width=1,stroke_fill='#ffffff');draw.text((25,50+idx*18),str(idx+1)+'. '+key,fill='#202020')
 im.save(ROOT/'previews'/f'{name}.png')

for n,d,e,c in [('closed',0,False,False),('open',P['open_deg'],False,False),('open_cutaway',P['open_deg'],False,True),('exploded',0,True,False)]:render(n,d,e,c)
assert not collisions, 'Motion interference; inspect validation.json'
assert open_overlap<1e-5, 'Cover does not clear aperture'
print(json.dumps(report['motion'],indent=2))

# Actual retainer outlines for optional 1mm sheet fabrication; all units mm.
cq.exporters.export(retainer.faces('>Z').wires(),str(ROOT/'mesh_retainer_1mm.dxf'))
for label,deg in [('closed',0),('open',P['open_deg'])]:
 assembly=cq.Assembly(name=label)
 for key,solid in pose(deg).items():assembly.add(solid,name=key)
 assembly.export(str(ROOT/f'assembly_{label}.step'))
