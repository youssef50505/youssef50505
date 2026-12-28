"""Generate responsive, theme-aware profile illustrations from projected 3D meshes."""
from pathlib import Path
from math import sin, cos, pi
from html import escape
from build_orbit import mesh, torus, extrude, box

OUT = Path(__file__).resolve().parents[1] / "assets" / "cairo-circuit"
OUT.mkdir(parents=True, exist_ok=True)
THEMES = {
    "dark": dict(bg="#101725", end="#192638", ink="#f7f0e5", muted="#aabbd0", line="#34465a", grid="#557087", glow="#267c82"),
    "light": dict(bg="#f8f1e4", end="#e5e9e1", ink="#182a37", muted="#435e68", line="#b5c6bf", grid="#839e96", glow="#8ac9b8"),
}
PROJECTS = [
    ("pharma","PharmaCore","HEALTH TECH","5ee3cc","health"),
    ("orbitx","ORBITX · Mars Sentinel","SPACE SYSTEMS","f9bd61","planet"),
    ("fahmak","Fahmak 3alena","EDUCATION","9fa9ff","book"),
    ("opticore","OptiCore 3D","WEBGL","5ee3cc","fiber"),
    ("matn","Matn","ARABIC NLP","f9bd61","text"),
    ("sign","AI Sign Translator","COMPUTER VISION","9fa9ff","hand"),
    ("tafqeet","Tafqeet Desk","ARABIC UTILITIES","f9bd61","document"),
    ("masroufi","Masroufi","PERSONAL FINANCE","5ee3cc","chart"),
]

def palette(theme):
    t=THEMES[theme]
    return f"""<defs>
    <linearGradient id="bg" x2="1" y2="1"><stop stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['end']}"/></linearGradient>
    <radialGradient id="halo"><stop stop-color="{t['glow']}" stop-opacity=".55"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" fill="none" stroke="{t['grid']}" stroke-opacity=".22" stroke-width=".7"/></pattern>
    </defs>"""

