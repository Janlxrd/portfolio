import sys, math
from PIL import Image, ImageDraw, ImageFont
W,H,K=480,270,3
PX=ImageFont.truetype("node_modules/@fontsource/press-start-2p/files/press-start-2p-latin-400-normal.woff",8)
GE="node_modules/next/dist/compiled/@vercel/og/Geist-Regular.ttf"
def c(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
GL={k:v.split("/") for k,v in dict(A="0110/1001/1111/1001/1001",B="1110/1001/1110/1001/1110",C="0111/1000/1000/1000/0111",D="1110/1001/1001/1001/1110",E="1111/1000/1110/1000/1111",F="1111/1000/1110/1000/1000",H="1001/1001/1111/1001/1001",I="1/1/1/1/1",L="1000/1000/1000/1000/1111",M="10001/11011/10101/10001/10001",N="1001/1101/1011/1001/1001",O="0110/1001/1001/1001/0110",R="1110/1001/1110/1010/1001",S="0111/1000/0110/0001/1110",T="111/010/010/010/010",U="1001/1001/1001/1001/0110",V="10001/10001/01010/01010/00100",X="101/101/010/101/101").items()}; GL[" "]=["00"]*5
INK=c("2b1622"); PINK=c("f0708b"); PALE=c("ffc9d5"); CREAM=c("fff1ec"); WOOD=c("b9775f"); WOODD=c("8f5548"); WOODL=c("d6987a")

def bulbs():
    out=[]
    for a in range(0,W,96):
        for k in (12,36,60,84):
            t=k/96; out.append((a+k,20+int(20*t*(1-t)),(a+k)//24%3))
    return out

def draw_room(night,bare=False,frame=0):
    im=Image.new("RGB",(W,H),c("e9a9b0")); d=ImageDraw.Draw(im)
    R=lambda x0,y0,x1,y1,f,o=None: d.rectangle((x0,y0,x1,y1),fill=f,outline=o)
    for x in range(0,W,16): R(x,0,x+7,189,c("e4a1a9"))
    R(0,182,W,190,CREAM); R(0,190,W,191,c("c98c8c"))
    R(0,192,W,H,c("c08468"))
    for i,y in enumerate(range(192,H,13)):
        d.line((0,y,W,y),fill=c("a76f58"))
        for x in range((i*47)%90,W,90): d.line((x,y,x,y+12),fill=c("a76f58"))
    d.ellipse((130,204,330,246),fill=c("d9566f")); d.ellipse((138,207,322,243),fill=PALE); d.ellipse((146,210,314,240),fill=PINK)

    # window
    R(38,34,134,122,CREAM,INK); sky=c("1c1f45") if night else c("9ed4ee"); R(43,39,129,117,sky)
    win=Image.new("RGB",(87,79),sky); w=ImageDraw.Draw(win)
    if night:
        for x,y in [(8,8),(22,17),(36,6),(47,22),(13,30),(78,30),(30,34),(58,10)]: w.point((x,y),fill=CREAM)
        w.ellipse((64,7,76,19),fill=c("fff0c4")); w.ellipse((60,5,72,17),fill=sky)
    else:
        w.ellipse((64,7,76,19),fill=c("ffe28a"))
        for x,y in [(8,14),(36,8)]: w.rectangle((x,y,x+18,y+3),fill=CREAM); w.rectangle((x+4,y-3,x+12,y),fill=CREAM)
    m=c("3a3f70") if night else c("7f9cc0"); sn=c("a9add6") if night else CREAM
    for px,py,b in [(14,38,26),(38,27,32),(64,36,30)]:
        w.polygon([(px,py),(px-b,79),(px+b,79)],fill=m); w.polygon([(px,py),(px-7,py+10),(px-2,py+8),(px+1,py+12),(px+7,py+10)],fill=sn)
    g=c("22264c") if night else c("5f8f6b")
    for x in range(0,90,9): w.polygon([(x,58+(x*7)%6),(x-6,79),(x+6,79)],fill=g)
    im.paste(win,(43,39))
    R(85,39,87,117,CREAM); R(43,76,129,78,CREAM); R(34,122,138,127,CREAM,INK)
    for x in range(30,52,1):
        t=(x//4)%2; d.line((x,30,x-(0 if x<40 else 0),132),fill=PINK if t else c("d9566f"))
    for x in range(120,142): d.line((x,30,x,132),fill=PINK if (x//4)%2 else c("d9566f"))
    R(24,27,148,30,WOODD)
    # plant on sill
    R(70,113,82,122,c("d9566f"),INK)
    for dx,dy in [(-6,-8),(-2,-13),(3,-14),(8,-7)]: d.line((76,113,76+dx,113+dy),fill=c("4d8a5a"),width=2)

    # letter board
    R(147,46,193,82,WOODD,INK); R(150,49,190,79,c("dca37e"))
    R(157,55,183,72,CREAM,INK); d.line((157,55,170,65),fill=INK); d.line((183,55,170,65),fill=INK); R(169,52,171,55,PINK)

    # router shelf
    R(226,68,290,71,WOODD,INK); R(236,58,280,67,c("f6eef0"),INK)
    for x in (241,275): d.line((x,57,x,40),fill=INK,width=2)

    # museum shelf
    R(322,40,408,122,WOODD,INK)
    R(326,44,404,79,c("6d3f3b")); R(326,84,404,118,c("6d3f3b"))
    R(333,60,353,78,c("9aa7b8"),INK); R(337,65,340,69,c("f6cd4c"),INK); R(346,65,349,69,c("f6cd4c"),INK); R(338,73,348,74,INK); d.line((343,59,347,53),fill=INK); R(346,51,348,53,PINK)
    R(364,72,392,78,c("4a4358"),INK)
    for i,q in enumerate(["e2525f","4d86d9","e8b440","55a964"]):
        x=366+i*7; R(x,68,x+4,71,c(q))
    d.ellipse((334,99,356,117),fill=c("f6cd4c"),outline=INK); d.ellipse((345,89,359,103),fill=c("f6cd4c"),outline=INK); R(353,94,354,96,INK); R(359,97,364,99,c("ee8a3a"))
    R(372,92,398,113,c("d8cdbb"),INK); R(375,95,391,108,c("38454a")); R(394,96,395,97,PINK); R(378,114,392,117,c("bfb29e"))
    for i in range(0,13,4): d.line((404-i,44,404,44+i),fill=c("cdbcc0"))
    d.line((404,44,397,51),fill=c("cdbcc0"))

    # desk
    R(152,152,304,158,WOODL,INK); R(156,159,162,214,WOOD,INK); R(294,159,300,214,WOOD,INK)
    R(262,159,293,180,WOOD,INK); R(274,168,281,170,INK)
    # monitor
    R(200,92,274,142,c("3a3346"),INK); R(204,96,270,137,c("221a2c")); R(232,143,242,148,c("3a3346")); R(224,148,250,151,c("3a3346"),INK)
    # keyboard, mug
    R(216,153,254,155,CREAM); 
    # lamp
    R(284,149,298,151,c("3a3346"),INK); d.line([(293,148),(297,134),(289,124)],fill=INK,width=2)
    d.polygon([(286,118),(292,121),(292,130),(281,130)],fill=PINK,outline=INK)
    # tower
    R(234,176,258,214,c("3a3346"),INK); R(238,181,254,184,c("5b5169"))

    # rack
    R(420,96,470,216,c("40394e"),INK)
    for i in range(4):
        y=128+i*21; R(424,y,466,y+17,c("5b5169"),INK)
        for x in range(440,464,4): d.line((x,y+4,x,y+13),fill=c("40394e"))
    R(424,100,466,124,c("1a2030"),INK)

    # bed
    R(13,200,110,208,WOOD,INK); R(13,209,110,214,c("6d3f3b")); R(12,184,112,200,CREAM,INK)
    BL=c("5f9c94"); BD=c("4a7f79")
    R(42,178,112,204,BL,INK); R(43,179,50,203,CREAM)
    for x in (62,78,94): R(x,179,x+3,203,BD)
    d.rounded_rectangle((15,172,40,186),4,fill=CREAM,outline=INK); d.line((20,182,34,182),fill=PALE)
    R(6,150,13,216,WOODL,INK); R(110,168,116,216,WOODL,INK)

    # poster and photo
    R(326,129,358,160,CREAM,INK); R(329,132,355,157,c("3d5a80"))
    sn=c("f6cd4c"); d.line([(334,153),(349,153),(349,147),(335,147),(335,141),(346,141)],fill=sn,width=3); R(344,137,350,142,sn); R(348,138,348,139,INK); d.line((351,140,353,140),fill=PINK)
    R(340,127,344,130,PINK)
    R(374,134,396,158,CREAM,INK); R(377,137,393,150,PALE)
    d.ellipse((381,143,389,149),fill=PINK)
    for a in ((379,141),(383,138),(387,138),(391,141)): R(a[0]-1,a[1],a[0],a[1]+2,PINK)

    # backpack and books
    R(120,178,148,216,c("5469a8"),INK); R(124,196,144,212,c("6f86c9"),INK); R(128,172,140,178,None,INK); R(132,200,136,203,PALE)
    for i,(q,sh) in enumerate([("d9566f",0),("f6cd4c",3),("55a964",-2)]): R(176+sh,210-i*6,206+sh,215-i*6,c(q),INK)

    # locked box
    R(326,178,392,216,WOOD,INK); R(326,178,392,190,WOODL,INK)
    for x in (334,380): R(x,178,x+4,216,c("7b7286"),INK)
    R(342,193,376,198,INK)
    R(352,203,366,213,c("f0c24a"),INK); d.arc((354,196,364,208),180,360,fill=c("f0c24a"),width=2); R(358,206,360,210,INK)

    # mascot: orange cat
    def cat(x,y):
        if frame is None: return
        O=c("f0954a"); S=c("c9682c")
        if frame==2:
            d.line([(x-7,151),(x-12,153),(x-14,158),(x-17,164),(x-19,167)],fill=INK,width=5); d.ellipse((x-22,164,x-15,171),fill=INK)
            d.line([(x-7,151),(x-12,153),(x-14,158),(x-17,164),(x-19,167)],fill=O,width=3); d.ellipse((x-21,165,x-16,170),fill=O)
            R(x-15,157,x-13,158,S); R(x-18,162,x-16,163,S)
        else:
            d.line([(x-7,151),(x-13,153),(x-15,158),(x-15,166),(x-13,169)],fill=INK,width=5); d.ellipse((x-16,165,x-9,172),fill=INK)
            d.line([(x-7,151),(x-13,153),(x-15,158),(x-15,166),(x-13,169)],fill=O,width=3); d.ellipse((x-15,166,x-10,171),fill=O)
            for a in ((x-16,157),(x-16,163)): R(a[0],a[1],a[0]+2,a[1]+1,S)
        d.ellipse((x-10,y+4,x+10,y+26),fill=O,outline=INK); R(x-8,y+17,x+8,y+22,O)
        d.ellipse((x-4,y+9,x+4,y+20),fill=CREAM)
        for k in (11,15): R(x-9,y+k,x-6,y+k,S); R(x+6,y+k,x+9,y+k,S)
        R(x-6,y+18,x-1,y+22,CREAM,INK); R(x+1,y+18,x+6,y+22,CREAM,INK)
        for q in (-1,1):
            d.polygon([(x+q*12,y-1),(x+q*11,y-16),(x+q*3,y-8)],fill=O,outline=INK); d.polygon([(x+q*9,y-7),(x+q*9,y-11),(x+q*6,y-8)],fill=PALE)
        d.ellipse((x-13,y-10,x+13,y+9),fill=O,outline=INK)
        for q in (-1,1): d.line((x+q*8,y-8,x+q*5,y-9),fill=O)
        R(x,y-9,x,y-5,S); R(x-3,y-8,x-3,y-6,S); R(x+3,y-8,x+3,y-6,S)
        for q in (-1,1): d.line((x+q*12,y,x+q*10,y),fill=S); d.line((x+q*12,y+3,x+q*10,y+3),fill=S)
        d.ellipse((x-5,y+1,x+5,y+7),fill=CREAM)
        if frame==1: R(x-8,y,x-5,y,INK); R(x+5,y,x+8,y,INK)
        else: R(x-7,y-2,x-6,y+1,INK); R(x+6,y-2,x+7,y+1,INK); d.point([(x-7,y-2),(x+6,y-2)],fill=CREAM)
        R(x-1,y+2,x+1,y+2,PINK); d.point([(x,y+3),(x-1,y+4),(x+1,y+4),(x-2,y+4),(x+2,y+4)],fill=INK)
    if not night: cat(176,129)

    if night:
        raw=im.copy().load()
        lights=[(237,117,120,(95,60,85)),(445,130,75,(35,55,85)),(86,90,85,(25,30,65)),(359,195,34,(80,65,20)),(287,133,95,(150,105,45)),(365,80,75,(60,48,42))]
        lights+=[(x,y+3,34,(48,33,15)) for x,y,_ in bulbs()]
        p=im.load()
        for y in range(H):
            for x in range(W):
                L=[78,64,112]
                for lx,ly,r,col in lights:
                    t=1-math.hypot(x-lx,(y-ly)*1.15)/r
                    if t>0:
                        t=t*t*(3-2*t)
                        for i in range(3): L[i]+=col[i]*t
                q=p[x,y]; p[x,y]=tuple(min(255,int(q[i]*L[i]/255)) for i in range(3))
        win2=win.copy(); 
        for y in range(79):
            for x in range(87):
                X,Y=43+x,39+y
                if raw[X,Y]==win.getpixel((x,y)): p[X,Y]=win.getpixel((x,y))
        before=im.copy(); cat(176,129); b=before.load()
        for y in range(100,180):
            for x in range(150,200):
                if p[x,y]!=b[x,y]: p[x,y]=tuple(v*m//255 for v,m in zip(p[x,y],(225,165,185)))
    # emissive
    R(204,96,270,137,c("2a1626"))
    R(204,96,214,137,c("3b2035"))
    for y,q in ((100,PINK),(107,PALE),(114,c("8f6aa8"))): R(207,y,211,y+4,q)
    R(218,100,222,104,PALE); R(225,101,241,102,CREAM); R(218,110,222,114,PINK); R(225,111,237,112,PINK)
    R(225,115,262,131,c("4a2a42")); R(225,115,226,131,PINK); R(230,118,252,119,CREAM); R(230,122,258,123,PALE); R(230,126,240,129,PINK); R(243,126,253,129,c("7b5a86"))
    for x in (242,247,252): R(x,62,x+1,63,c("6ee7a8"))
    R(268,62,269,63,PINK); R(250,190,252,192,c("6ee7a8"))
    for i in range(4):
        y=133+i*21; R(428,y,429,y+1,c("6ee7a8")); R(432,y,433,y+1,c("6ee7a8") if i!=2 else c("f6cd4c"))
    pts=[(428+i,118-int(12*math.sin(math.pi*i/34))) for i in range(35)]; d.line(pts,fill=c("f6cd4c")); d.line((427,119,463,119),fill=c("5b6d8f"))
    sx=(445 if not night else 460); sy=106 if not night else 116; R(sx-1,sy-1,sx+2,sy+2,CREAM)
    for x in (350,366): R(x,194,x+2,197,c("f6cd4c")); R(x+1,195,x+1,196,INK)

    for a in range(0,W,96): d.line([(a+k,20+int(20*k/96*(1-k/96))) for k in range(0,97,4)],fill=INK)
    for x,y,q in bulbs():
        R(x-1,y+1,x+1,y+4,(c("ffe3a0"),c("ffb7a0"),PALE)[q] if night else (c("f6cd4c"),PINK,CREAM)[q]); d.point((x,y+1),fill=INK)
    if night: R(283,130,290,131,c("fff0c4"))

    if bare: return im

    # labels
    def tag(cx,y,t,on=False):
        t=t.upper(); w=sum(len(GL[k][0])+1 for k in t)-1; x=max(4,min(W-w-10,cx-w//2-3)); R(x,y,x+w+5,y+8,PINK if on else INK); x+=3
        for k in t:
            for yy,row in enumerate(GL[k]):
                for xx,b in enumerate(row):
                    if b=="1": d.point((x+xx,y+2+yy),fill=INK if on else CREAM)
            x+=len(GL[k][0])+1
    d.fontmode="1"
    R(198,90,276,144,None,CREAM); R(197,89,277,145,None,CREAM)
    for a in ((237,79,"Vantix",True),(170,36,"email"),(258,30,"scanner"),(365,30,"old stuff"),(445,86,"homelab"),(134,158,"about"),(359,168,"nsbox")): tag(*a)
    tc=CREAM if night else INK
    d.text((14,10),"JAN",font=PX,fill=tc)
    t="projects  github"; d.text((W-14-len(t)*8,10),t,font=PX,fill=tc)
    # dialog
    R(16,222,463,263,INK); R(18,224,461,261,None,PALE)
    d.text((26,228),"Vantix",font=PX,fill=PINK)
    d.text((26,241),"My Discord bot. Moderation, tickets,",font=PX,fill=CREAM); d.text((26,252),"giveaways and role menus.",font=PX,fill=CREAM)
    R(356,229,453,241,PINK); d.text((365,232),"vantix.top",font=PX,fill=INK)
    R(356,245,453,257,None,PALE); d.text((365,248),"add to app"[:0]+"invite bot",font=PX,fill=CREAM)
    return im.resize((W*K,H*K),Image.NEAREST)

n=draw_room(True); draw_room(False).save("mockups/room-weekend.png")
rows=[("Vantix","Discord bot with moderation, tickets, giveaways and role menus.","TypeScript"),
("nsbox","Runs Python and Node code from strangers inside a sandbox.","Python"),
("network-scanner","Windows app that lists every device on your network.","C#"),
("homarr-custom-widgets","Sunrise, ping and server widgets for my home dashboard.","JavaScript"),
("CrapBot","Minecraft bot from 2021. The README says \"poorly built\".","JavaScript")]
P=Image.new("RGB",(W*K,H*K+620),INK); P.paste(n,(0,0)); d=ImageDraw.Draw(P)
big=ImageFont.truetype("node_modules/@fontsource/press-start-2p/files/press-start-2p-latin-400-normal.woff",24)
g=ImageFont.truetype(GE,22); gs=ImageFont.truetype(GE,24)
y=H*K+64; d.text((120,y),"Same stuff, as a list",font=big,fill=CREAM); y+=72
for a,b,l in rows:
    d.line((120,y,1320,y),fill=c("5a3a4c"),width=2); d.text((120,y+24),a,font=gs,fill=PALE); d.text((450,y+25),b,font=g,fill=CREAM); d.text((1320,y+25),l,font=g,fill=c("c9a9b6"),anchor="ra"); y+=76
d.line((120,y,1320,y),fill=c("5a3a4c"),width=2); d.text((120,y+36),"contact@jano.eu.org",font=g,fill=PALE)
P.save("mockups/room-school-night.png")

BOX=(150,110,194,174)
def cat_sheet(night):
    base=draw_room(night,True,None).crop(BOX); w,h=base.size; sheet=Image.new("RGBA",(w*3,h))
    for k in range(3):
        a=draw_room(night,True,k).crop(BOX)
        for y in range(h):
            for x in range(w):
                if a.getpixel((x,y))!=base.getpixel((x,y)): sheet.putpixel((k*w+x,y),a.getpixel((x,y))+(255,))
    return sheet
import os
os.makedirs("public/room",exist_ok=True)
for name,night in (("night",True),("day",False)):
    draw_room(night,True,None).save(f"public/room/{name}.png",optimize=True); cat_sheet(night).save(f"public/room/cat-{name}.png",optimize=True)
og=draw_room(True,True,0).crop((0,0,480,252)).resize((1440,756),Image.NEAREST)
for n in ("opengraph","twitter"): og.save(f"app/{n}-image.png",optimize=True)
head=cat_sheet(False).crop((12,2,40,29)); icon=Image.new("RGBA",(32,32)); icon.paste(head,(2,3)); icon.resize((192,192),Image.NEAREST).save("app/icon.png",optimize=True)
T=Image.new("RGB",(1140,400),(120,120,120))
for i,n in enumerate(("night","day")):
    q=Image.open(f"public/room/cat-{n}.png").resize((528,256),0); T.paste(q,(i*560,0),q)
q=Image.open("app/icon.png"); T.paste(q.resize((128,128),0),(0,264),q.resize((128,128),0)); q=q.resize((32,32)); T.paste(q,(160,300),q)
import sys
if len(sys.argv)>1: T.save(sys.argv[1])
