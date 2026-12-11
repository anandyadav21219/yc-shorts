"""Draw the original full-bleed Ram Yantra plates and the shot plan."""
from math import cos, pi, radians, sin, tan
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
PAPER = "#ecd8b7"
CREAM = "#fff0ce"
SAND = "#d8aa83"
CLAY = "#bd785d"
RUST = "#a15749"
INK = "#253441"
DARK = "#172731"
SLATE = "#3e5159"
TEAL = "#007c73"
MINT = "#a7e1c2"
SUN = "#efc36e"
RULER = "#985c48"
DAY_SKY = "#d6ddd3"

# Start frames follow audible phrase boundaries, with early cuts on selected reveals.
SHOTS = [
    (0.00, "sun-question", "सूरज कितना ऊपर है?", "Sun over the instrument, engraving marks below"),
    (1.50, "answer", "जवाब", "Stone wall and a single tip of shadow"),
    (3.24, "wall-answer", "इस दीवार पर है।", "The isolated wall scale in close-up"),
    (5.13, "jaipur", "जयपुर के जंतर मंतर में", "Courtyard view with both Ram Yantra enclosures and an observer for scale"),
    (6.91, "circle", "गोल दीवार के बीच", "Overhead view with segmented radial floor"),
    (8.33, "pillar", "एक खंभा है।", "View from inside a bay with the central pillar and raised stone sectors"),
    (9.70, "low-sun", "सुबह उसकी छाया", "A low morning Sun outside the circular enclosure"),
    (11.13, "morning-wall", "दीवार पर पड़ती है।", "Section showing the shadow reaching the wall"),
    (12.70, "sun-rises", "सूरज काफ़ी ऊपर चढ़े,", "A higher Sun with a steeper ray"),
    (14.57, "floor-landing", "तो छाया फर्श पर", "A true-scale section with the tip on the graduated floor"),
    (15.94, "floor-close", "आ जाती है।", "The same geometry in a tighter new illustration on the floor and graduations"),
    (16.87, "tip", "अब छाया का सिरा देखो।", "Detail of the dark shadow against the warm stone"),
    (18.84, "notch", "वो जिस निशान पर पड़े,", "Floor graduations at the tip"),
    (20.67, "horizon", "उससे सूरज की", "Sun’s angle from a flat horizon, in profile"),
    (22.20, "altitude", "ऊँचाई पता चलती है।", "The upward angle highlighted in the section"),
    (23.51, "junction", "दीवार और फर्श के जोड़ पर पड़े?", "Shadow at the floor-wall joint"),
    (25.28, "junction-detail", "पड़े?", "Close detail of the corner to set up the number"),
    (26.20, "forty-five", "सूरज पैंतालीस डिग्री ऊपर।", "Exact forty-five-degree side elevation"),
    (28.64, "ram-yantra", "इसे कहते हैं", "A second exterior view establishes the instrument’s silhouette"),
    (29.62, "ram-name", "राम यंत्र।", "The instrument from a higher angle with its name overlaid"),
    (30.93, "try-the-scale", "अगर फर्श पर छाया का सिरा", "Overhead floor scale and the current shadow"),
    (32.60, "nearer", "खंभे के और पास आए,", "Shorter shadow from the same central pillar"),
    (34.48, "up-or-down", "तो सूरज ऊपर गया या नीचे?", "Section with the shadow and an open choice"),
    (36.46, "comment", "कमेंट में बताओ।", "An engraved scale as the backdrop for a comment prompt"),
    (38.45, "subscribe", "ऐसी और कहानियों के लिए व्हाय भाई चैनल को सब्सक्राइब करो!",
     "Held end plate so the channel name and subscribe cue can arrive on one picture"),
]
END = 42.605714
SCALE = 2


class Plate:
    def __init__(self, background):
        self.image = Image.new("RGB", (540 * SCALE, 960 * SCALE), background)
        self.d = ImageDraw.Draw(self.image)

    def point(self, point):
        return tuple(round(value * SCALE) for value in point)

    def poly(self, points, color):
        self.d.polygon([self.point(p) for p in points], fill=color)

    def line(self, points, color, width=1):
        self.d.line([self.point(p) for p in points], fill=color, width=round(width * SCALE), joint="curve")

    def rect(self, box, color):
        self.d.rectangle(self.point(box), fill=color)

    def ellipse(self, box, color):
        self.d.ellipse(self.point(box), fill=color)

    def disc(self, x, y, r, color):
        self.ellipse((x-r, y-r, x+r, y+r), color)

    def arc(self, box, start, end, color, width=1):
        self.d.arc(self.point(box), start, end, fill=color, width=round(width * SCALE))

    def finish(self, file, texture):
        # A restrained paper texture sits under all separately rendered type.
        Image.blend(self.image, texture, 0.029).save(file, optimize=False)