def begin(w,h,theme,label):
    t=THEMES[theme]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">{palette(theme)}<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/><rect width="{w}" height="{h}" rx="14" fill="url(#grid)"/>'

def hero(theme):
    t=THEMES[theme]
    y=[(-.49,-.47),(-.23,-.47),(0,-.10),(.23,-.47),(.49,-.47),(.14,.10),(.14,.53),(-.14,.53),(-.14,.10)]
    seal=mesh(torus(1.05,.15)+torus(.82,.035,-.03,64,8),625,159,111,(63,217,207))
    glyph=mesh(extrude(y,-.10,.16),625,159,111,(255,190,89))
    ticks="".join(f'<path d="M{625+137*cos(i*pi/36):.1f} {159+137*sin(i*pi/36):.1f}l{4*cos(i*pi/36):.1f} {4*sin(i*pi/36):.1f}"/>' for i in range(72))
    return begin(850,320,theme,"Youssef Hassan, Cairo Circuit portfolio with an animated 3D seal")+f"""
    <ellipse cx="625" cy="160" rx="218" ry="155" fill="url(#halo)"/>
    <g fill="none" stroke="{t['line']}"><path d="M25 28h38m-38 0v22M825 292h-38m38 0v-22"/><circle cx="625" cy="159" r="138"/>{ticks}</g>
    <g><animateTransform attributeName="transform" type="rotate" from="0 625 159" to="360 625 159" dur="18s" repeatCount="indefinite"/>
    <circle cx="625" cy="21" r="4" fill="#f9bd61"/><circle cx="763" cy="159" r="3" fill="#5ee3cc"/></g>
    <g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="5s" repeatCount="indefinite"/>
    <g><animateTransform attributeName="transform" type="rotate" values="-4 625 159;4 625 159;-4 625 159" dur="8s" repeatCount="indefinite"/>{seal}{glyph}</g></g>
    <g font-family="Consolas,monospace" font-size="13" letter-spacing="2" fill="{t['muted']}"><text x="48" y="54">CAIRO / EGYPT</text><text x="48" y="286" font-size="11">PORTFOLIO · 3D / SOFTWARE</text></g>
    <text x="45" y="139" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="59" letter-spacing="-3" fill="{t['ink']}">Youssef Hassan</text>
    <text x="48" y="179" font-family="Arial,Helvetica,sans-serif" font-size="24" fill="{t['muted']}">Full-stack developer</text>
    <path d="M48 209h380" stroke="{t['line']}"/><path d="M48 209h76" stroke="#36ac9c" stroke-width="3"/>
    <text x="48" y="241" font-family="Consolas,monospace" font-size="15" fill="{t['muted']}">Arabic-first software · Web · Mobile · 3D</text>
    </svg>"""

def geometry(kind,base):
    if kind=="orbit": return mesh(torus(.83,.15)+torus(.54,.045,0,64,8),798,88,65,base)
    def slab(x,y,w,h,z,depth):
        return extrude([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],z,z+depth)
    if kind=="health":
        polys=extrude([(-.25,-.85),(.25,-.85),(.25,-.25),(.85,-.25),(.85,.25),(.25,.25),(.25,.85),(-.25,.85),(-.25,.25),(-.85,.25),(-.85,-.25),(-.25,-.25)],-.18,.22)
    elif kind=="planet":
        from math import sin,cos,pi
        def sphere(i,j):
            u=2*pi*i/36; v=pi*j/18
            return (.72*sin(v)*cos(u),.72*sin(v)*sin(u),.72*cos(v))
        polys=[[sphere(i,j+1),sphere(i+1,j+1),sphere(i+1,j),sphere(i,j)] for i in range(36) for j in range(18)]
        polys+=torus(.94,.035,0,64,8)
    elif kind=="book":
        polys=slab(-.86,-.6,.82,1.2,-.12,.18)+slab(.04,-.6,.82,1.2,-.12,.18)
        polys+=slab(-.78,-.52,.65,1.04,.06,.12)+slab(.13,-.52,.65,1.04,.06,.12)
    elif kind=="hand":
        polys=extrude([(-.52,.12),(-.78,-.22),(-.67,-.34),(-.39,-.11),(-.39,-.72),(-.23,-.76),(-.19,-.25),(-.13,-.85),(.04,-.87),(.07,-.25),(.17,-.75),(.33,-.72),(.30,-.17),(.48,-.55),(.62,-.49),(.51,.25),(.25,.70),(-.27,.70)],-.10,.13)
    elif kind=="document":
        polys=slab(-.57,-.8,1.14,1.6,-.15,.22)
        polys+=sum((slab(-.39,y,.78,.065,.07,.04) for y in [-.48,-.22,.04,.30,.56]),[])
    elif kind=="chart":
        polys=slab(-.82,-.67,1.64,1.34,-.20,.12)
        polys+=slab(-.65,-.30,.33,.60,-.08,.35)+slab(-.16,-.46,.33,.92,-.08,.55)+slab(.33,-.60,.33,1.20,-.08,.80)
    elif kind=="fiber":
        polys=sum((torus(r,.065,z,56,8) for r,z in [(1,0),(.77,.08),(.54,.16),(.29,.24)]),[])
    elif kind=="blocks":
        polys=box(-.75,-.75,-.15,.65)+box(.03,-.75,-.15,.65)+box(-.36,.03,-.15,.65)+box(-.36,-.36,.53,.6)
    elif kind=="text":
        polys=sum((box(x,y,0,.25) for x in [-.78,-.40,-.02,.36] for y in [-.67,-.22,.23]),[])
    else:
        polys=torus(.78,.20)+extrude([(-.38,-.32),(-.14,-.32),(0,-.02),(.16,-.32),(.39,-.32),(.12,.12),(.12,.39),(-.12,.39),(-.12,.12)])
    return mesh(polys,650,94,68,base)

def card(project,theme):
    slug,name,label,color,kind=project
    t=THEMES[theme]; base=tuple(int(color[i:i+2],16) for i in (0,2,4))
    return begin(800,190,theme,name+" — "+label)+f"""
    <ellipse cx="650" cy="95" rx="145" ry="93" fill="url(#halo)"/>
    <circle cx="650" cy="94" r="82" fill="none" stroke="{t['line']}" stroke-width="1" stroke-dasharray="3 6">
    <animate attributeName="stroke-dashoffset" from="0" to="-36" dur="5s" repeatCount="indefinite"/></circle>
    <g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="4s" repeatCount="indefinite"/>{geometry(kind,base)}</g>
    <path d="M34 35h24" stroke="#{color}" stroke-width="3"/>
    <text x="68" y="40" font-family="Consolas,monospace" font-size="18" letter-spacing="1.5" fill="{t['muted']}">{label}</text>
    <text x="32" y="103" font-family="Arial,Helvetica,sans-serif" font-size="45" font-weight="700" letter-spacing="-1.5" fill="{t['ink']}">{escape(name)}</text>
    <path d="M34 127h410" stroke="{t['line']}"/>
    <text x="34" y="155" font-family="Consolas,monospace" font-size="15" letter-spacing="1.2" fill="{t['muted']}">PROJECT / OPEN REPOSITORY</text>
    </svg>"""

for theme in THEMES:
    (OUT/f"hero-{theme}.svg").write_text(hero(theme),encoding="utf-8")
    for project in PROJECTS:
        (OUT/f"{project[0]}-{theme}.svg").write_text(card(project,theme),encoding="utf-8")
