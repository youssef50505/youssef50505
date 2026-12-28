"""Build the original, self-contained SVG illustrations used by the profile."""
from pathlib import Path
from math import sin, cos, pi, sqrt
from html import escape

OUT = Path(__file__).resolve().parents[1] / "assets" / "orbit"
OUT.mkdir(parents=True, exist_ok=True)

def rotate(p, ax=.88, ay=-.30, az=-.22):
    x,y,z=p
    y,z=y*cos(ax)-z*sin(ax),y*sin(ax)+z*cos(ax)
    x,z=x*cos(ay)+z*sin(ay),-x*sin(ay)+z*cos(ay)
    return (x*cos(az)-y*sin(az),x*sin(az)+y*cos(az),z)

def shade(a,b,c, base):
    u=[b[i]-a[i] for i in range(3)]
    v=[c[i]-a[i] for i in range(3)]
    n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
    length=sqrt(sum(x*x for x in n)) or 1
    light=max(0, sum(n[i]*[-.35,-.55,.76][i] for i in range(3))/length)
    k=.31+.69*light
    return "#"+"".join(f"{min(255,int(x*k+12*light**8)):02x}" for x in base)

def mesh(polys, cx, cy, scale, base):
    faces=[]
    for poly in polys:
        p=[rotate(q) for q in poly]
        col=shade(p[0],p[1],p[2],base)
        pts=" ".join(f"{cx+x*scale:.1f},{cy+y*scale:.1f}" for x,y,z in p)
        faces.append((sum(q[2] for q in p)/len(p),f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width=".55" stroke-linejoin="round"/>'))
    return "".join(s for _,s in sorted(faces))

def torus(radius=1, tube=.16, z=0, n=80, m=12):
    def p(i,j):
        u,v=2*pi*i/n,2*pi*j/m
        return ((radius+tube*cos(v))*cos(u),(radius+tube*cos(v))*sin(u),z+tube*sin(v))
    return [[p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)] for i in range(n) for j in range(m)]

def extrude(points, low=-.06, high=.10):
    top=[(x,y,high) for x,y in points]
    bottom=[(x,y,low) for x,y in points]
    return [top, bottom[::-1]]+[[bottom[i],bottom[(i+1)%len(points)],top[(i+1)%len(points)],top[i]] for i in range(len(points))]

def box(x,y,z,s):
    p=[(x,y),(x+s,y),(x+s,y+s),(x,y+s)]
    return extrude(p,z,z+s)

def defs():
    return """<defs>
    <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#101a2c"/><stop offset=".55" stop-color="#080e1c"/><stop offset="1" stop-color="#11152a"/></linearGradient>
    <radialGradient id="glow"><stop stop-color="#176e76" stop-opacity=".6"/><stop offset="1" stop-color="#10213b" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#6487a4" stroke-opacity=".16" stroke-width=".7"/></pattern>
    </defs>"""

def hero():
    y=[(-.49,-.47),(-.23,-.47),(0,-.10),(.23,-.47),(.49,-.47),(.14,.10),(.14,.53),(-.14,.53),(-.14,.10)]
    art=mesh(torus(1.05,.15)+torus(.82,.035,-.03,64,8),746,181,125,(63,217,207))
    glyph=mesh(extrude(y,-.10,.16),746,181,125,(255,190,89))
    ticks="".join(f'<path d="M{746+154*cos(i*pi/36):.1f} {181+154*sin(i*pi/36):.1f}l{(5 if i%3==0 else 2)*cos(i*pi/36):.1f} {(5 if i%3==0 else 2)*sin(i*pi/36):.1f}" stroke="#69b7bf" opacity=".55"/>' for i in range(72))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 360" role="img" aria-label="Youssef Hassan, full-stack developer in Cairo. An illuminated three-dimensional orbital Y seal.">
    {defs()}<rect width="1000" height="360" rx="18" fill="url(#bg)"/><rect width="1000" height="360" rx="18" fill="url(#grid)"/>
    <ellipse cx="750" cy="178" rx="250" ry="190" fill="url(#glow)"/>
    <path d="M28 28h24m-24 0v24M972 28h-24m24 0v24M28 332h24m-24 0v-24M972 332h-24m24 0v-24" stroke="#527a86" fill="none"/>
    <g font-family="ui-monospace,Consolas,monospace" font-size="12" letter-spacing="2.2">
    <text x="53" y="63" fill="#5ee3cc">CAIRO / EGYPT</text><text x="53" y="90" fill="#8394ad" font-size="10">DEVELOPER PORTFOLIO · 01</text></g>
    <text x="49" y="169" font-family="Arial,Helvetica,sans-serif" font-size="59" font-weight="700" letter-spacing="-3" fill="#f1f5f9">Youssef Hassan</text>
    <text x="53" y="207" font-family="Arial,Helvetica,sans-serif" font-size="21" fill="#aebdd1">Full-stack developer</text>
    <path d="M53 239h390" stroke="#385169"/><path d="M53 239h72" stroke="#5ee3cc" stroke-width="2"/>
    <text x="53" y="271" font-family="ui-monospace,Consolas,monospace" font-size="13" fill="#5ee3cc">APIs / WEB / MOBILE / 3D</text>
    <g opacity=".8"><circle cx="746" cy="181" r="153" fill="none" stroke="#315466" stroke-dasharray="2 7"/>{ticks}</g>
    <g><animateTransform attributeName="transform" type="rotate" from="0 746 181" to="360 746 181" dur="24s" repeatCount="indefinite"/>
    <circle cx="746" cy="28" r="4" fill="#f9bd61"/><circle cx="899" cy="181" r="3" fill="#5ee3cc"/></g>
    {art}{glyph}
    <text x="53" y="320" font-family="ui-monospace,Consolas,monospace" font-size="10" fill="#71869e" letter-spacing="1.4">PORTFOLIO / SYSTEMS &amp; INTERFACES</text>
    </svg>'''

def card(name, label, color, kind):
    base=tuple(int(color[i:i+2],16) for i in (0,2,4))
    if kind=="orbit":
        polys=torus(.83,.15)+torus(.54,.045,0,64,8)
    elif kind=="blocks":
        polys=box(-.75,-.75,-.15,.65)+box(.03,-.75,-.15,.65)+box(-.36,.03,-.15,.65)+box(-.36,-.36,.53,.6)
    elif kind=="fiber":
        polys=sum((torus(r,.065,z,56,8) for r,z in [(1,0),(.77,.08),(.54,.16),(.29,.24)]),[])
    elif kind=="text":
        polys=sum((box(-.78,y,z, .28)+box(-.40,y,z,.28)+box(-.02,y,z,.28)+box(.36,y,z,.28) for y,z in [(-.67,0),(-.22,0),(.23,0)]),[])
    else:
        polys=torus(.78,.20)+extrude([(-.38,-.32),(-.14,-.32),(0,-.02),(.16,-.32),(.39,-.32),(.12,.12),(.12,.39),(-.12,.39),(-.12,.12)])
    icon=mesh(polys,365,110,65,base)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 470 220" role="img" aria-label="{escape(name)}">
    {defs()}<rect width="470" height="220" rx="12" fill="url(#bg)"/><rect width="470" height="220" rx="12" fill="url(#grid)"/>
    <ellipse cx="362" cy="110" rx="105" ry="100" fill="url(#glow)"/>
    <circle cx="365" cy="110" r="85" stroke="#486171" stroke-dasharray="2 5" fill="none"/>
    {icon}<path d="M22 148h213" stroke="#40556a"/><path d="M22 148h45" stroke="#{color}" stroke-width="2"/>
    <text x="22" y="48" fill="#{color}" font-family="Consolas,monospace" font-size="11" letter-spacing="1.4">{escape(label)}</text>
    <text x="20" y="117" fill="#f1f5f9" font-family="Arial,Helvetica,sans-serif" font-size="25" font-weight="700">{escape(name)}</text>
    <text x="22" y="179" fill="#8fa4b9" font-family="Consolas,monospace" font-size="10" letter-spacing="1">PROJECT / OPEN REPOSITORY</text>
    </svg>'''

if __name__ == "__main__":
    (OUT/"hero.svg").write_text(hero(),encoding="utf-8")
    for slug,name,label,color,kind in [
    ("pharma","PharmaCore","01 / HEALTH TECH","5ee3cc","blocks"),
    ("orbitx","ORBITX","02 / SPACE","f9bd61","orbit"),
    ("fahmak","Fahmak 3alena","03 / EDTECH","9fa9ff","blocks"),
    ("opticore","OptiCore 3D","04 / WEBGL","5ee3cc","fiber"),
    ("matn","Matn","05 / ARABIC NLP","f9bd61","text"),
    ("sign","AI Sign Translator","06 / AI VISION","9fa9ff","seal")]:
        (OUT/f"{slug}.svg").write_text(card(name,label,color,kind),encoding="utf-8")