def terrain(p, baseline=463, light=True):
    back = "#dfbea0" if light else "#324750"
    near = "#cc9c78" if light else "#263b46"
    p.poly([(0, baseline+70), (0, baseline+3), (70, baseline-26), (135, baseline+3),
            (226, baseline-61), (304, baseline-8), (406, baseline-39),
            (540, baseline+7), (540, 960), (0, 960)], back)
    p.poly([(0, baseline+72), (91, baseline+32), (188, baseline+56),
            (290, baseline+4), (391, baseline+45), (482, baseline+10),
            (540, baseline+31), (540, 960), (0, 960)], near)


def courtyard(p, sun, horizon=514, foreground=750):
    """Daylight location plate, with the open stone court around the instrument."""
    sx, sy, sr = sun
    p.disc(sx, sy, sr, SUN)
    for x, y, width in ((-19, 335, 91), (398, 272, 185)):
        p.poly([(x,y),(x+width*.26,y-5),(x+width*.55,y-17),
                (x+width*.8,y-11),(x+width,y+2),(x+width*.28,y+7)],
               "#e5e6d7")
    p.poly([(0,horizon-21),(78,horizon-41),(253,horizon-21),
            (378,horizon-62),(540,horizon-89),(540,horizon+89),(0,horizon+78)], "#c79a75")
    p.poly([(0,horizon-21),(78,horizon-41),(253,horizon-21),
            (378,horizon-62),(540,horizon-89),(540,horizon-76),(379,horizon-53),
            (256,horizon-11),(78,horizon-30),(0,horizon-10)], "#ead3b1")
    for x, height, width in ((37,80,57), (109,117,58), (481,154,82), (521,133,70)):
        y = horizon-10
        p.poly([(x-4,y),(x-1,y-height*.78),(x+4,y-height*.78),(x+5,y)],"#806b54")
        for dx, dy, size in ((-.39,.39,.58),(.31,.54,.66),(-.11,.68,.76),(.29,.82,.54)):
            cx, cy = x+width*dx, y-height*dy
            p.ellipse((cx-width*size/2,cy-height*.21,cx+width*size/2,cy+height*.21),
                      "#7d8870" if dx<0 else "#96977a")
    p.poly([(0,horizon+52),(540,horizon+16),(540,960),(0,960)], "#d5b08d")
    p.poly([(0,foreground+98),(540,foreground-107),(540,960),(0,960)], "#e0bd99")
    for row_y in (foreground+45, foreground+102, foreground+172):
        p.line([(0,row_y),(540,row_y-168)], "#c69c79",1)
    for x in range(-270,640,96):
        p.line([(x+25,960),(276+(x-276)*.66,foreground-100)], "#c69c79",1)


def observer(p, x, y, h):
    """A restrained 2D figure looking toward the masonry scale from the path."""
    def shape(points, tint):
        p.poly([(x+dx*h,y+dy*h) for dx,dy in points],tint)

    p.ellipse((x-h*.18,y-h*.024,x+h*.34,y+h*.07), "#a8836c")
    shape([(-.06,-.46),(.08,-.46),(.13,-.07),(.18,-.016),(.07,.003),(.015,-.035),
           (-.012,-.28),(-.045,-.028),(-.105,-.02),(-.104,-.067)], "#5d5147")
    shape([(-.08,-.72),(.085,-.73),(.108,-.61),(.083,-.46),(.107,-.29),
           (-.112,-.32),(-.1,-.52),(-.12,-.64)], "#f0dbb4")
    shape([(.015,-.71),(.09,-.71),(.112,-.61),(.075,-.52),(.23,-.55),
           (.237,-.51),(.064,-.447),(-.001,-.48),(-.026,-.58)], "#bf9169")
    shape([(-.007,-.92),(.09,-.89),(.11,-.83),(.158,-.808),(.115,-.78),
           (.103,-.73),(.061,-.718),(.057,-.676),(-.04,-.702),(-.06,-.81)], "#88604a")
    shape([(-.094,-.89),(-.077,-.965),(-.003,-1),(.088,-.976),
           (.128,-.94),(.132,-.895),(.04,-.86),(-.066,-.867)], "#9d6151")
    shape([(-.077,-.947),(.087,-.966),(.104,-.944),(-.055,-.91)], "#c78563")
    p.line([(x-h*.081,y-h*.48),(x+h*.082,y-h*.47)],"#aa7061",2)


