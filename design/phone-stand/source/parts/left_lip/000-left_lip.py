b=part('base')
d=part('deck')
blade_thickness=param('blade_thickness',4.0)
blade_edge_radius=param('blade_edge_radius',1.2)
blade_start=param('blade_start',4.1)
stop_depth=param('upright_stop_depth',2.0)
side=-1
span=(b.width-d.lip_gap)/2
root_span=span-2*d.lip_sleeve-2*b.axial_gap
center_y=side*(d.lip_gap/2+span/2)
blade=Pos(0,0,(blade_start+d.lip_height)/2)*Box(blade_thickness,span,d.lip_height-blade_start)
blade=fillet(blade.edges(),blade_edge_radius)
neck=Pos(0,0,2.5)*Box(blade_thickness,root_span,6.0)
local_shape=blade+neck+b.axle_cylinder(0,0,0,d.lip_hinge_r,root_span)
stop=Pos(-3.0,0,-2.5)*Box(stop_depth,root_span,2.4)
local_shape=local_shape+stop
local_shape=local_shape-b.axle_cylinder(0,0,0,d.lip_bore/2,span+2)
assert len(local_shape.solids())==1
pose_angle=90.0 if b.folded else d.lip_fold_angle
lip_pose=d.deck_pose*Pos(d.lip_x,center_y,d.lip_axis_z)*Rot(0,pose_angle,0)
body=lip_pose*local_shape
body.color=srgb('#A8CEE6')
publish('left_lip',body,'左挡唇',material='petg',process='fdm',print_up=(0,-1,0))
