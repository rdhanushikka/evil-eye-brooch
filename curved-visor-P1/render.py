colors={'housing': '#9d824b', 'ornate_front': '#ac8d4e', 'botanical_overlay': '#d3b66b', 'rear_lid': '#917b52', 'eye_bridge': '#b3b8bf', 'opaque_eye_backing': '#183477', 'eye_insert': '#1648ba', 'servo_strap_cradle': '#a18b67', 'controller_strap_cradle': '#a18b67', 'button_cap': '#cbb26f', 'curved_visor_cage': '#b49a59', 'curved_mesh_retainer': '#ccb678', 'horn_adapter': '#dfc37e'}
for key in hardware:colors[key]='#303a44'
colors.update({'XIAO_Sense_complete_stack_envelope':'#287054','protected_LiPo_500mAh':'#b9c1c8','5V_boost_U1V11F5_envelope':'#3b68ab','antenna_assumed':'#262d30','servo_decoupling_capacitor_assumed':'#393e45','record_LED_assumed':'#d84a37'})
def render(name,deg,mode):
 exploded=mode=='exploded';cutaway=mode in ['rear','section'];from PIL import Image,ImageDraw
 from matplotlib.colors import to_rgb
 from PIL import Image,ImageDraw
 from matplotlib.colors import to_rgb
 size=1000
 # Orthographic camera, all triangles share one depth buffer (correct occlusion through holes).
 view=np.array([-.6,-.8,1.] if exploded else ([.15,-.1,-1.] if mode=='rear' else ([1.,-.1,.15] if mode in ['side','section'] else [0.,0.,1.])));view/=np.linalg.norm(view)
 right=np.cross([0,1,0],view);right/=np.linalg.norm(right);up=np.cross(view,right)
 basis=np.array([right,up,view]).T
 items=[]
 ordered=pose(deg)
 if exploded:
  ordered={k:ordered[k] for k in ['housing','rear_lid','servo_strap_cradle','controller_strap_cradle','XIAO_Sense_complete_stack_envelope','servo_case_FS0307_size_reference','protected_LiPo_500mAh','eye_bridge','opaque_eye_backing','eye_insert','curved_visor_cage','curved_mesh_retainer','ornate_front','botanical_overlay']}
 for i,(key,s) in enumerate(ordered.items()):
  if mode=='rear' and key in ['rear_lid','brooch_clasp_assumed','USB_C_access_reserve','servo_strap_cradle','controller_strap_cradle']:continue
  if mode=='section':
   if key in ['servo_case_FS0307_size_reference','servo_tabs_assumed','factory_servo_horn_assumed','servo_output_shaft_assumed','brooch_clasp_assumed','servo_strap_cradle','horn_adapter','USB_C_access_reserve']:continue
   if key in ['housing','rear_lid','ornate_front','botanical_overlay']:s=s.cut(box(35,0,-50,70,100,100))
  dz=i*8 if exploded else 0
  dx=i*5 if exploded else 0
  vs,fs=s.val().tessellate(.1)
  if not fs:continue
  v=np.array([[p.x+dx,p.y,p.z+dz] for p in vs]);f=np.array(fs)
  items.append((key,v,f,v@basis))
 av=np.concatenate([q[3] for q in items]);lo=av[:,:2].min(0);hi=av[:,:2].max(0);scale=(730 if mode=='rear' else 850)/max(hi-lo);mid=(hi+lo)/2
 def proj(v):
  q=v@basis
  return np.column_stack(((q[:,0]-mid[0])*scale+500,(600 if mode=='rear' else 500)-(q[:,1]-mid[1])*scale,q[:,2]))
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
    for rad,col in [(9.3,'#f7f3df'),(6.3,'#29b9c9'),(3.2,'#101626')]:paint[rr<rad]=np.array(to_rgb(col))*255*light
    target[mask]=paint[mask].astype(np.uint8)
   else:target[mask]=color.astype(np.uint8)
   zregion[mask]=zz[mask]
 # Illustrative mesh strands on the actual spherical cap (not printable solid sheet).
 if mode in ['front','section','side']:
  ang=math.radians(-deg);rr=P['mesh_radius'];thmax=math.radians(P['cap_degrees'])
  curves=[]
  for th in np.arange(.08,thmax,.07):
   ph=np.linspace(0,2*math.pi,600);curves.append(np.column_stack((rr*math.sin(th)*np.cos(ph),rr*math.sin(th)*np.sin(ph),np.full_like(ph,rr*math.cos(th)))))
  for ph in np.arange(0,2*math.pi,.11):
   th=np.linspace(0,thmax,250);curves.append(np.column_stack((rr*np.sin(th)*math.cos(ph),rr*np.sin(th)*math.sin(ph),rr*np.cos(th))))
  for pts in curves:
   vv=pts.copy();vv[:,1]=pts[:,1]*math.cos(ang)-pts[:,2]*math.sin(ang);vv[:,2]=CZ+pts[:,1]*math.sin(ang)+pts[:,2]*math.cos(ang)
   for px,pp_y,z in proj(vv):
    ix,iy=int(px),int(pp_y)
    if 0<=ix<size and 0<=iy<size and z>=depth[iy,ix]-.02:rgb[iy,ix]=[92,80,48];depth[iy,ix]=z
 im=Image.fromarray(rgb);draw=ImageDraw.Draw(im);draw.text((25,20),name.replace('_',' ').upper()+' | CAD packaging prototype; mesh and paint illustrated',fill='#222222')
 if mode=='rear':
  draw.text((25,42),'Rear lid and removable cradles omitted to expose hardware. Viewed from the back.',fill='#202020')
  keylabels={'protected_LiPo_500mAh':'A Battery','XIAO_Sense_complete_stack_envelope':'B ESP32 + Sense / SD / mic','servo_case_FS0307_size_reference':'C Servo envelope','5V_boost_U1V11F5_envelope':'D 5V boost','servo_decoupling_capacitor_assumed':'E Capacitor','record_button_assumed':'F Record button','power_switch_assumed':'G Power switch','antenna_assumed':'H Antenna'}
  for idx,(key,label) in enumerate(keylabels.items()):draw.text((25+(idx%2)*470,67+(idx//2)*20),label,fill='#202020')
  for key,v,f,q in items:
   if key in keylabels:
    point=proj(v).mean(0);draw.text((int(point[0]),int(point[1])),keylabels[key][0],fill='#000000',stroke_width=2,stroke_fill='#ffffff')
 elif exploded:
  for idx,(key,v,f,q) in enumerate(items):
   point=proj(v).mean(0);draw.text((int(point[0]),int(point[1])),str(idx+1),fill='#000000',stroke_width=1,stroke_fill='#ffffff');draw.text((25,50+idx*18),str(idx+1)+'. '+key.replace('_',' '),fill='#202020')
 im.save(ROOT/'previews'/f'{name}.png')