def orbit(p, cx, cy, r, start, end, color, width=1):
    p.arc((cx-r, cy-r, cx+r, cy+r), start, end, color, width)


def dot_line(p, a, b, color, width=2, on=10, period=16):
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = (dx*dx + dy*dy) ** .5
    for i in range(0, int(length), period):
        stop = min(length, i+on)
        p.line([(a[0]+dx*i/length, a[1]+dy*i/length),
                (a[0]+dx*stop/length, a[1]+dy*stop/length)], color, width)


def instrument(p, ox=270, oy=570, radius=192, depth=.43, height=180, rotation=0, night=False):
    """Project a simplified circular masonry instrument with alternating floor sectors."""
    def xy(r, a, z=0):
        return (ox + r*cos(a), oy + r*sin(a)*depth-z)

    def strip(r, a, b, z=0):
        return [xy(r, a+(b-a)*i/12, z) for i in range(13)]

    base = "#a66c58" if not night else "#304953"
    p.ellipse((ox-radius-12, oy-radius*depth+17, ox+radius+12, oy+radius*depth+35), base)
    p.ellipse((ox-radius, oy-radius*depth, ox+radius, oy+radius*depth), RUST if not night else SLATE)
    for i in range(12):
        a = i*pi/6 + rotation
        b = a + pi/10
        points = strip(radius*.95, a, b)
        p.poly([(ox, oy), *points], SAND if i%2==0 else "#e0b590")
        for j in range(4, 14):
            div = radius*(.26+j*.046)
            p.line(strip(div, a+.035, b-.035), RULER, 1)

    def wall(start, stop, front):
        # Open upper rim, graduated interior and small breaks between masonry bays.
        for j in range(start, stop):
            a, b = j*pi/18 + .018, (j+1)*pi/18 - .018
            bottom, top = strip(radius, a, b), strip(radius, a, b, height)
            tint = (["#bf9370", "#d7ac83", "#deb995"] if not night else ["#435861", "#3b535c", "#597078"])
            p.poly(bottom + top[::-1], tint[j%3])
            p.poly(top + strip(radius+9, a, b, height-3)[::-1], CREAM if not night else "#748982")
            if not night:
                for z in (height*.07,height*.14,height*.92):
                    p.line(strip(radius+1,a,b,z), "#b58a67",2)
            if not front:
                for k in range(1, 8):
                    z = height*(.08*k+.12)
                    p.line(strip(radius, a+.035, b-.035, z), RULER if not night else "#809088", 1)
            else:
                p.line(strip(radius, a, b, height*.62), RUST if not night else DARK, 3)

    wall(18, 36, False)
    p.poly([(ox, oy), (ox+13, oy-4), (ox+111, oy+26), (ox+102, oy+36)],
           "#9e6352" if not night else "#293b45")
    column(p, ox, oy, height, 29 if radius>130 else 20, night)
    wall(0, 3, True)
    wall(15, 18, True)


def column(p, x, y, height, width, night=False):
    side, face, lit = (SLATE, "#626d68", "#bac3a2") if night else (RUST, CLAY, CREAM)
    top = y-height
    p.ellipse((x-width*.63, y-9, x+width*.63, y+10), side)
    p.poly([(x-width/2, y), (x-width/2, top), (x+width/2, top), (x+width/2, y)], face)
    p.poly([(x-width/2, y), (x-width/2, top), (x-width/7, top), (x-width/7, y+2)], lit)
    p.ellipse((x-width/2, top-5, x+width/2, top+5), lit)


