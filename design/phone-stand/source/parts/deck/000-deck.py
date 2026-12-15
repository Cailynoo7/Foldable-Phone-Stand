b=part('base')
lip_height=param('lip_height',18.0)
lip_x=param('lip_position',16.0)
lip_gap=param('lip_center_gap',24.0)
edge_r=param('deck_edge_radius',1.0)
lip_hinge_r=param('lip_hinge_radius',3.5)
lip_axis_z=param('lip_axis_height',6.2)
lip_bore=param('lip_bearing_diameter',3.6)
lip_sleeve=param('lip_sleeve_length',4.0)
lip_fold_angle=param('lip_fold_angle',0.0)
prop_r=param('prop_barrel_radius',4.0)
prop_sleeve=param('prop_sleeve_length',14.0)
start=param('deck_start',7.5)
main_span=b.width-2*b.sleeve_len-2*b.axial_gap
local_shape=Pos((start+b.deck_len)/2,0,-b.deck_t/2)*extrude(RectangleRounded(b.deck_len-start,b.width,5),amount=b.deck_t)
local_shape=fillet(local_shape.edges().filter_by(Axis.Z,reverse=True),edge_r)
neck=Pos(4,0,0)*Box(9,main_span,b.deck_t)
local_shape=local_shape+neck+b.axle_cylinder(0,0,0,b.main_r,main_span)
local_shape=local_shape-b.axle_cylinder(0,0,0,b.bore/2,b.width+4)
for sy in [-1,1]:
    ln=(b.width-lip_gap)/2
    center_y=sy*(lip_gap/2+ln/2)
    for ey in [-1,1]:
        lip_y=center_y+ey*(ln/2-lip_sleeve/2)
        sleeve=b.axle_cylinder(lip_x,lip_y,lip_axis_z,lip_hinge_r,lip_sleeve)
        web=Pos(lip_x,lip_y,(b.deck_t/2+lip_axis_z)/2)*Box(2*lip_hinge_r,lip_sleeve,lip_axis_z-b.deck_t/2+0.8)
        local_shape=local_shape+sleeve+web
    local_shape=local_shape-b.axle_cylinder(lip_x,center_y,lip_axis_z,lip_bore/2,ln+2)
    yc=sy*(b.width/2-prop_sleeve/2)
    local_shape=local_shape+b.axle_cylinder(b.attach_x,yc,-b.drop,prop_r,prop_sleeve)
local_shape=local_shape-b.axle_cylinder(b.attach_x,0,-b.drop,b.bore/2,b.width+4)
local_shape=local_shape-b.axle_cylinder(b.attach_x,0,-b.drop,prop_r+0.4,b.width-2*prop_sleeve)
assert len(local_shape.solids())==1
deck_pose=Pos(b.main_x,0,b.main_z)*Rot(0,-b.pose_angle,0)
body=deck_pose*local_shape
body.color=srgb('#8e9194')
publish('deck',body,'承托板',material='petg',process='fdm',print_up=(0,-1,0))
