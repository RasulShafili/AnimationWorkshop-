import sys; sys.path.insert(0,'.'); sys.path.insert(0,'../ifn')
import cairo, cast as CA, ifnlib as I, nv_moves as MV
sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1600,700); c=cairo.Context(sf)
c.set_source_rgb(.97,.9,.9); c.paint()
for i,(st,ou,pose) in enumerate([(5,"robe",{"beard":.55,"mane":.55}),(5,"robe",{"beard":.55,"mane":.55,"motion_yaw":.6,"emo":"smile"}),
   (5,"hoodie",{"beard":.55,"mane":.55,"motion_yaw":-.6}),(3,"robe",{"mane":.25}),(5,"robe",{"mane":.55,"motion_yaw":.5,"reach":{"l":(.3,-.6),"r":(.35,-.55)}})]):
    CA.draw(c,"BEN",170+i*310,650,pose,0.,1.,st,ou)
sf.write_to_png('/tmp/beard.png')
