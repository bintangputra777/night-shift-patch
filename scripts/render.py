#!/usr/bin/env python3
"""Retro-futuristic mission patch: autonomous night-shift AI operator."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont
S=2; W=1024*S
img=Image.new('RGB',(W,W),(16,22,44)); d=ImageDraw.Draw(img,'RGBA')
def sc(v): return int(v*S)
def box(x,y,x2,y2): return [sc(x),sc(y),sc(x2),sc(y2)]
def ell(x,y,x2,y2,**k): d.ellipse(box(x,y,x2,y2),**k)
def rrect(x,y,x2,y2,r,**k): d.rounded_rectangle(box(x,y,x2,y2),radius=sc(r),**k)
def line(pts,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.line([(sc(x),sc(y)) for x,y in pts],**k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts],**k)
def arc(x,y,x2,y2,a,b,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.arc(box(x,y,x2,y2),a,b,**k)
def font(sz): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sc(sz))
random.seed(3)
NAVY=(18,28,58); CREAM=(246,232,200); ORANGE=(240,120,60); TEAL=(64,180,170); RED=(214,72,64); GOLD=(245,190,80)

# fabric background with subtle weave dots
for y in range(0,1024,26):
    for x in range(0,1024,26):
        ell(x-2,y-2,x+2,y+2,fill=(255,255,255,14))
# stars outside patch
for _ in range(70):
    x,y=random.uniform(0,1024),random.uniform(0,1024)
    if math.hypot(x-512,y-512)>478:
        r=random.uniform(2,5); ell(x-r,y-r,x+r,y+r,fill=(255,240,200,170))

# PATCH: big circle, stitched borders
ell(52,52,972,972,fill=RED)
ell(72,72,952,952,fill=CREAM)
ell(96,96,928,928,fill=NAVY)
# stitch dashes on cream ring
for a in range(0,360,6):
    r1,r2=438,452
    x1=512+math.cos(math.radians(a))*r1; y1=512+math.sin(math.radians(a))*r1
    x2=512+math.cos(math.radians(a+3))*r2; y2=512+math.sin(math.radians(a+3))*r2
    line([(x1,y1),(x2,y2)],fill=RED,width=7)
# inner pinstripe
arc(118,118,906,906,0,360,fill=TEAL,width=6)

# retro sunset stripes clipped-ish inside lower patch (manual chords)
stripe_cols=[RED,ORANGE,GOLD,TEAL]
for i,c in enumerate(stripe_cols):
    y=690+i*46
    half=math.sqrt(max(0,416**2-(y+20-512)**2))-14
    rrect(512-half,y,512+half,y+30,15,fill=c)
# cover stripe ends with navy arcs? redraw inner ring stroke over
arc(118,118,906,906,0,360,fill=TEAL,width=6)

# stars inside
for _ in range(80):
    a=random.uniform(0,6.283); r=random.uniform(60,395)
    x=512+math.cos(a)*r; y=512+math.sin(a)*r
    if y<680:
        rr=random.uniform(2,5); ell(x-rr,y-rr,x+rr,y+rr,fill=(255,240,200,200))
for x,y,s in [(250,300,20),(780,280,24),(720,520,16),(300,540,15)]:
    poly([(x,y-s),(x+s*.25,y-s*.25),(x+s,y),(x+s*.25,y+s*.25),(x,y+s),(x-s*.25,y+s*.25),(x-s,y),(x-s*.25,y-s*.25)],fill=GOLD)

# crescent moon upper right, inside the ring
ell(665,205,815,355,fill=GOLD)
ell(712,188,842,338,fill=NAVY)
# orbit ring around moon/robot, tilted ellipse arcs
arc(215,300,815,560,195,345,fill=TEAL,width=10)
# small satellite on orbit
sx,sy=252,452
rrect(sx-26,sy-18,sx+26,sy+18,8,fill=CREAM,outline=NAVY,width=sc(4))
rrect(sx-82,sy-24,sx-30,sy+24,6,fill=TEAL,outline=NAVY,width=sc(4))
rrect(sx+30,sy-24,sx+82,sy+24,6,fill=TEAL,outline=NAVY,width=sc(4))
line([(sx-56,sy-24),(sx-56,sy+24)],fill=NAVY,width=4); line([(sx+56,sy-24),(sx+56,sy+24)],fill=NAVY,width=4)
ell(sx-8,sy-8,sx+8,sy+8,fill=RED)

# ROBOT OPERATOR center: bold silhouette, cream+orange
# shoulders / suit
poly([(360,760),(385,610),(640,610),(665,760)],fill=TEAL,outline=NAVY)
rrect(430,650,595,760,26,fill=NAVY)
# chest console: gauge + lights + coffee
arc(455,665,525,735,180,360,fill=CREAM,width=8)
line([(490,700),(518,678)],fill=RED,width=8); ell(482,692,498,708,fill=CREAM)
for i,c in enumerate([RED,GOLD,TEAL]):
    ell(540+i*0,665+i*32,562,687+i*32,fill=c)
# head: rounded dome helmet
ell(345,300,680,640,fill=CREAM,outline=NAVY,width=sc(10))
# helmet stripe
arc(370,318,655,600,200,340,fill=ORANGE,width=26)
# face screen navy
rrect(395,390,630,575,70,fill=(24,36,66),outline=NAVY,width=sc(6))
# eyes: calm awake dots with sleepy half lids? wide alert for night shift
for cx in [465,560]:
    ell(cx-34,440,cx+34,512,fill=(255,255,255))
    ell(cx-20,452,cx+20,500,fill=NAVY)
    ell(cx-12,456,cx+4,474,fill=(255,255,255))
# brows determined
line([(428,428),(498,418)],fill=GOLD,width=11); line([(528,418),(598,428)],fill=GOLD,width=11)
# small confident smile + cheeks
arc(478,505,548,555,20,160,fill=CREAM,width=9)
ell(408,500,455,535,fill=(255,150,130,190)); ell(572,500,619,535,fill=(255,150,130,190))
# ears / headset with mic (operator!)
ell(318,440,372,530,fill=ORANGE,outline=NAVY,width=sc(6))
ell(653,440,707,530,fill=ORANGE,outline=NAVY,width=sc(6))
arc(345,330,680,620,180,360,fill=ORANGE,width=14)
line([(680,520),(640,585)],fill=ORANGE,width=13); ell(618,572,652,606,fill=RED,outline=NAVY,width=sc(4))
# antenna with moon tip
line([(512,305),(512,225)],fill=CREAM,width=12)
ell(482,175,545,238,fill=GOLD,outline=NAVY,width=sc(5))
ell(505,168,555,228,fill=NAVY)
# arms: one holding coffee mug, one thumbs-up-ish wave
line([(385,650),(290,720)],fill=TEAL,width=52)
line([(640,650),(735,585)],fill=TEAL,width=52)
# mug left
rrect(215,690,320,790,16,fill=RED,outline=NAVY,width=sc(6))
arc(305,705,365,775,270,95,fill=RED,width=17)
ell(228,678,308,712,fill=(120,72,42),outline=NAVY,width=sc(4))
# steam Z? steam curls
arc(240,615,285,680,300,140,fill=CREAM,width=9)
arc(278,605,323,672,300,140,fill=CREAM,width=9)
# hand right raised in a wave (bold mitten, patch-readable)
ell(700,505,795,615,fill=CREAM,outline=NAVY,width=sc(6))
for x in [728,755,780]: line([(x,540),(x,512)],fill=NAVY,width=6)
# orbit front arc over robot lower
arc(215,300,815,560,20,160,fill=TEAL,width=10)
ell(782,468,818,504,fill=GOLD,outline=NAVY,width=sc(4))  # planet on orbit

# arc text helper
def arc_text(s,cx,cy,radius,start,end,sz,fill,flip=False):
    n=len(s)
    for i,ch in enumerate(s):
        a=math.radians(start+(end-start)*(i/(n-1) if n>1 else 0))
        x=cx+math.cos(a)*radius; y=cy+math.sin(a)*radius
        # render char on tile and rotate
        tile=Image.new('RGBA',(sc(90),sc(90)),(0,0,0,0)); td=ImageDraw.Draw(tile)
        td.text((sc(45),sc(45)),ch,font=font(sz),fill=fill,anchor='mm')
        # PIL rotate() is counter-clockwise; negate so letter tops point outward
        rot=-(math.degrees(a)+90)
        if flip: rot=-(math.degrees(a)-90)
        tile=tile.rotate(rot,expand=False,resample=Image.BICUBIC)
        img.paste(tile,(sc(x-45),sc(y-45)),tile)
# need redraw draw handle after paste (paste doesn't invalidate)
arc_text('NIGHT SHIFT',512,512,368,222,318,60,CREAM)
arc_text('OPERATOR',512,512,368,118,62,58,CREAM,flip=True)
# small stars flanking bottom text + motto straight on stripe band area
for x in [238,786]:
    poly([(x,773),(x+7,790),(x+24,797),(x+7,804),(x,821),(x-7,804),(x-24,797),(x-7,790)],fill=NAVY)
d=ImageDraw.Draw(img,'RGBA')
d.text((sc(512),sc(797)),'ALWAYS AWAKE · 03:00',font=font(30),fill=NAVY,anchor='mm')

img=img.resize((1024,1024),Image.LANCZOS)
os.makedirs(os.path.join(os.path.dirname(__file__),'..','assets'),exist_ok=True)
out=os.path.join(os.path.dirname(__file__),'..','assets','entry.png')
img.save(out,optimize=True); print(out,img.size,os.path.getsize(out))
