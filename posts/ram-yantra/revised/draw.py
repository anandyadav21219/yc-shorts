"""Render the maps and geometrically constructed Ram Yantra cutaways."""
from math import cos, pi, radians, sin, tan
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "generated-images"
OUT.mkdir(exist_ok=True)
S = 2
W, H = 540, 960
IVORY = "#f1e3cc"
SAND = "#dab593"
HONEY = "#e6c6a0"
ROSE = "#ca947e"
TERRA = "#ae7462"
DEEP = "#7e554e"
INK = "#283a40"
GREEN = "#627962"
SAGE = "#aab095"
PALE = "#c8c9aa"
TEAL = "#006c68"
SEA = "#8bb6ae"
BLUE = "#d3dfd7"
GOLD = "#e3b557"
SUN = "#f9e6a9"
FONTS = Path("/System/Library/Fonts/Supplemental")
NOISE = Image.effect_noise((W*S, H*S), 21).convert("RGB")


class Drawing:
    def __init__(self, fill):
        self.image = Image.new("RGB", (W*S,H*S), fill)
        self.d = ImageDraw.Draw(self.image)

    @staticmethod
    def pt(xy):
        return tuple(round(x*S) for x in xy)

    def poly(self, points, color):
        self.d.polygon([self.pt(x) for x in points], fill=color)

    def line(self, points, color, width=1):
        self.d.line([self.pt(x) for x in points],fill=color,width=max(1,round(width*S)),joint="curve")

    def rect(self, bounds, color, outline=None, width=1):
        self.d.rectangle(self.pt(bounds),fill=color,outline=outline,width=round(width*S))

    def disc(self, x, y, radius, color, outline=None, width=1):
        self.d.ellipse(self.pt((x-radius,y-radius,x+radius,y+radius)),
                       fill=color,outline=outline,width=round(width*S))

    def ellipse(self, box, fill):
        self.d.ellipse(self.pt(box),fill=fill)

    def arc(self, x, y, r, start, end, color, weight):
        self.d.arc(self.pt((x-r,y-r,x+r,y+r)), start,end,color,round(weight*S))

    def label(self, text, x, y, size, color=INK, heavy=False, anchor="mm"):
        file = FONTS / ("Arial Bold.ttf" if heavy else "Arial.ttf")
        face = ImageFont.truetype(str(file),round(size*S))
        self.d.text(self.pt((x,y)),text,font=face,anchor=anchor,fill=color,stroke_width=0)

    def save(self, filename):
        Image.blend(self.image,NOISE,.027).save(OUT/filename)


def pin(d, x, y, size=1):
    r=13*size
    d.disc(x,y,r+7*size,IVORY)
    d.disc(x,y,r,TEAL)
    d.disc(x,y,4*size,IVORY)


