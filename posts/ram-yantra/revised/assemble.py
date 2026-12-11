"""Build the full map-to-courtyard Ram Yantra edit from the approved image set."""
from __future__ import annotations

from math import cos, pi, radians, sin, tan
from pathlib import Path
import sys
import tempfile
from zipfile import ZIP_STORED, ZipFile

from PIL import Image, ImageOps

import draw

ROOT = Path(__file__).resolve().parent
SHORT = ROOT.parent / "short"
sys.path.insert(0, str(SHORT))
from finish import Label, compose, ease, render_labels

INTAKE = ROOT / "artwork" / "generated-images"
CUT = ROOT / "full" / "generated-images"
KEY = ROOT / "generated-images"
OUT = ROOT / "ram-yantra-map-to-cutaway.mp4"
SIZE = (1080,1920)
ACORN = "#273a37"
PAPER = "#fff0d7"
DARK_TEAL = "#105b56"

SHOTS = [
    (0.00,"jaipur-map","सूरज कितना ऊपर है?","Jaipur locator with the question landing immediately"),
    (1.49,"map-push","जवाब","Tighter locator view follows the pin into Jaipur"),
    (3.24,"city-aerial","इस दीवार पर है।","Real-world aerial illustration, centered on the observatory"),
    (5.12,"site-zoom","जयपुर के जंतर मंतर में","Matched zoom follows the same site down from above"),
    (6.90,"courtyard","गोल दीवार के बीच","Ground-level exterior establishes the circular wall"),
    (8.23,"open-structure","एक खंभा","Matched cutaway opens the same walls"),
    (9.10,"pillar-low","है।","Low angle inside the stone instrument anchors the central pillar"),
    (9.71,"morning-courtyard","सुबह उसकी छाया","Morning view shows the low Sun and long shadow"),
    (11.10,"wall-shadow","दीवार पर पड़ती है।","Open construction proves the tip hits its wall"),
    (12.70,"sun-rising","सूरज काफ़ी ऊपर चढ़े,","A new calculated cutaway shows the steeper ray"),
    (14.58,"floor-shadow","तो छाया फर्श पर","Higher Sun moves the tip onto the stone floor"),
    (15.92,"floor-push","आ जाती है।","Move closer to the slab where the shadow lands"),
    (16.87,"shadow-tip","अब छाया का सिरा देखो।","Close drawing of engraved stone and a hard dark tip"),
    (18.85,"engraved-scale","वो जिस निशान पर पड़े,","Matching macro push toward the actual measurement marks"),
    (20.68,"angle-section","उससे सूरज की","True-scale section makes the solar ray and horizontal leg readable"),
    (22.18,"angle-arc","ऊँचाई पता चलती है।","An angle arc marks the reading without giving away the number"),
    (23.51,"stone-junction","दीवार और फर्श के जोड़ पर","Grounded close-up establishes where stone wall and floor meet"),
    (25.25,"exact-junction","पड़े?","Match the exact meeting point to the ray in the section"),
    (26.18,"forty-five","सूरज पैंतालीस डिग्री ऊपर।","Hold the exact 45-degree reading while each overlay settles"),
    (28.63,"return-courtyard","इसे कहते हैं","Return out of the diagram to the paired sandstone structures"),
    (29.62,"name","राम यंत्र।","Move in slightly on the instrument while its name appears"),
    (30.93,"overhead-reading","अगर फर्श पर छाया का सिरा","Top-down real geometry of the circular graduated floor"),
    (32.61,"shorter-reading","खंभे के और पास आए,","Same orientation, physically shortened shadow on the floor"),
    (34.47,"quiz","तो सूरज ऊपर गया या नीचे?","Section isolates the new landing point and leaves the answer open"),
    (36.43,"comment","कमेंट में बताओ।","Return to the raised stone scale with the comment prompt"),
    (38.45,"subscribe","ऐसी और कहानियों के लिए व्हाय भाई चैनल को सब्सक्राइब करो!",
     "Wider courtyard plate holds while the name and subscribe cue land"),
]

