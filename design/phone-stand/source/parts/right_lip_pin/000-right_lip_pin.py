b=part('base')
d=part('deck')
l=part('right_lip')
shaft_diameter=param('shaft_diameter',3.0)
head_diameter=param('head_diameter',5.6)
head_thickness=param('head_thickness',1.4)
tip_diameter=param('snap_tip_diameter',4.0)
tip_length=param('snap_tip_length',2.5)
slot_width=param('flex_slot_width',0.7)
slot_length=param('flex_slot_length',6.0)
lo=-l.span/2-0.3
shoulder=l.span/2+0.5
hi=shoulder+0.2
local_shape=b.axle_cylinder(0,(lo+hi)/2,0,shaft_diameter/2,hi-lo)
head=b.axle_cylinder(0,lo-head_thickness/2,0,head_diameter/2,head_thickness)
head=fillet(head.edges().filter_by(GeomType.CIRCLE),0.25)
tip=Pos(0,shoulder+tip_length/2,0)*Rot(-90,0,0)*Cone(tip_diameter/2,shaft_diameter/2-0.2,tip_length)
local_shape=local_shape+head+tip
local_shape=local_shape-Pos(0,shoulder+tip_length-slot_length/2+0.1,0)*Box(slot_width,slot_length,head_diameter)
assert len(local_shape.solids())==1
body=d.deck_pose*Pos(d.lip_x,l.center_y,d.lip_axis_z)*local_shape
body.color=srgb('#A8CEE6')
# Axial orientation preserves the fully circular head.
up=(0,1,0)
publish('right_lip_pin',body,'右挡唇轴销',material='petg',process='fdm',print_up=up)