def map_jaipur(footer=True):
    d=Drawing(IVORY)
    center=(26.9274,75.8248)
    def xy(lat,lon):
        return 270+(lon-center[1])*11200,480-(lat-center[0])*12800

    hills=[
        (26.961,75.803),(26.952,75.805),(26.952,75.814),(26.946,75.817),
        (26.943,75.822),(26.942,75.830),(26.942,75.839),(26.932,75.853),
        (26.923,75.857),(26.903,75.858),(26.903,75.866),(26.965,75.866),(26.970,75.829),
        (26.969,75.802),
    ]
    d.poly([xy(*point) for point in hills],PALE)
    ridge=[xy(*point) for point in hills[:11]]
    for k in range(1,11):
        pts=[(x+4*k+1.8*sin(i+k),y-7*k+4*cos(i*.9+k*.4)) for i,(x,y) in enumerate(ridge)]
        d.line(pts,"#abb293",.7)
    lake=[(26.9553,75.8421),(26.9536,75.8408),(26.9514,75.8426),(26.9524,75.8455),
          (26.9517,75.849),(26.955,75.8503),(26.9567,75.848),(26.9564,75.8433)]
    d.poly([xy(*point) for point in lake],SEA)

    old=[(26.9307,75.8101),(26.9340,75.8155),(26.9375,75.8279),(26.9310,75.8402),
         (26.9198,75.8423),(26.9161,75.8358),(26.9128,75.8245),(26.9171,75.8086),
         (26.9216,75.8044),(26.9263,75.8066)]
    mask=Image.new("1",d.image.size)
    ImageDraw.Draw(mask).polygon([d.pt(xy(*point)) for point in old],fill=1)
    d.poly([xy(*point) for point in old],"#e1ab93")
    # Restrict the stylised block texture to the historic grid area.
    blocks=Drawing("#e1ab93")
    rng=Random(26)
    road_altitude=.235
    for row in range(-9,12):
        for col in range(-11,11):
            x=273+col*27+row*4
            y=493+row*24-col*road_altitude*27
            width=23
            height=20
            tint=rng.choice(("#d3a089","#ce9880","#dca58b","#d7a18a"))
            blocks.poly([(x,y),(x+width,y-width*road_altitude),
                         (x+width+3,y+height-width*road_altitude),(x+3,y+height)],tint)
            if rng.random()>.4:
                blocks.poly([(x+7,y+4),(x+16,y+2),(x+18,y+11),(x+9,y+13)],"#e8bea2")
    d.image.paste(blocks.image,(0,0),mask)
    d.line([xy(*point) for point in [*old,old[0]]],TERRA,1.8)
    wall_spine=[(26.926370,75.807456),(26.924720,75.818456),(26.9230,75.82684),
                (26.9209,75.8384)]
    d.line([xy(*p) for p in wall_spine],IVORY,5)
    for a,b in [
        ((26.9342,75.8209),(26.9175,75.8169)),
        ((26.9344,75.8291),(26.9188,75.8258)),
        ((26.9317,75.8380),(26.9200,75.8355)),
        ((26.9302,75.8110),(26.9241,75.8379)),
        ((26.9225,75.8090),(26.9171,75.8370)),
    ]:
        d.line([xy(*a),xy(*b)],IVORY,3)
    for lat,lon in wall_spine[:3]:
        x,y=xy(lat,lon)
        d.rect((x-5,y-5,x+5,y+5),IVORY)
    # The destination is the UNESCO World Heritage coordinate.
    x,y=xy(26+55/60+29/3600,75+49/60+30/3600)
    for r in (42,62):
        d.disc(x,y,r,None,TEAL,1)
    pin(d,x,y,1.05)
    d.rect((x-105,y+78,x+105,y+112),IVORY)
    d.label("JANTAR MANTAR",x,y+96,17,TEAL,True)
    fort=xy(26.9375,75.8158)
    d.disc(*fort,5,INK)
    d.label("Nahargarh Fort",fort[0]-10,fort[1]-14,14,INK,True)
    d.label("Man Sagar",466,111,14,INK,True)
    d.label("Lake",466,130,13,INK)
    if footer:
        d.label("Jaipur",48,755,66,INK,True,"lm")
        d.label("RAJASTHAN, INDIA",52,807,17,INK,True,"lm")
    d.label("N",45,113,15,INK,True)
    d.poly([(45,135),(38,157),(45,153),(52,157)],INK)
    return d


def dashes(d,start,end,color,weight=2,on=8,interval=14):
    ax,ay=start
    dx,dy=end[0]-ax,end[1]-ay
    dist=(dx*dx+dy*dy)**.5
    if dist < 1:
        return
    for i in range(0,int(dist),interval):
        b=min(dist,i+on)
        d.line([(ax+dx*i/dist,ay+dy*i/dist),(ax+dx*b/dist,ay+dy*b/dist)],color,weight)


