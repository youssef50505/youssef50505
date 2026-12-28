"""Generate the self-contained SVG artwork for the README and 3D fallbacks."""
from pathlib import Path
from math import sin, cos, pi, sqrt
import re

OUT = Path(__file__).resolve().parents[1] / "assets" / "motion"
OUT.mkdir(parents=True, exist_ok=True)

def add(a, b): return tuple(x+y for x,y in zip(a,b))
def sub(a, b): return tuple(x-y for x,y in zip(a,b))
def mul(a, s): return tuple(x*s for x in a)
def dot(a, b): return sum(x*y for x,y in zip(a,b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def unit(a): return mul(a, 1/(sqrt(dot(a,a)) or 1))
def rotate(p):
    x,y,z=p
    y,z=y*cos(.19)-z*sin(.19), y*sin(.19)+z*cos(.19)
    x,z=x*cos(-.28)+z*sin(-.28), -x*sin(-.28)+z*cos(-.28)
    return (x,y,z)
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def rgb(c): return "#"+"".join(f"{max(0,min(255,round(v))):02x}" for v in c)

def ribbon():
    def center(t): return (2.35*t, .70*sin(1.45*pi*t), .58*cos(1.45*pi*t))
    def frame(t):
        tangent=unit(sub(center(t+.0001),center(t-.0001)))
        n=unit(cross(tangent,(0,0,1)))
        b=unit(cross(tangent,n))
        angle=1.1*pi*t
        return add(mul(n,cos(angle)),mul(b,sin(angle))), add(mul(b,cos(angle)),mul(n,-sin(angle)))
    def point(t,u,side):
        n,b=frame(t)
        return add(add(center(t),mul(n,u*.62*(.8+.2*cos(pi*t)))),mul(b,side*.045))
    faces=[]
    for i in range(160):
        t0=-1+2*i/160; t1=-1+2*(i+1)/160
        for side in (-1,1):
            for j in range(10):
                u0=-1+2*j/10; u1=-1+2*(j+1)/10
                color=mix((192,54,32),(255,172,103),(i/160)*.9+.05)
                if j in (0,9): color=mul(color,.81)
                faces.append(([point(t0,u0,side),point(t1,u0,side),point(t1,u1,side),point(t0,u1,side)],color))
        for u in (-1,1):
            faces.append(([point(t0,u,-1),point(t1,u,-1),point(t1,u,1),point(t0,u,1)],(93,42,30)))
    return faces

def box(x,y,z,w,h,d,c):
    p=[(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z),
       (x,y,z+d),(x+w,y,z+d),(x+w,y+h,z+d),(x,y+h,z+d)]
    return [([p[i] for i in f],c) for f in [(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]]
def sphere(radius,c):
    def p(i,j):
        a=2*pi*i/48; b=pi*j/24
        return (radius*sin(b)*cos(a),radius*cos(b),radius*sin(b)*sin(a))
    return [([p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)],c) for i in range(48) for j in range(24)]
def tube(r,t,z,c):
    def p(i,j):
        a=2*pi*i/64; b=2*pi*j/8
        return ((r+t*cos(b))*cos(a),(r+t*cos(b))*sin(a),z+t*sin(b))
    return [([p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)],c) for i in range(64) for j in range(8)]

def disc(radius, z, depth, color):
    def p(i, height):
        a=2*pi*i/48
        return (radius*cos(a), radius*sin(a), height)
    sides=[([p(i,z),p(i+1,z),p(i+1,z+depth),p(i,z+depth)],color) for i in range(48)]
    return sides + [([p(i,z+depth) for i in range(48)],color)]

def shifted(faces, x, y, z):
    return [([(a+x,b+y,c+z) for a,b,c in poly],color) for poly,color in faces]

ORANGE=(224,79,43); GOLD=(246,158,81); INK=(55,61,70); BLUE=(66,85,190); PAPER=(239,203,153)
def model(name):
    if name=="ribbon": return ribbon()
    if name=="pharmacore":
        return box(-.24,-.8,-.2,.48,1.6,.4,ORANGE)+box(-.8,-.24,-.19,1.6,.48,.38,GOLD)
    if name=="orbitx": return sphere(.77,ORANGE)+tube(1,.045,0,GOLD)
    if name=="fahmak":
        return box(-.86,-.58,-.12,.81,1.16,.18,BLUE)+box(.05,-.58,-.12,.81,1.16,.18,BLUE)+box(-.76,-.5,.06,.7,1,.12,PAPER)+box(.06,-.5,.06,.7,1,.12,PAPER)
    if name=="opticore":
        return sum((tube(r,.065,z,c) for r,z,c in [(1,0,ORANGE),(.76,.08,GOLD),(.52,.16,BLUE),(.28,.24,PAPER)]),[])
    if name=="matn":
        return sum((box(-.65,y,z,1.3,.10,.09,c) for y,z,c in [(-.55,0,BLUE),(-.25,.02,ORANGE),(.05,.04,GOLD),(.35,.06,INK)]),[])
    if name=="sign":
        return box(-.4,-.15,-.12,.8,.74,.24,BLUE)+sum((box(x,-.75+abs(x)*.35,-.10,.15,.65,.20,ORANGE) for x in [-.4,-.2,0,.2]),[])+box(-.68,-.12,-.10,.3,.38,.2,GOLD)
    if name=="masroufi":
        return sum((shifted(disc(.42,-.42+i*.15,.12,c),-.35,0,0)
                    for i,c in enumerate([BLUE,ORANGE,GOLD,PAPER,GOLD])),[]) + shifted(tube(.31,.025,.34,ORANGE),-.35,0,0) + shifted(disc(.34,-.26,.13,GOLD),.47,-.32,0)
    if name=="sfas":
        return (box(-.72,-.58,-.28,1.44,1.16,.16,BLUE)
                + sum((box(x,-.4,-.1,.19,.8,.38,GOLD) for x in [-.52,-.1,.32]),[])
                + box(-.8,.4,-.12,1.6,.18,.42,ORANGE))
    if name=="moneymate":
        return (box(-.8,-.65,-.26,1.6,.15,.35,BLUE)
                + sum((box(x,-.5,-.22,.32,h,.29,c) for x,h,c in
                       [(-.64,.42,GOLD),(-.18,.73,ORANGE),(.28,1.08,BLUE)]),[]))
    if name=="skyelite":
        wing=[([(-.95,-.36,0),(.62,.16,.15),(.92,.56,.03),(-.52,.03,-.04)],ORANGE),
              ([(-.95,-.36,0),(-.52,.03,-.04),(.92,.56,.03),(.53,.04,-.10)],GOLD)]
        return wing+box(-.48,-.11,-.12,.94,.12,.14,BLUE)
    if name=="medcore":
        return (box(-.66,-.68,-.25,1.32,1.36,.32,BLUE)
                + box(-.16,-.48,.08,.32,.96,.12,ORANGE)
                + box(-.48,-.16,.09,.96,.32,.12,GOLD))
    if name=="rx-reader":
        return (sum((box(-.57+i*.07,-.68+i*.06,-.28+i*.13,1.02,1.28,.10,c)
                     for i,c in enumerate([BLUE,GOLD,PAPER])),[])
                + sum((box(-.35,y,.12,.65,.06,.025,ORANGE) for y in [-.34,-.10,.14,.38]),[]))
    return box(-.56,-.78,-.12,1.12,1.56,.18,PAPER)+sum((box(-.38,y,.07,.76,.06,.04,ORANGE) for y in [-.48,-.2,.08,.36]),[])

def render(name,theme):
    hero=name=="ribbon"
    w,h=(1000,360) if hero else (600,300)
    scale=155 if hero else 115
    bg,grid,shadow=("#f2ede3","#d4cbbd","#5c4438") if theme=="light" else ("#20242b","#40444b","#080a0d")
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{name} sculpture">',
           f'<defs><pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" fill="none" stroke="{grid}" stroke-width=".6" opacity=".5"/></pattern><radialGradient id="shadow"><stop stop-color="{shadow}" stop-opacity=".26"/><stop offset="1" stop-color="{shadow}" stop-opacity="0"/></radialGradient></defs>',
           '<style>.still{display:none}@media(prefers-reduced-motion:reduce){.moving{display:none}.still{display:inline}}</style>',
           f'<rect width="{w}" height="{h}" fill="{bg}"/><rect width="{w}" height="{h}" fill="url(#grid)"/>',
           f'<ellipse cx="{w/2}" cy="{h*.80}" rx="{w*.40}" ry="{h*.13}" fill="url(#shadow)"/>']
    faces=[]
    for poly,c in model(name):
        p=[rotate(q) for q in poly]
        n=unit(cross(sub(p[1],p[0]),sub(p[2],p[0])))
        light=.48+.52*abs(dot(n,unit((-.35,.6,.8))))
        col=rgb(mul(c,light))
        pts=" ".join(f"{w/2+x*scale:.1f},{h*.48-y*scale:.1f}" for x,y,z in p)
        faces.append((sum(q[2] for q in p)/len(p),f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width=".6" stroke-linejoin="round"/>'))
    parts.append('<defs><g id="sculpture">')
    parts.extend(s for _,s in sorted(faces))
    parts.append('</g></defs><use href="#sculpture" class="still"/><use href="#sculpture" class="moving"><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="2.4s" fill="freeze"/></use>')
    if hero:
        parts.append(f'<path d="M28 42V22h28M944 {h-22}h28v-20" fill="none" stroke="{grid}" stroke-width="1.5"/>')
    return "".join(parts)+"</svg>"

def collection(names,theme):
    w,h=1000,500/len(names)
    panels=[]
    for i,name in enumerate(names):
        svg=render(name,theme)
        prefix=f"p{i}-"
        svg=re.sub(r'id="([^"]+)"',lambda m:f'id="{prefix}{m[1]}"',svg)
        svg=re.sub(r'url\(#([^\)]+)\)',lambda m:f'url(#{prefix}{m[1]})',svg)
        svg=re.sub(r'href="#([^"]+)"',lambda m:f'href="#{prefix}{m[1]}"',svg)
        svg=svg.replace('width="600" height="300"',f'x="{i*w/len(names):.1f}" y="0" width="{w/len(names):.1f}" height="{h}"',1)
        panels.append(svg)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Project sculptures">'+"".join(panels)+"</svg>"

for theme in ("light","dark"):
    for name in ("ribbon","pharmacore","orbitx","fahmak","opticore","matn","sign","tafqeet",
                 "masroufi","sfas","moneymate","skyelite","medcore","rx-reader"):
        (OUT/f"{name}-{theme}.svg").write_text(render(name,theme),encoding="utf-8")
    for name,items in [("learning-fibre",["fahmak","opticore"]),("arabic-ai",["matn","sign","tafqeet"])]:
        (OUT/f"{name}-{theme}.svg").write_text(collection(items,theme),encoding="utf-8")