LABELS = [
    Label("jaipur-map",.00,"सूरज कितना ऊपर?",269,180,43,PAPER,ACORN,"Clear upper map area"),
    Label("map-push",1.94,"जयपुर",270,231,46,PAPER,ACORN,"Above the destination marker"),
    Label("city-aerial",3.25,"इस दीवार पर",262,179,39,PAPER,ACORN,"Above the highlighted compound"),
    Label("site-zoom",5.12,"जंतर मंतर",261,152,46,PAPER,ACORN,"Above the aerial enclosure pair"),
    Label("courtyard",7.02,"गोल दीवार",273,182,43,PAPER,ACORN,"Over the sky and below the interface area"),
    Label("pillar-low",9.11,"बीच में खंभा",262,742,37,PAPER,ACORN,"At the foot of the frame below the pillar"),
    Label("morning-courtyard",9.72,"सुबह",340,163,43,PAPER,ACORN,"To the right of the low morning Sun"),
    Label("wall-shadow",11.27,"छाया दीवार पर",271,185,43,PAPER,ACORN,"Sky above the cutaway"),
    Label("sun-rising",12.78,"सूरज ऊपर",281,165,44,ACORN,None,"Above the steepening ray"),
    Label("floor-shadow",14.77,"छाया फर्श पर",337,171,40,PAPER,ACORN,"Clear sky to the right of the Sun"),
    Label("shadow-tip",17.43,"छाया का सिरा",270,195,44,PAPER,ACORN,"In the upper third clear of the tip"),
    Label("engraved-scale",19.37,"यह निशान",358,375,42,PAPER,ACORN,"On plain stone below the engraved ticks"),
    Label("angle-arc",22.24,"सूरज का कोण",277,181,48,PAPER,ACORN,"Above the measured angle"),
    Label("stone-junction",23.71,"दीवार और फर्श",263,181,42,PAPER,ACORN,"Above the stone corner"),
    Label("exact-junction",25.29,"ठीक यहाँ",267,171,47,PAPER,ACORN,"Above the meeting point"),
    Label("forty-five",26.58,"सूरज की ऊँचाई",264,183,48,PAPER,ACORN,"Above the printed 45-degree arc"),
    Label("name",29.66,"राम यंत्र",271,166,54,PAPER,ACORN,"Upper sky and trees"),
    Label("shorter-reading",32.84,"खंभे के पास",272,173,46,PAPER,ACORN,"Above the tracked shadow"),
    Label("quiz",34.53,"सूरज ऊपर गया",269,166,44,PAPER,ACORN,"Upper sky"),
    Label("quiz",35.26,"या नीचे?",268,226,44,PAPER,ACORN,"Second line of the question"),
    Label("comment",37.01,"कमेंट में बताओ",267,334,46,PAPER,ACORN,"Below the discussion icon"),
    Label("subscribe",39.83,"व्हाय भाई",273,693,51,PAPER,ACORN,"Over the courtyard paving"),
    Label("subscribe",41.02,"सब्सक्राइब करो",271,767,37,PAPER,DARK_TEAL,"Just below the channel name"),
]
TAPS=[(3.44,585),(8.26,440),(11.58,552),(14.96,645),(19.72,683),(26.61,829)]