def garden(d, horizon=472):
    d.poly([(0,horizon+34),(105,horizon-15),(272,horizon+6),(452,horizon-21),
            (540,horizon+1),(540,960),(0,960)],IVORY)
    d.poly([(0,horizon+11),(105,horizon-45),(250,horizon-19),(418,horizon-58),
            (540,horizon-35),(540,horizon),(444,horizon-10),(0,horizon+31)],"#d2ac89")
    for x,y,r in [(5,423,45),(47,394,51),(108,448,36),(499,409,49),(539,380,45),(448,459,33)]:
        d.line([(x,y+35),(x+4,y+91)],"#8d795b",3)
        d.ellipse((x-r,y-r,x+r,y+r*.62),SAGE)
        d.ellipse((x-r*.64,y-r*.83,x+r*.62,y+r*.54),PALE)
    for i in range(8):
        x=i*96-72
        d.line([(x,960),(258+(x-258)*.39,520)],"#dcbea1",1)
    for i in range(4):
        d.line([(0,693+64*i),(540,663+64*i)],"#dcbea1",1)


def cross_section(d, theta):
    # Oblique cutaway projection. Geometry is defined in three dimensions, before projection.
    ox,oy,r = 245,664,194
    height=r
    def project(x,y,z=0):
        return ox+x+y*.19,oy+y*.42-z*.97

    def polar(rad, ang, z=0):
        return project(rad*cos(ang),rad*sin(ang),z)

    def curve(rad,a,b,z=0):
        return [polar(rad,a+(b-a)*i/20,z) for i in range(21)]

    def masonry_band(a,b):
        lower,upper=curve(r,a,b),curve(r,a,b,height)
        d.poly(lower+upper[::-1],HONEY)
        d.poly(upper+curve(r+15,a,b,height)[::-1],IVORY)
        for k in range(1,12):
            d.line(curve(r,a+.013,b-.013,k*height/12), "#b48c6c", .7 if k%3 else 1.2)
        d.line(curve(r,a,b,3),TERRA,1.3)

    # Shadow of masonry outside the illustration and the visible thickness of its base.
    d.ellipse((ox-r-29,oy-10,ox+r+84,oy+r*.48+52),"#dbc4a5")
    under=curve(r+9,0,2*pi,-16)
    d.poly(under,DEEP)
    d.poly(curve(r+9,0,2*pi,-5),TERRA)
    d.poly(curve(r,0,2*pi),SAND)
    for j in range(12):
        a=j*pi/6+.049
        b=a+pi/9
        stone=curve(r-5,a,b)
        d.poly([project(0,0),*stone],IVORY if j%2 else HONEY)
        for k in range(3,12):
            w=(r-5)*k/12
            tick=curve(w,a+.014,b-.014)
            d.line(tick,"#bb9276",.65 if k%3 else 1.2)
    for j in range(6,12):
        a=j*pi/6+.067
        b=(j+1)*pi/6-.067
        masonry_band(a,b)
    # Sectioned white edges at the ends of the retained half-cylinder.
    for a in (pi+.067,2*pi-.067):
        d.poly([polar(r,a),polar(r+15,a),polar(r+15,a,height),polar(r,a,height)],TERRA)
        for j in range(1,10):
            st=height*j/10
            d.line([polar(r+1,a,st),polar(r+14,a,st+4)],HONEY,1.2)

    # The light travels left and down. Rotate the radial path into a retained bay.
    az=radians(315)
    tx,ty=cos(az),sin(az)
    tip=project(0,0,height)
    if theta is not None:
        reach=height/tan(radians(theta))
        target_dist=min(reach,r)
        target_h=max(0,height-r*tan(radians(theta)))
        contact=project(tx*target_dist,ty*target_dist,target_h)
        base=project(tx*target_dist,ty*target_dist)
        if target_h>0:
            d.poly([project(0,-7),project(0,7),project(tx*r,ty*r+6),
                    project(tx*r,ty*r,target_h),project(tx*r,ty*r-8,target_h-7),base],"#877272")
        else:
            d.poly([project(0,-7),project(0,7),
                    project(tx*reach,ty*reach+3),contact],"#837171")

    pillar=[project(-12,1),project(11,1),project(11,1,height),project(-12,1,height)]
    d.poly(pillar,"#bd946f")
    d.poly([project(-12,1),project(-7,1),project(-7,1,height),project(-12,1,height)],IVORY)
    px,py=tip
    d.ellipse((px-12,py-4,px+11,py+4),IVORY)
    if theta is None:
        return

    k=height*1.27
    incoming=project(-tx*k,-ty*k,height+k*tan(radians(theta)))
    if incoming[1]<160:
        t=(tip[1]-190)/(tip[1]-incoming[1])
        incoming=(tip[0]+(incoming[0]-tip[0])*t,190)
    # Keep the Sun graphic on the ray so the geometry reads as daylight.
    d.disc(*incoming,24,GOLD)
    dashes(d,incoming,tip,"#886831",1.5,6,11)
    dashes(d,tip,contact,TEAL,2.3,8,13)
    d.disc(*contact,9,IVORY,TEAL,2)
    d.disc(*contact,3,TEAL)
    return contact