def overhead(p, width=220, shadow=0, turn=-.10, center=(260, 570), dark=False):
    x, y = center
    p.ellipse((x-width-8, y-width+11, x+width+8, y+width+22), RUST if not dark else DARK)
    p.disc(x, y, width, CLAY if not dark else SLATE)
    p.disc(x, y, width-20, RUST if not dark else DARK)
    for j in range(12):
        a, b = turn+j*pi/6, turn+j*pi/6+pi/9
        rays = [a+(b-a)*i/14 for i in range(15)]
        p.poly([(x,y)]+[(x+(width-21)*cos(t), y+(width-21)*sin(t)) for t in rays],
               SAND if j%2==0 else PAPER)
        for n in range(5, 14):
            r = (width-22)*n/14
            p.line([(x+r*cos(t), y+r*sin(t)) for t in rays[1:-1]], RULER, 1)
    if shadow:
        dx, dy = shadow*.91, shadow*.42
        p.poly([(x-13,y+7),(x+2,y-12),(x+dx+3,y+dy-4),(x+dx-5,y+dy+8)], INK)
    p.disc(x, y, 25, RUST)
    p.disc(x-4, y-4, 18, CREAM)


def section(p, angle, ox=102, oy=667, radius=312, night=False, beam=True):
    """A true-scale radial section. Wall height, central height and radius agree."""
    wall = ox+radius
    top = oy-radius
    terra = CLAY if not night else SLATE
    slab = "#bc7d62" if not night else "#3e5860"
    floor_tint = SAND if not night else "#688179"
    p.poly([(0,oy+60),(wall,oy+60),(wall+45,oy+85),(540,oy+95),(540,960),(0,960)], slab)
    p.poly([(ox-40,oy),(wall,oy),(wall+42,oy+41),(ox-23,oy+41)], floor_tint)
    p.poly([(ox-23,oy+41),(wall+42,oy+41),(wall+42,oy+61),(ox-23,oy+61)], RUST if not night else DARK)
    p.poly([(wall,top),(wall+42,top+20),(wall+42,oy+41),(wall,oy)], terra)
    p.poly([(wall,top),(wall+42,top+20),(wall+61,top+10),(wall+21,top-9)], CREAM if not night else "#67867e")
    p.poly([(wall+42,top+20),(wall+61,top+10),(wall+61,oy+46),(wall+42,oy+61)], RUST if not night else DARK)
    for i in range(1, 20):
        t = i*radius/20
        w = 17 if i%5==0 else 9
        p.line([(ox+t,oy),(ox+t+8,oy+w)], RULER if not night else DARK, 2)
        p.line([(wall,oy-t),(wall+w,oy-t+w*.47)], RULER if not night else DARK, 2)
    # Compute the first surface intersected by the ray from the pillar tip.
    floor_dx = radius/tan(radians(angle))
    point = (ox+floor_dx,oy) if floor_dx <= radius else (wall,top+radius*tan(radians(angle)))
    px, py = point
    if floor_dx <= radius:
        p.poly([(ox,oy),(ox+18,oy+14),(px+9,py+11),(px,py)], INK)
    else:
        p.poly([(ox,oy),(wall,oy),(wall,py),(wall+11,py+8),(wall+17,oy+12),(ox+13,oy+19)], INK)
    column(p, ox, oy, radius, 30, night)
    if beam:
        tan_angle = tan(radians(angle))
        left = max(-60, ox + (58-top)/tan_angle)
        oy_light = top+(left-ox)*tan_angle
        dot_line(p, (left,oy_light), (ox,top), RULER if not night else MINT, 3)
        dot_line(p, (ox,top), point, TEAL if not night else MINT, 2)
    p.disc(px, py, 6, TEAL if not night else MINT)
    return point


def macro(p, mode):
    p.poly([(0,0),(540,0),(540,617),(0,489)], CLAY)
    p.poly([(0,489),(540,617),(540,960),(0,960)], SAND)
    for i in range(7):
        y = 89+i*58
        p.line([(0,y),(540,y+127)], "#ad6c56", 1)
    for i in range(15):
        x = i*39-5
        y = 489+x*.237
        if mode == "notch":
            p.line([(x, y),(x-147,960)], RULER, 2)
        else:
            p.line([(x,y),(x-16,y+27+(i%3==0)*12)], RULER, 3)
    tip = (343,571)
    if mode == "wall":
        tip = (341, 449)
        p.poly([(0,287),(0,451),tip], INK)
    elif mode == "corner":
        p.poly([(0,615),(0,833),tip], INK)
    else:
        tip = (310,664)
        p.poly([(0,709),(0,862),tip], INK)
    p.disc(*tip, 6, TEAL)
    return tip


