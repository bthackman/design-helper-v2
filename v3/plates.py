"""A3 vector plates. Draw in paper mm at 1:50. Raster crops feed the offline board."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
import fitz



INK, MUTE, RUST, TEAL = "#193733", "#516963", "#ad4826", "#007568"
PAPER, FLOOR, BED = "#fffefa", "#f6f2e9", "#e1e9e1"


def plate(path, rooms, eye, counts, window, width, point):
    c = Canvas(str(path), pagesize=(420*mm, 297*mm))
    c.setTitle("Room for eight | WP02")
    def box(x,y,w,h,col,edge=None):
        c.setFillColor(HexColor(col))
        if edge:
            c.setStrokeColor(HexColor(edge))
            c.setLineWidth(.23)
        c.rect(x,y,w,h,stroke=int(bool(edge)),fill=1)

    def line(x,y,u,v,col=INK,w=.24,dash=False):
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(w)
        c.setDash([1.2,1] if dash else [])
        c.line(x,y,u,v)
        c.setDash([])

    def label(x,y,s,sz=8,col=INK,font="Helvetica",align="left"):
        c.setFillColor(HexColor(col))
        c.setFont(font,sz/mm)
        {"left":c.drawString,"right":c.drawRightString,"mid":c.drawCentredString}[align](x,y,s)

    def dot(x,y,col,r=.85):
        c.setFillColor(HexColor(col))
        c.circle(x,y,r,stroke=0,fill=1)

    def dim(x,y,d):
        line(x,y,x+d,y,MUTE,.15)
        for a in (x,x+d):
            line(a-.65,y-.85,a+.65,y+.85,MUTE)
        label(x+d/2,y+1.1,str(round(d*50)),7.5,MUTE,align="mid")

    def vertical(x,y,d):
        c.saveState()
        c.translate(x,y)
        c.rotate(90)
        dim(0,0,d)
        c.restoreState()

    def plan(x,y,r,analysis):
        w = r.length/50
        box(x,y,w,100,FLOOR)
        box(x,y+40,w,20,"#e6efed")
        for a in (-1.6,100):
            box(x-1.6,y+a,w+3.2,1.6,INK)
        for a in (0,60):
            box(x-1.6,y+a,1.6,40,INK)
        for a in (0,96):
            box(x+w,y+a,1.6,4,INK)
        for a in (.4,1.2):
            line(x+w+a,y+4,x+w+a,y+96,TEAL,.32)
        for i,b in enumerate(r.beds):
            a,v=x+b.x/50,y+b.y/50
            box(a,v,18,40,BED,MUTE)
            box(a+.7,v+(31 if b.y else .7),16.6,8.3,PAPER)
            box(a+2.5,v+(33 if b.y else 1.6),13,5.4,"#f9f2db","#938767")
            line(a,v+(27 if b.y else 13),a+18,v+(27 if b.y else 13),MUTE)
            label(a+9,v+19,f"{i+1:02}",8,MUTE,align="mid")
        for b in r.panels:
            box(x+b.x/50,y+b.y/50,b.dx/50,b.dy/50,RUST)
        dim(x,y+105,w)
        vertical(x-5,y,100)
        dim(x,y-6,r.beds[0].x/50)
        dim(x+r.beds[0].x/50,y-6,18)
        dim(x+r.beds[0].x/50+18,y-6,20)
        dim(x+w-13,y-6,13)
        if analysis:
            for p in r.targets:
                kind,t = r.ray(eye,p)
                u,v,_=point(eye,p,t)
                col = TEAL if kind=="clear" else RUST
                line(x+eye[0]/50,y+eye[1]/50,x+u/50,y+v/50,col,.38)
                if kind!="clear":
                    line(x+u/50,y+v/50,x+p[0]/50,y+p[1]/50,col,.28,True)
                    dot(x+u/50,y+v/50,col)
                dot(x+p[0]/50,y+p[1]/50,col)
            dot(x-10,y+50,INK,1.2)
        else:
            vertical(x+w-7,y+40,20)
            label(x+4,y+49,"IN",7,TEAL,"Helvetica-Bold")
            label(x+w/2,y+49,"CENTRAL AISLE",7,MUTE,"Helvetica-Bold","mid")
            line(x-2,y+7,x+w+2,y+7,TEAL,.22,True)
            label(x-4,y+6,"S",7,TEAL)
            if r.screen:
                vertical(x+r.panels[0].x/50-3,y,32)
        c.saveState()
        c.translate(x+w+5,y+50)
        c.rotate(90)
        label(0,0,"GLAZING   /   4600",7,TEAL,align="mid")
        c.restoreState()

    def section(x,y,r):
        w=r.length/50
        box(x,y,w,56,FLOOR)
        box(x-1.6,y,1.6,56,INK)
        box(x-1.6,y-1.4,w+3.2,1.4,INK)
        box(x-1.6,y+56,w+3.2,1.4,INK)
        sill,head=window[2]/50,window[3]/50
        box(x+w,y,1.6,sill,INK)
        box(x+w,y+head,1.6,56-head,INK)
        line(x+w+.8,y+sill,x+w+.8,y+head,TEAL,.4)
        for b in r.beds[:4]:
            a=x+b.x/50
            box(a,y+6,18,4,BED,MUTE)
            for v in (a+.6,a+16.6):
                box(v,y,.8,6,MUTE)
            box(a+2,y+10,14,1.6,PAPER,MUTE)
        if r.screen:
            box(x+r.panels[0].x/50,y,1,30,RUST)
        e=r.targets[0]
        dot(x+e[0]/50,y+15,TEAL)
        line(x+e[0]/50,y+15,x+w+3,y+15,TEAL,.4)
        label(x+e[0]/50,y+17,"EYE 750",7.5,TEAL,"Helvetica-Bold")
        vertical(x-5,y,56)
        vertical(x+w-5,y,sill)
        label(x+5,y+48,"S    /    350 FROM SIDE WALL",7.5,MUTE,"Helvetica-Bold")
        label(x+w-5,y+48,"HEAD 2450",7.5,MUTE,align="right")

    for page in (1,2):
        c.scale(mm,mm)
        box(0,0,420,297,PAPER)
        label(11,285,"DESIGN HELPER     /     V3      +      WP02                                     FICTIONAL STUDY     /     ALL DIMENSIONS ASSUMED",9,RUST,"Helvetica-Bold")
        label(409,285,f"0{page}   /   02",9,INK,"Helvetica-Bold","right")
        label(11,267,"Room for eight" if page==1 else "What can you see from the corridor?",29,INK,"Times-Roman")
        label(409,272,"1:50    /    A3 AT 100%    /    mm",9,INK,"Helvetica-Bold","right")
        for i in range(4):
            box(329+i*20,266,20,1.4,INK if i%2==0 else BED)
            label(329+i*20,268.5,str(i),6)
        label(409,268.5,"4 m",6,align="right")
        line(11,261,409,261,INK,.45)
        for i,r in enumerate(rooms):
            left=11+202*i
            x=left+13
            name="B    /    Screened entry" if i else "A    /    Open entry"
            label(left,251,name,14,INK,"Helvetica-Bold")
            metric=(f"{r.length*width/1e6:g} m²    /    8 beds" if page==1
                    else f"{r.count(eye)} of 8 points visible")
            label(left+196,251,metric,11,TEAL,"Helvetica-Bold","right")
            plan(x,133,r,page==2)
            if page==1:
                section(x,49,r)
        if page==1:
            line(11,39,409,39)
            label(11,31,"PLAN    /    Footprints",10,TEAL,"Helvetica-Bold")
            label(11,24,"Beds 900 × 2000. Clear entry 1000 × 2100, fully open. The window is centred on the far wall.",9)
            label(11,18,"B adds 300 at the entry and two 50 × 1600 furniture screens, 1500 high. The bed spacing stays fixed.",9)
            label(213,31,"LONGITUDINAL SECTION    /    Bed 01",10,TEAL,"Helvetica-Bold")
            label(213,24,"The horizontal line runs from a reclining eye through the glazing, 200 above the sill.",9)
            label(213,18,"An empty-room test. People, bedding, storage, window frames and the exterior scene are omitted.",9)
        else:
            label(11,113,"CONTROL STUDIES    /    Visible pillow points out of eight",11,INK,"Helvetica-Bold")
            for i,(k,v) in enumerate(counts.items()):
                yy=94-i*9
                if i%2==0:
                    box(11,yy-2.5,194,8.5,FLOOR)
                for at,txt in zip((14,59,113,147,184),(k[0],k[1],*v)):
                    label(at,yy,str(txt),9,INK,"Helvetica-Bold" if at==147 else "Helvetica")
            for at,txt in zip((14,59,113,147,184),("Length","Screen reach","-250","Centre","+250")):
                label(at,103,txt,8,MUTE,"Helvetica-Bold")
            label(11,39,"Offsets move the observer along the corridor. A reach of 0 means no screen.",9)
            label(215,113,"HOW TO READ THE PLAN",10,TEAL,"Helvetica-Bold")
            label(215,104,"Solid green rays reach a pillow point. Rust rays stop at a screen. Dashes show the hidden portion.",9)
            label(215,97,"Eye 500 outside the door, 1500 high. Targets are 350 from the side walls and 750 above the floor.",9)
            label(215,82,"A smaller adjustment",17,INK,"Times-Roman")
            label(215,73,"Give A two 1650 screens. The centre count falls to four, matching B without the extra 1.5 m².",9)
            label(215,66,"Shift just 50 mm from centre. Screened A shows five points, B still shows four. At 250 mm both show five.",9)
            label(215,52,"NEXT DRAWING",9,RUST,"Helvetica-Bold")
            label(215,44,"Test a 1700 screen in A with bags, door hardware and occupied beds. Check the view from bed 01",9)
            label(215,37,"toward the entrance and the approach to the first bed before selecting a layout.",9)
            line(11,29,409,29)
            label(11,19,"These counts describe point visibility only. They cannot establish privacy, supervision, accessibility or code compliance.",10,INK)
        c.showPage()
    c.save()
    with fitz.open(path) as pdf:
        for n in range(2):
            for i in range(2):
                left = 9+202*i
                crop = fitz.Rect(left*mm,41*mm,(left+200)*mm,(258 if not n else 176)*mm)
                pdf[n].get_pixmap(clip=crop,dpi=150).save(str(path.parent/f"{'AB'[i]}{n}.png"))
