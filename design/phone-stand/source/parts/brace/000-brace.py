from math import degrees,asin
b=part('base')
d=part('deck')
thickness=param('prop_thickness',5.0)
edge_radius=param('prop_edge_radius',0.8)
side_margin=param('prop_side_margin',3.0)
start=param('prop_plate_start',6.0)
prop_width=b.width-2*side_margin
root_width=b.width-2*d.prop_sleeve-2*b.axial_gap
local_shape=Pos((start+b.leg_len+b.tip_r)/2,0,0)*extrude(Plane.XZ*SlotOverall(b.leg_len+b.tip_r-start,thickness),amount=prop_width/2,both=True)
local_shape=fillet(local_shape.edges().filter_by(Axis.Y,reverse=True),edge_radius)
local_shape=local_shape+Pos(3,0,0)*Box(8,root_width,thickness)
local_shape=local_shape+b.axle_cylinder(0,0,0,d.prop_r,root_width)
local_shape=local_shape-b.axle_cylinder(0,0,0,b.bore/2,b.width+4)
assert len(local_shape.solids())==1
beta=0.0 if b.folded else degrees(asin((b.pivot_z-b.tip_z)/b.leg_len))
brace_pose=Pos(b.pivot_x,0,b.pivot_z)*Rot(0,beta,0)
body=brace_pose*local_shape
body.color=srgb('#A8CEE6')
publish('brace',body,'支撑板',material='petg',process='fdm',print_up=(0,-1,0))