def render(name):
    if name == "sun-question":
        p = Plate(INK)
        terrain(p, 617, False)
        p.disc(290,329,98,SUN)
        for r in (115,136):
            orbit(p,290,329,r,191,335,"#778579",1)
        p.poly([(0,821),(540,737),(540,960),(0,960)],DARK)
        for x in range(30,540,34):
            y = 821-x*.156
            p.line([(x,y),(x+7,y+16)],"#6e7e77",2)
        instrument(p, 281, 776, 167, .35, 121, night=True)
    elif name in {"answer", "wall-answer", "tip", "notch", "junction-detail", "floor-close"}:
        p = Plate(CLAY)
        mode = {"answer":"wall", "wall-answer":"wall", "tip":"floor",
                "notch":"notch", "junction-detail":"corner", "floor-close":"floor"}[name]
        if name == "wall-answer":
            # An independent print plate, with a frontal wall reading.
            p.rect((0,704,540,960),PAPER)
            p.poly([(0,178),(540,257),(540,704),(0,704)], SAND)
            for y in range(305,665,31):
                p.line([(352,y),(418,y+8),(452,y+8)], RULER, 2)
            p.poly([(0,481),(0,596),(398,524)],INK)
            p.disc(398,524,7,TEAL)
        elif name == "floor-close":
            p = Plate(PAPER)
            p.poly([(0,413),(540,542),(540,960),(0,960)],SAND)
            for x in range(-40,700,35):
                p.line([(x,413+x*.24),(x-207,960)],RULER,1)
            p.poly([(0,567),(0,741),(302,637)],INK)
            p.disc(302,637,7,TEAL)
        else:
            macro(p, mode)
    elif name == "comment":
        p = Plate(PAPER)
        p.poly([(0,515),(540,438),(540,960),(0,960)],SAND)
        p.poly([(0,788),(540,561),(540,694),(0,872)],CLAY)
        for x in range(-90,640,32):
            y = 788-x*.42
            p.line([(x,y),(x+15,y+37 if x%3==0 else y+24)],RULER,2)
        p.poly([(0,783),(0,854),(295,669)],INK)
        p.disc(295,669,6,TEAL)
    elif name in {"jaipur", "ram-yantra", "ram-name"}:
        night = name != "jaipur"
        p = Plate(INK if night else DAY_SKY)
        if night:
            terrain(p,508,False)
            p.disc(337,325,73,SUN)
        else:
            courtyard(p,(376,297,46),504,751)
        if name == "ram-name":
            instrument(p,263,655,204,.49,162,rotation=.25,night=True)
        elif night:
            instrument(p,263,613,195,.43,189,rotation=.09,night=True)
        else:
            instrument(p,192,563,147,.33,136,rotation=-.1)
            instrument(p,330,705,181,.38,174,rotation=.13)
            observer(p,108,781,104)
    elif name in {"circle", "try-the-scale", "nearer"}:
        p = Plate(PAPER)
        for r in (264,280,301):
            orbit(p,257,569,r,197,340,"#c19a7d")
        if name == "circle":
            overhead(p,218)
        else:
            overhead(p,222,159 if name=="try-the-scale" else 89,
                     turn=-.18,center=(254,537) if name=="nearer" else (250,544))
    elif name == "pillar":
        p=Plate(DAY_SKY)
        courtyard(p,(107,321,51),478,781)
        for i in range(7):
            x = i*88-42
            y = 386+abs(x-270)*.24
            p.poly([(x,y),(x+65,y-9),(x+80,693),(x+2,686)], "#cca27e" if i%2 else SAND)
            p.line([(x,y),(x+65,y-9)],CREAM,5)
            for j in range(8):
                depth = 472+j*21
                p.line([(x+9,depth),(x+39,depth-2)],RULER,1)
        p.poly([(0,674),(267,618),(540,683),(540,960),(0,960)],RUST)
        for index in range(8):
            x = -226+index*141
            p.poly([(268+(x-268)*.085,660),(x,960),(x+96,960),(268+(x+96-268)*.085,660)],
                   SAND if index%2 else "#dcb693")
            for j in range(1,7):
                depth = j/7
                p.line([(268+(x-268)*depth,660+300*depth),
                        (268+(x+96-268)*depth,660+300*depth)],RULER,1)
        p.poly([(241,686),(283,673),(481,824),(427,837)],"#8e6658")
        column(p,262,684,402,72)
        observer(p,123,822,146)
    elif name in {"low-sun", "sun-rises"}:
        p=Plate(DAY_SKY)
        sun=(114,408,50) if name=="low-sun" else (151,309,55)
        courtyard(p,sun,530,763)
        instrument(p,292 if name=="low-sun" else 250,680,186,.38,173,rotation=.16)
        observer(p,454 if name=="low-sun" else 455,819,118)
    elif name in {"morning-wall","floor-landing","altitude","junction","forty-five","up-or-down"}:
        night = name in {"forty-five","up-or-down"}
        p=Plate(INK if night else PAPER)
        angle={"morning-wall":28,"floor-landing":61,"altitude":57,"junction":45,
               "forty-five":45,"up-or-down":68}[name]
        y={"morning-wall":669,"floor-landing":667,"altitude":697,"junction":644,
           "forty-five":672,"up-or-down":670}[name]
        x={"morning-wall":102,"floor-landing":102,"altitude":105,"junction":94,
           "forty-five":96,"up-or-down":122}[name]
        section(p,angle,x,y,night=night)
        if name in {"altitude","forty-five"}:
            top=y-312
            orbit(p,x,top,68,0,angle,MINT if night else TEAL,3)
            dot_line(p,(x,top),(x+145,top),MINT if night else TEAL,1,4,10)
    elif name == "horizon":
        p=Plate(INK)
        terrain(p,698,False)
        p.disc(399,340,63,SUN)
        p.line([(52,680),(488,680)],"#81978c",2)
        dot_line(p,(73,679),(399,340),MINT,3)
        orbit(p,73,679,142,314,360,MINT,3)
        for x in range(63,473,26):
            p.line([(x,680),(x,693)],"#81978c",2)
    else:
        p=Plate(DARK)
        p.disc(274,350,127,SUN)
        for r in (145,162,179):
            orbit(p,274,350,r,186,354,"#506d67",1)
        p.poly([(0,705),(540,650),(540,960),(0,960)],INK)
        instrument(p,276,614,181,.39,133,night=True)
    return p