def at(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def push(image, center, fraction):
    """A matched change in camera scale with no change in aspect ratio."""
    x,y=center
    width,height=image.size
    half_w,half_h=width*fraction/2,height*fraction/2
    x=max(half_w,min(width/2*x,width-half_w))
    y=max(half_h,min(height/2*y,height-half_h))
    return image.crop((round(x-half_w),round(y-half_h),round(x+half_w),round(y+half_h)))


def camera(image, name, elapsed):
    # In the aerial, finish on the very same crop used for the next still.
    if name == "map-push":
        t=ease(elapsed/1.74)
        center=(1,1+.025*t)
        fraction=1-.12*t
    elif name == "city-aerial":
        t=ease(elapsed/1.85)
        center=(1-.06*t,1+.16*t)
        fraction=1-.45*t
    else:
        return image.copy()
    return push(image,center,fraction).resize(SIZE,Image.Resampling.BICUBIC)


def profile(angle, arc=False):
    d=draw.Drawing(draw.BLUE)
    draw.garden(d,493)
    ox,oy,r=100,704,309
    wx,top=ox+r,oy-r
    d.poly([(ox-30,oy),(wx,oy),(wx+49,oy+34),(ox-16,oy+34)],draw.HONEY)
    d.poly([(ox-16,oy+34),(wx+49,oy+34),(wx+49,oy+61),(ox-16,oy+61)],draw.TERRA)
    d.poly([(wx,top),(wx+49,top+17),(wx+49,oy+34),(wx,oy)],draw.SAND)
    d.poly([(wx,top),(wx+49,top+17),(wx+63,top+8),(wx+18,top-9)],draw.IVORY)
    d.poly([(wx+49,top+17),(wx+63,top+8),(wx+63,oy+48),(wx+49,oy+61)],draw.DEEP)
    for i in range(1,20):
        t=i*r/20
        w=11 if i%4 else 19
        d.line([(ox+t,oy),(ox+t+7,oy+w)],draw.TERRA,1)
        d.line([(wx,oy-t),(wx+w,oy-t+w*.41)],draw.TERRA,1)
    reach=r/tan(radians(angle))
    px,py=(ox+reach,oy) if reach < r-1e-8 else (wx,top+r*tan(radians(angle)))
    if abs(angle-45)<1e-8:
        px,py=wx,oy
    d.poly([(ox,oy),(ox+13,oy+14),(px+9,oy+10),(px,oy)],"#8c7467")
    if py<oy-1:
        d.poly([(px,oy),(px,py),(px+7,py+6),(px+7,oy+10)],"#8c7467")
    d.rect((ox-10,top,ox+13,oy),draw.SAND)
    d.rect((ox-10,top,ox-4,oy),draw.IVORY)
    d.ellipse((ox-10,top-3,ox+13,top+3),draw.IVORY)
    ly=max(227,top-ox*tan(radians(angle)))
    lx=ox-(top-ly)/tan(radians(angle))
    draw.dashes(d,(lx,ly),(ox,top),"#997f4d",1.5)
    draw.dashes(d,(ox,top),(px,py),draw.TEAL,2.5)
    if arc:
        draw.dashes(d,(px-142,py),(px,py),draw.TEAL,1.1,5,9)
        d.arc(px,py,106,180,180+angle,draw.TEAL,2.1)
    d.disc(px,py,8,draw.IVORY,draw.TEAL,2)
    d.disc(px,py,3,draw.TEAL)
    return d.image,(round(px),round(py))


def oblique(angle):
    d=draw.Drawing(draw.BLUE)
    draw.garden(d)
    point=draw.cross_section(d,angle)
    return d.image,tuple(round(v) for v in point)


def overhead(angle):
    d=draw.Drawing(draw.IVORY)
    ox,oy,r=270,533,218
    d.disc(ox+9,oy+18,r+10,"#c19e7d")
    d.disc(ox,oy,r+10,draw.TERRA)
    d.disc(ox,oy,r,draw.SAND)
    for j in range(12):
        first=j*pi/6-.14
        last=first+pi/9
        angles=[first+(last-first)*k/16 for k in range(17)]
        d.poly([(ox,oy)]+[(ox+(r-17)*cos(a),oy+(r-17)*sin(a)) for a in angles],
               draw.HONEY if j%2 else draw.IVORY)
        for k in range(4,13):
            t=((r-18)*k/12)
            d.line([(ox+t*cos(a),oy+t*sin(a)) for a in angles[1:-1]], "#ba9476",1 if k%3 else 1.5)
    for j in range(12):
        a=j*30-8
        d.arc(ox,oy,r-8,a,a+21,draw.DEEP,8)
        d.arc(ox,oy,r+1,a,a+21,draw.IVORY,2)
    a=radians(35)
    length=(r-18)/tan(radians(angle))
    dx,dy=cos(a)*length,sin(a)*length
    point=(round(ox+dx),round(oy+dy))
    d.poly([(ox-12,oy+4),(ox+5,oy-11),(point[0]+3,point[1]-2),
            (point[0]-5,point[1]+5)],"#867269")
    d.disc(ox,oy,13,draw.TERRA)
    d.disc(ox-2,oy-2,10,draw.IVORY)
    d.disc(*point,8,draw.IVORY,draw.TEAL,2)
    d.disc(*point,3,draw.TEAL)
    return d.image,point


def full_shots():
    CUT.mkdir(parents=True,exist_ok=True)
    jaipur=at(KEY/"01-jaipur-map.png")
    map_detail=draw.map_jaipur(footer=False).image
    outside=at(KEY/"04-ram-yantra-exterior.png")
    opened=at(KEY/"05-open-the-building.png")
    floor=at(KEY/"07-shadow-on-the-floor.png")
    macro=at(INTAKE/"engraved-floor.png")
    closing=at(INTAKE/"courtyard-closing.png")
    above,point1=overhead(54)
    nearer,point2=overhead(69)
    wall_slope,_=oblique(39)
    section,_=profile(62)
    arc,_=profile(62,arc=True)
    junction,corner=profile(45)
    quiz,question=profile(69)
    images=[
        jaipur,push(map_detail,(1,1.08),.72),
        at(KEY/"02-walled-city.png"),at(KEY/"03-observatory-zoom.png"),
        outside,opened,at(INTAKE/"pillar-at-ground.png"),at(INTAKE/"courtyard-low-sun.png"),
        at(KEY/"06-shadow-on-the-wall.png"),wall_slope,floor,
        push(floor,(1.14,1.29),.68),macro,push(macro,(1.05,1.15),.72),
        section,arc,at(INTAKE/"stone-junction.png"),junction,
        at(KEY/"08-the-45-degree-reading.png"),
        push(closing,(1,.92),.88),push(closing,(1.07,.97),.72),
        above,nearer,quiz,push(opened,(.94,1.2),.77),closing,
    ]
    assert len(images)==len(SHOTS)
    design=[
        "# Jaipur to Ram Yantra — final shot plan","","| Shot | Start | Duration | Words | Picture |",
        "|---|---:|---:|---|---|",
    ]
    for i, ((start,name,words,note),image) in enumerate(zip(SHOTS,images),1):
        stop=SHOTS[i][0] if i<len(SHOTS) else 42.605714
        file=CUT/f"{i:02d}-{name}.png"
        image=ImageOps.fit(image,SIZE,Image.Resampling.LANCZOS)
        if name in {"sun-rising","angle-section","angle-arc","exact-junction","overhead-reading","shorter-reading","quiz"}:
            image=Image.blend(image,draw.NOISE,.027)
        image.save(file)
        design.append(f"| {i:02d} | {start:.2f} | {stop-start:.2f} | {words} | {note} |")
    (ROOT/"full-shot-plan.md").write_text("\n".join(design)+"\n",encoding="utf-8")
    return {
        "jaipur-map":(.84,268,513,False),
        "wall-shadow":(11.54,356,518,False),
        "floor-shadow":(14.88,304,633,False),
        "shadow-tip":(17.54,344,344,False),
        "engraved-scale":(19.66,356,191,False),
        "exact-junction":(25.55,*corner,False),
        "forty-five":(26.63,413,714,False),
        "overhead-reading":(31.49,*point1,False),
        "shorter-reading":(33.11,*point2,False),
        "quiz":(34.86,*question,False),
    }


def package_images():
    with ZipFile(ROOT/"ram-yantra-full-images.zip","w",ZIP_STORED) as bundle:
        for file in sorted(CUT.glob("*.png")):
            with Image.open(file) as image:
                assert image.size==SIZE
                image.verify()
            bundle.write(file,file.name)
    with ZipFile(ROOT/"ram-yantra-full-images.zip") as bundle:
        assert len(bundle.namelist())==len(SHOTS)
        assert bundle.testzip() is None


if __name__=="__main__":
    marks=full_shots()
    package_images()
    with tempfile.TemporaryDirectory(prefix=".ram-final-",dir=ROOT) as directory:
        working=Path(directory)
        labels=render_labels(working,root=ROOT,shots=SHOTS,labels=LABELS)
        compose(working,labels,shots=SHOTS,images=CUT,voice=SHORT/"voice.mp3",
                out=OUT,marks=marks,taps=TAPS,comment_at=(269,246),camera=camera)
