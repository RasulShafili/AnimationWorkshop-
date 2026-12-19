from test_moves import CA, cairo, HERE, I
import la_fx as F


def sheet(path, rows, cols, width, height, draw):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24,width*cols,height*rows)
    c = cairo.Context(sf)
    for row in range(rows):
        for col in range(cols):
            c.save()
            c.translate(width*col,height*row)
            c.rectangle(0,0,width,height)
            c.clip()
            c.set_source_rgb(*I.C(("354966","405879")[(row+col)%2]))
            c.paint()
            draw(c,row,col)
            c.restore()
    dest = HERE/"out"/path
    dest.parent.mkdir(exist_ok=True)
    sf.write_to_png(str(dest))


def forms(c,row,col):
    name = CA.FORMS[row]
    h = 145 if name!="giant" else 52
    p = dict(form=name,motion_yaw=( -1.25,-.65,0,.65,1.25)[col],emo="focused",la=(-.44,-.5),ra=(.44,.5))
    if name == "giant":
        CA.draw(c,"BEN",36,180,dict(emo="focused"),.45,h/CA.height("BEN"))
    CA.draw(c,"BEN",110,180,p,.45,h/CA.height("BEN"))


def effects(c,row,col):
    rig = dict(head=(150,276,29),h=210,collar=(150,308))
    if not row:
        F.halo(c,rig,9,(0,2,4,4,4)[col],shatter=(None,None,None,.18,.69)[col])
    else:
        F.practice(c,rig,(0,4,4,4,4)[col],1 if col<2 else 3)
        F.burst(c,rig,"speed",3.6+col*.18)
        F.fire_cone(c,30,130,170,1,col*.12)
        F.bubbles(c,265,157,150,1,col*.15)
        F.camera_flash(c,70,100,120,col*.06)
        F.lightning(c,(5,10),(250,48),120,col*.13)
        F.news_ticker(c,0,0,300,282,"LIVE   •   SCHOOL RESCUE",col*.4)


if __name__=="__main__":
    sheet("la_cast/forms.png",10,5,220,190,forms)
    sheet("fx/strip.png",2,5,300,282,effects)