def main():
    folder = ROOT / "generated-images"
    folder.mkdir(exist_ok=True)
    texture = Image.effect_noise((1080, 1920), 17).convert("RGB")
    drawing_specs = ROOT / "shots"
    drawing_specs.mkdir(exist_ok=True)
    for i, (_, name, _, _) in enumerate(SHOTS, 1):
        render(name).finish(folder / f"{i:02d}-{name}.png", texture)
    body = [
        "# Ram Yantra — 9:16 shot plan",
        "",
        "1–3 ask the opening question. 4–11 place the instrument and follow the moving shadow. "
        "12–20 show how to take the reading. 21–25 give the viewer a reading to try and close.",
        "",
        "| # | start | on screen | words | picture | source |",
        "|---|---:|---:|---|---|---|",
    ]
    for i, (when,name,words,picture) in enumerate(SHOTS,1):
        end = SHOTS[i][0] if i < len(SHOTS) else END
        slug = f"{i:02d}-{name}"
        body.append(f"| {i:02d} | {when:.2f} | {end-when:.2f} | {words} | {picture} | `shots/{slug}.md` |")
        (drawing_specs / f"{slug}.md").write_text(
            f"# {picture}\n\n{words}\n\n"
            "Original 9:16 editorial vector plate. Use sandstone, parchment and muted clay for masonry, "
            "slate for shadow and teal for the reading point. A faint even paper grain sits over the flat fills. "
            "Keep the image full bleed. Type and animated marks sit in the edit.\n\n"
            f"Rendered by `illustrate.py` to `generated-images/{slug}.png`.\n",
            encoding="utf-8",
        )
    body += ["", "The morning and floor sections use the same drawing scale so the audience can compare the readings. "
             "The angle and the instrument name arrive before their associated words. The 45-degree plate holds "
             "while the corner and number are revealed. The last plate holds for the two parts of the subscribe line.",
             "", "Artwork is drawn by `illustrate.py` from the drawing descriptions in this table."]
    (ROOT/"shots-00-42s.md").write_text("\n".join(body)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