def cutaways():
    for name,angle,caption in [
        ("06-shadow-on-the-wall.png",28,"WALL"),
        ("07-shadow-on-the-floor.png",62,"FLOOR"),
    ]:
        d=Drawing(BLUE)
        garden(d)
        point=cross_section(d,angle)
        if point is not None:
            tx,ty=point
            if caption=="WALL":
                d.line([(tx+9,ty),(419,ty),(435,ty-44)],TEAL,1.2)
            else:
                d.line([(tx,ty+12),(tx,ty+48),(tx+73,ty+48)],TEAL,1.2)
            lx,ly=(431,ty-61) if caption=="WALL" else (tx+77,ty+49)
            d.label(caption,lx,ly,14,TEAL,True,"lm")
        d.save(name)


def angle_plate():
    d=Drawing(BLUE)
    garden(d,493)
    x0,y0,R=95,714,318
    xt,yt=x0+R,y0-R
    d.poly([(x0-28,y0),(xt,y0),(xt+52,y0+38),(x0-13,y0+38)],HONEY)
    d.poly([(x0-13,y0+38),(xt+52,y0+38),(xt+52,y0+64),(x0-13,y0+64)],TERRA)
    d.poly([(xt,yt),(xt+52,yt+18),(xt+52,y0+38),(xt,y0)],SAND)
    d.poly([(xt,yt),(xt+52,yt+18),(xt+65,yt+10),(xt+18,yt-9)],IVORY)
    d.poly([(xt+52,yt+18),(xt+65,yt+10),(xt+65,y0+48),(xt+52,y0+64)],DEEP)
    for i in range(1,20):
        t=i*R/20
        l=13 if i%4 else 21
        d.line([(x0+t,y0),(x0+t+8,y0+l)],TERRA,1.1)
        d.line([(xt,y0-t),(xt+l,y0-t+l*.34)],TERRA,1.1)
    d.poly([(x0,y0),(x0+18,y0+13),(xt+11,y0+12),(xt,y0)],"#80736c")
    d.rect((x0-13,yt,x0+13,y0),SAND)
    d.rect((x0-13,yt,x0-7,y0),IVORY)
    d.ellipse((x0-13,yt-3,x0+13,yt+4),IVORY)
    dashes(d,(0,yt-x0),(xt,y0),TEAL,3,8,14)
    dashes(d,(xt-138,y0),(xt,y0),TEAL,1.1,5,9)
    d.arc(xt,y0,112,180,225,TEAL,2.2)
    d.label("45°",xt-153,y0-68,54,TEAL,True)
    d.disc(xt,y0,10,IVORY,TEAL,2)
    d.disc(xt,y0,3,TEAL)
    d.line([(xt-1,y0+15),(xt-1,819),(318,819)],TEAL,1.2)
    d.label("WALL / FLOOR",312,820,15,TEAL,True,"rm")
    d.save("08-the-45-degree-reading.png")


if __name__ == "__main__":
    map_jaipur().save("01-jaipur-map.png")
    cutaways()
    angle_plate()
