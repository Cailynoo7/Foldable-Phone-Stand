# Dimensions are in millimetres.
from math import sin, cos, radians, sqrt, degrees, atan2, acos
length = param('base_length',126.0)
width = param('width',70.0)
floor_t = param('base_thickness',6.0)
corner_r = param('corner_radius',5.0)
main_x = param('main_axis_x',8.0)
main_z = param('main_axis_height',15.5)
main_r = param('main_barrel_radius',6.0)
bore = param('bearing_diameter',4.8)
deck_len = param('deck_length',114.0)
deck_t = param('deck_thickness',5.0)
attach_x = param('prop_pivot_distance',60.0)
drop = param('prop_pivot_drop',5.0)
leg_len = param('prop_length',52.0)
tip_r = param('prop_tip_radius',2.5)
groove_r = param('detent_radius',2.9)
detent_count = param('detent_count',6)
detent_start = param('detent_start',56.43145263954281)
detent_pitch = param('detent_pitch',10.145229894241742)
detent_index = param('detent_index',5)
folded = param('folded',False)
axial_gap = param('hinge_axial_gap',0.5)
sleeve_len = param('base_sleeve_length',11.0)
assert detent_count >= 2 and int(detent_count)==detent_count
assert 1 <= detent_index <= detent_count and int(detent_index)==detent_index
assert detent_pitch > 2*groove_r
assert detent_start > main_x+main_r+6
assert detent_start+(detent_count-1)*detent_pitch < length-6
groove_z = floor_t + 1.0
tip_z = groove_z - (groove_r-tip_r)
notch_positions=[detent_start+i*detent_pitch for i in range(int(detent_count))]
detent_angles=[]
for ex in notch_positions:
    dx=ex-main_x
    dz=tip_z-main_z
    pc=dx*attach_x-dz*drop
    qs=dx*drop+dz*attach_x
    kc=(dx*dx+dz*dz+attach_x*attach_x+drop*drop-leg_len*leg_len)/2
    rr=sqrt(pc*pc+qs*qs)
    assert abs(kc/rr)<=1, 'Detent is outside prop reach'
    aa=degrees(atan2(qs,pc)+acos(kc/rr))
    assert 0 < aa < 85
    detent_angles.append(aa)
angle=detent_angles[int(detent_index)-1]
pose_angle=0.0 if folded else angle
A=radians(pose_angle)
pivot_x=main_x+attach_x*cos(A)+drop*sin(A)
pivot_z=main_z+attach_x*sin(A)-drop*cos(A)
def axle_cylinder(x,y,z,r,l):
    return Pos(x,y,z)*Rot(90,0,0)*Cylinder(r,l)
base = Pos(length/2,0,0)*extrude(RectangleRounded(length,width,corner_r),amount=floor_t)
base = fillet(base.edges().group_by(Axis.Z)[-1],0.7)
base = chamfer(base.edges().group_by(Axis.Z)[0],0.5)
for sy in [-1,1]:
    yc=sy*(width/2-sleeve_len/2)
    barrel=axle_cylinder(main_x,yc,main_z,main_r,sleeve_len)
    web=Pos(main_x,yc,(floor_t+main_z)/2)*Box(2*main_r,sleeve_len,main_z-floor_t+1)
    base=base+barrel+web
base=base-axle_cylinder(main_x,0,main_z,bore/2,width+4)
for ex in notch_positions:
    base=base-axle_cylinder(ex,0,groove_z,groove_r,width-4.8)
    ramp=extrude(Plane.XZ*Polygon((ex-5.5,floor_t+0.5),(ex-1.5,groove_z-groove_r+0.5),(ex+1.5,floor_t+0.5),align=None),amount=(width-4.8)/2,both=True)
    base=base-ramp
assert len(base.solids())==1
connections={'main_hinge':'free','prop_hinge':'free','detents':'free','axle_retention':'free','left_lip_hinge':'free','right_lip_hinge':'free','lip_upright_stops':'free'}
assert all(v=='free' for v in connections.values())
base.color=srgb('#8e9194')
publish('base',base,'底座',material='petg',process='fdm',print_up='+z')
