"""Builds the animated panels in ../assets. Run: python source/build.py"""
import os,sys,random,html
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from ttf import Font
F=Font(H+'/BricolageGrotesque-Bold.ttf'); OUT=sys.argv[1] if len(sys.argv)>1 else H+'/../assets'
INK,PAPER,COBALT,CORAL,SUN,MINT,PINK='#170B3B','#FFFDF5','#3A2BFF','#FF5A3C','#FFC400','#19D59D','#FF86D3'
P=10  # every loop lasts 10s, so the panels stay in step
W=840
class S:
    def __init__(s,name,h,bg,title,desc): s.name,s.h,s.bg,s.title,s.desc=name,h,bg,title,desc; s.b=[]; s.css=[]; s.n=0
    def add(s,*x): s.b+=x
    def kf(s,steps,dur=P,delay=0,it='infinite',ease='ease-in-out'):
        """steps: [(seconds, css)]; returns a class name"""
        s.n+=1; c=f'k{s.n}'
        s.css.append(f'@keyframes {c}{{'+''.join(f'{t/dur*100:.2f}%{{{v}}}' for t,v in steps)+'}')
        s.css.append(f'.{c}{{animation:{c} {dur}s {ease} calc({delay}s - var(--t,0s)) {it} both}}'); return c
    def text(s,t,x,y,z,fill=INK,a='start'): return f'<path fill="{fill}" d="{F.path(t,x,y,z,a)}"/>'
    def save(s):
        css=('.o{transform-box:fill-box;transform-origin:center}.ob{transform-box:fill-box;transform-origin:50% 100%}'
             '.ink{stroke:'+INK+';stroke-width:6;stroke-linejoin:round;stroke-linecap:round}'+''.join(s.css)+
             '@media (prefers-reduced-motion:reduce){*{animation:none!important}.mo{display:none}}')
        x=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {s.h}" width="{W}" height="{s.h}" role="img" aria-labelledby="t d">'
           f'<title id="t">{html.escape(s.title)}</title><desc id="d">{html.escape(s.desc)}</desc><style>{css}</style>'
           f'<rect width="{W}" height="{s.h}" fill="{s.bg}"/>'+''.join(s.b)+'</svg>')
        open(f'{OUT}/{s.name}.svg','w',encoding='utf-8',newline='\n').write(x)
def line(s,d,phase,extra=''):
    """the one line that runs through every panel, with a pulse racing along it"""
    c=s.kf([(0,'stroke-dashoffset:4.22'),(phase,'stroke-dashoffset:4.22'),(phase+1.6,'stroke-dashoffset:3.08'),(P,'stroke-dashoffset:3.08')],ease='linear')
    s.add(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="{INK}" stroke-width="28"/><path d="{d}" stroke="{PAPER}" stroke-width="16"/>'
          f'<path class="mo {c}" d="{d}" pathLength="1" stroke="{CORAL}" stroke-width="16" stroke-dasharray=".1 4"/></g>')
def words(s,t,l,x):
    s.add(s.text(t,x,108,76)); [s.add(s.text(v,x+2,162+i*39,31)) for i,v in enumerate(l)]
def confetti(s,cx,cy,t,n=22,seed=1,r=(90,230)):
    import math; R=random.Random(seed)
    for i in range(n):
        a=R.uniform(0,2*math.pi); q=R.uniform(*r); dx,dy=q*math.cos(a),q*math.sin(a)*.8-40; col=[SUN,MINT,PINK,PAPER,COBALT][i%5]
        c=s.kf([(0,'transform:none;opacity:0'),(t-.01,'transform:none;opacity:0'),(t,'transform:none;opacity:1'),
                (t+.6,f'transform:translate({dx:.0f}px,{dy:.0f}px) rotate({R.randint(180,500)}deg);opacity:1'),
                (t+1.7,f'transform:translate({dx*1.1:.0f}px,{dy+190:.0f}px) rotate({R.randint(500,900)}deg);opacity:0'),(P,'opacity:0')],ease='ease-out')
        s.add(f'<g class="mo {c} o"><rect x="{cx-8}" y="{cy-5}" width="16" height="10" rx="2" fill="{col}" stroke="{INK}" stroke-width="3"/></g>')

# ---------------------------------------------------------------- hero
s=S('hero',460,COBALT,'Mahesh','A pen writes the name Mahesh in one continuous line. I build apps for small, annoying problems.')
h=lambda o:f'C{o+30} -6 {o+82} -120 {o+86} -178C{o+88} -216 {o+60} -222 {o+54} -184C{o+48} -140 {o+44} -60 {o+38} 0C{o+46} -45 {o+72} -97 {o+98} -97C{o+122} -97 {o+116} -60 {o+112} -36C{o+108} -12 {o+112} 0 {o+128} 0'
NAME=('M-140 -30C-90 40 -30 -97 8 -97C32 -97 28 -60 24 -35L18 0C26 -45 52 -97 78 -97C102 -97 97 -62 93 -38L87 0C95 -45 121 -97 147 -97C171 -97 165 -60 161 -36C157 -12 161 0 177 0'
 'C215 0 236 -97 292 -97C306 -97 316 -92 320 -84C306 -100 238 -106 234 -44C231 -4 262 4 282 -8C304 -22 318 -60 322 -90C316 -55 311 -30 313 -15C315 0 330 2 344 0'
 +h(344)+'C510 0 556 -40 554 -72C552 -104 508 -104 502 -54C497 -10 524 2 544 0C580 -4 606 -60 624 -106C628 -78 662 -54 656 -22C651 6 616 8 606 -12C624 4 656 4 678 0'
 +h(678)+'C870 0 905 60 850 100C800 136 748 120 748 190L748 300')
TR='translate(72 262) scale(.84)'
DR,EZ=4.2,'cubic-bezier(.4,.1,.5,1)'
def draw(col,w,delay,cls=''):
    c=s.kf([(0,'stroke-dashoffset:1'),(DR,'stroke-dashoffset:0')],DR,delay,1,EZ)
    return f'<path class="{c}" d="{NAME}" pathLength="1" stroke-dasharray="1 1.2" stroke="{col}" stroke-width="{w}"/>'
s.add(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">')
# rainbow echoes: slide behind the name and keep swinging
for i,(col,k) in enumerate([(MINT,3),(PINK,2),(CORAL,1)]):
    a=11*k
    w=s.kf([(0,f'transform:translate({a}px,{a}px)'),(1.5,f'transform:translate({-a}px,{a*1.1}px)'),(3,f'transform:translate({-a}px,{-a*.8}px)'),(4,f'transform:translate({a}px,{-a*.8}px)'),(5,f'transform:translate({a}px,{a}px)')],5,DR+.6)
    s.add(f'<g class="{w}" transform="translate({a} {a})"><g transform="{TR}">{draw(INK,34,.12*k)}{draw(col,22,.12*k)}</g></g>')
pl=s.kf([(0,'stroke-dashoffset:4.22'),(2.2,'stroke-dashoffset:3.08'),(P,'stroke-dashoffset:3.08')],P,DR+1,ease='linear')
s.add(f'<g transform="{TR}">{draw(INK,34,0)}{draw(PAPER,20,0)}<path class="mo {pl}" d="{NAME}" pathLength="1" stroke="{SUN}" stroke-width="20" stroke-dasharray=".1 4"/></g></g>')
# the pen
mv=s.kf([(0,'offset-distance:0%'),(DR,'offset-distance:100%')],DR,0,1,EZ)
bye=s.kf([(0,'transform:none'),(.5,'transform:translateY(300px)')],.5,DR-.05,1,'ease-in')
s.add(f'<g class="mo {bye}"><g transform="{TR}"><g class="{mv}" style="offset-path:path(\'{NAME}\');offset-rotate:0deg"><g transform="rotate(32)" class="ink"><path d="M0 0L-15 -36H15Z" fill="{PAPER}"/><path d="M0 0L-6 -14H6Z" fill="{INK}"/><rect x="-15" y="-190" width="30" height="154" fill="{SUN}"/><rect x="-15" y="-214" width="30" height="30" rx="8" fill="{CORAL}"/></g></g></g></g>')
ty=s.kf([(0,'opacity:0;transform:translateY(40px)'),(.7,'opacity:1;transform:none')],.7,3.2,1,'cubic-bezier(.2,1.6,.4,1)')
s.add(f'<g class="{ty}">'+s.text('I build apps for small,',60,368,42,PAPER)+s.text('annoying problems.',60,418,42,PAPER)+'</g>')
s.save()

RD='M700 -20V230Q700 292 640 292H200Q140 292 140 350V380'   # right to left
LR='M140 -20V230Q140 292 200 292H640Q700 292 700 350V380'   # left to right
# ---------------------------------------------------------------- Okalife
TEAL,AMBER='#0F766E','#FBBF24'
s=S('okalife',420,TEAL,'Okalife','Two doses get ticked off. The third is missed, so the family gets an alert.')
line(s,'M700 -20V230Q700 292 640 292H120a32 32 0 0 0 0 64H640Q700 356 700 410V460',.8)
s.add(s.text('Okalife',56,108,76,PAPER),s.text('Keeps medicines on time',58,162,31,PAPER),s.text('and family in the loop.',58,201,31,PAPER))
orb=s.kf([(0,'transform:rotate(0deg)'),(P,'transform:rotate(360deg)')],ease='linear')
s.add(f'<g transform="translate(400 80)"><circle r="33" fill="none" stroke="{PAPER}" stroke-width="8"/><circle r="12" fill="{PAPER}"/><g class="{orb}">'
 +''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{AMBER}" stroke="{TEAL}" stroke-width="4"/>' for x,y in [(-16.5,-28.6),(29.9,-13.9),(-8.5,31.9)])+'</g></g>')
s.add(f'<rect class="ink" x="478" y="26" width="316" height="220" rx="20" fill="{PAPER}"/>')
for i,(tm,col) in enumerate([('8 am',PINK),('1 pm',COBALT),('9 pm',SUN)]):
    y=40+i*62; t=1+i*1.7; ok=i<2
    if i<2: s.add(f'<path d="M500 {y+57}H772" stroke="{INK}" stroke-opacity=".15" stroke-width="3"/>')
    hop=s.kf([(0,'transform:none'),(t,'transform:none'),(t+.2,'transform:translateY(-12px) rotate(-14deg)'),(t+.45,'transform:none'),(P,'transform:none')])
    s.add(f'<g class="{hop} o"><g transform="rotate(-30 524 {y+27})"><rect x="502" y="{y+16}" width="44" height="22" rx="11" fill="{PAPER}"/><path d="M524 {y+16}H513a11 11 0 0 0 0 22H524Z" fill="{col}"/><path d="M524 {y+16}V{y+38}" stroke="{INK}" stroke-width="4"/><rect x="502" y="{y+16}" width="44" height="22" rx="11" fill="none" stroke="{INK}" stroke-width="4"/></g></g>'+s.text(tm,562,y+37,29))
    s.add(f'<rect x="734" y="{y+8}" width="38" height="38" rx="11" fill="#ECE8F7" stroke="{INK}" stroke-width="4"/>')
    m=s.kf([(0,'transform:scale(0)'),(t+.3,'transform:scale(0)'),(t+.5,'transform:scale(1.3)'),(t+.7,'transform:none'),(9.4,'transform:none'),(9.7,'transform:scale(0)'),(P,'transform:scale(0)')])
    s.add(f'<g class="{m} o"><rect x="734" y="{y+8}" width="38" height="38" rx="11" fill="{MINT if ok else CORAL}" stroke="{INK}" stroke-width="4"/>'
     +(f'<path d="M744 {y+28}l7 7l12 -15" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' if ok else s.text('!',753,y+37,29,INK,'middle'))+'</g>')
al=s.kf([(0,'transform:scale(0) rotate(-12deg)'),(5.2,'transform:scale(0) rotate(-12deg)'),(5.5,'transform:scale(1.12) rotate(3deg)'),(5.7,'transform:none')]+[(5.9+i*.1,f'transform:rotate({(-1)**i*2.5}deg)') for i in range(6)]+[(6.6,'transform:none'),(9.4,'transform:none'),(9.7,'transform:scale(0)'),(P,'transform:scale(0) rotate(-12deg)')])
wd=F.width('Family alerted',27)+44
s.add(f'<g class="{al} o"><path class="ink" d="M534 222H{534+wd-32:.0f}q16 0 16 16V260q0 16 -16 16H534q-16 0 -16 -16V238q0 -16 16 -16Z" fill="{SUN}"/>'+s.text('Family alerted',540,258,27)+'</g>')
s.save()

# ---------------------------------------------------------------- PadNotes
s=S('padnotes',340,PAPER,'PadNotes','A pen draws on a tablet, highlights the drawing, then starts again.')
s.add(f'<defs><pattern id="g" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="14" cy="14" r="2" fill="#CFC6F5"/></pattern></defs><rect width="840" height="340" fill="url(#g)"/>')
line(s,RD,2.2); words(s,'PadNotes',['A handwriting app for the','Xiaomi Pad 7 and its pen.'],56)
FL='M96 128C60 120 64 70 100 78C92 36 142 30 142 70C172 44 204 82 172 104C208 118 182 160 150 142C148 180 98 176 104 138C100 134 98 131 96 128C108 92 150 92 150 116C150 142 112 140 118 114C122 100 142 106 136 118'
fd=s.kf([(0,'stroke-dashoffset:1;opacity:1'),(.4,'stroke-dashoffset:1'),(4,'stroke-dashoffset:0'),(9.2,'stroke-dashoffset:0;opacity:1'),(9.6,'stroke-dashoffset:0;opacity:0'),(P,'stroke-dashoffset:1;opacity:0')])
hd=s.kf([(0,'stroke-dashoffset:1;opacity:1'),(4.9,'stroke-dashoffset:1'),(6.1,'stroke-dashoffset:0'),(9.2,'stroke-dashoffset:0;opacity:1'),(9.6,'stroke-dashoffset:0;opacity:0'),(P,'stroke-dashoffset:1;opacity:0')])
pm=s.kf([(0,'offset-distance:0%'),(.4,'offset-distance:0%'),(4,'offset-distance:100%'),(P,'offset-distance:100%')])
pv=s.kf([(0,'transform:translate(60px,-60px);opacity:0'),(.4,'transform:none;opacity:1'),(4,'transform:none;opacity:1'),(4.9,'transform:translate(-76px,78px)'),(6.1,'transform:translate(84px,78px);opacity:1'),(6.8,'transform:translate(160px,-40px);opacity:0'),(P,'transform:translate(60px,-60px);opacity:0')])
tl=s.kf([(0,'transform:rotate(-1.5deg)'),(5,'transform:rotate(2deg)'),(P,'transform:rotate(-1.5deg)')])
s.add(f'<g transform="translate(520 30) rotate(5)"><g class="{tl} o"><rect class="ink" width="270" height="222" rx="24" fill="{INK}"/><rect x="14" y="14" width="242" height="194" rx="10" fill="#EDE8FF"/>'
 f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path class="{hd}" d="M60 192H222" pathLength="1" stroke-dasharray="1 1.2" stroke="{SUN}" stroke-width="20"/><path class="{fd}" d="{FL}" pathLength="1" stroke-dasharray="1 1.2" stroke="{COBALT}" stroke-width="9"/></g>'
 f'<g class="mo {pv}"><g class="{pm}" style="offset-path:path(\'{FL}\');offset-rotate:0deg"><g transform="rotate(35)" class="ink"><path d="M0 0L-11 -28H11Z" fill="{PAPER}"/><rect x="-11" y="-140" width="22" height="112" rx="5" fill="{PINK}"/></g></g></g></g></g>')
s.save()

# ---------------------------------------------------------------- StepLock
s=S('steplock',340,CORAL,'StepLock','A shoe walks along the line, the step ring fills, and the phone unlocks.')
line(s,LR,3.6); words(s,'StepLock',['Your phone stays locked','until you walk.'],330)
T0,T1=.6,5.8
ring=s.kf([(0,'stroke-dashoffset:1'),(T0,'stroke-dashoffset:1'),(T1,'stroke-dashoffset:0'),(9.5,'stroke-dashoffset:0'),(P,'stroke-dashoffset:1')],ease='linear')
sh=s.kf([(0,'transform:none'),(T1,'transform:none'),(T1+.25,'transform:translateY(-20px) rotate(-6deg)'),(9.5,'transform:translateY(-16px)'),(P,'transform:none')])
ph=s.kf([(0,'transform:none')]+[(T1-.8+i*.1,f'transform:rotate({(-1)**i*3}deg)') for i in range(8)]+[(T1+.05,'transform:scale(1.12)'),(T1+.5,'transform:none'),(P,'transform:none')])
gl=s.kf([(0,'opacity:0'),(T1,'opacity:0'),(T1+.15,'opacity:1'),(9.4,'opacity:1'),(P,'opacity:0')])
s.add(f'<g class="{ph} o"><rect class="ink" x="62" y="26" width="156" height="232" rx="26" fill="{INK}"/><rect x="74" y="38" width="132" height="208" rx="16" fill="{PAPER}"/><rect class="{gl}" opacity="0" x="74" y="38" width="132" height="208" rx="16" fill="{MINT}"/>'
 f'<g transform="rotate(-90 140 142)" fill="none" stroke-width="13"><circle cx="140" cy="142" r="52" stroke="{INK}" stroke-opacity=".16"/><circle class="{ring}" stroke-dashoffset=".4" cx="140" cy="142" r="52" pathLength="1" stroke-dasharray="1 1.2" stroke="{COBALT}"/></g>'
 f'<g class="{sh}"><path d="M125 142V126a15 15 0 0 1 30 0V142" fill="none" stroke="{INK}" stroke-width="8"/></g><rect x="114" y="136" width="52" height="38" rx="8" fill="{INK}"/><circle cx="140" cy="155" r="5" fill="{SUN}"/></g>')
N=10; steps=[(0,'transform:translate(-60px,0);opacity:0'),(T0-.2,'transform:translate(0,0);opacity:1')]
for i in range(N):
    a=T0+(T1-T0)*i/N; b=(T1-T0)/N; x=400*i/N; dx=400/N
    steps+=[(a,f'transform:translate({x:.0f}px,0) rotate(0deg)'),(a+b*.45,f'transform:translate({x+dx*.55:.0f}px,-20px) rotate(-14deg)'),(a+b*.85,f'transform:translate({x+dx:.0f}px,0) rotate(5deg)')]
steps+=[(T1,'transform:translate(400px,0)'),(T1+.3,'transform:translate(400px,-46px) rotate(-360deg)'),(T1+.6,'transform:translate(400px,0) rotate(-360deg)'),(9.3,'transform:translate(400px,0) rotate(-360deg);opacity:1'),(9.7,'transform:translate(400px,0) rotate(-360deg);opacity:0'),(P,'transform:translate(-60px,0) rotate(-360deg);opacity:0')]
w=s.kf(steps)
s.add(f'<g transform="translate(218 229)"><g class="{w} o"><g class="ink" transform="scale(.76)" style="stroke-width:7"><path d="M4 8C14 16 26 14 32 4L58 26C70 34 92 32 92 50V54H4Z" fill="{SUN}"/><path d="M0 52H96V56Q96 64 86 64H8Q0 64 0 56Z" fill="{PAPER}"/><path d="M40 24L50 14M50 32L60 22" fill="none"/></g></g></g>')
confetti(s,140,130,T1+.05,26,4); s.save()

# ---------------------------------------------------------------- Paisora AI
s=S('paisora',340,MINT,'Paisora AI','Bank text messages fly in and turn into rows of a spending ledger.')
line(s,RD,5.0); words(s,'Paisora AI',['Turns bank SMS into a','private spending ledger.'],56)
rows=[('Rs.500 at Zomato','Food','₹500',CORAL),('Rs.240 at Uber','Travel','₹240',COBALT),('Rs.999 at D-Mart','Groceries','₹999',PINK)]
s.add(f'<rect class="ink" x="478" y="26" width="316" height="236" rx="20" fill="{PAPER}"/>')
for i,(sms,cat,amt,col) in enumerate(rows):
    y=44+i*68; t=.5+i*1.9
    s.add(f'<path d="M500 {y+62}H772" stroke="{INK}" stroke-opacity=".15" stroke-width="3"/>' if i<2 else '')
    r=s.kf([(0,'transform:scaleY(0);opacity:0'),(t+1.25,'transform:scaleY(0);opacity:0'),(t+1.26,'transform:scaleY(0);opacity:1'),(t+1.5,'transform:scaleY(1.25)'),(t+1.7,'transform:none'),(9.4,'transform:none;opacity:1'),(9.8,'transform:scaleY(0);opacity:0'),(P,'transform:scaleY(0);opacity:0')])
    s.add(f'<g class="{r} o"><rect x="498" y="{y+8}" width="36" height="36" rx="11" fill="{col}" stroke="{INK}" stroke-width="4"/>'+s.text(cat,548,y+36,29)+s.text(amt,774,y+36,29,INK,'end')+'</g>')
for i,(sms,cat,amt,col) in enumerate(rows):
    y=44+i*68; t=.5+i*1.9; wd=F.width(sms,27)+44; x=636-wd/2
    b=s.kf([(0,'transform:translate(420px,-120px) rotate(24deg);opacity:0'),(t-.01,'transform:translate(420px,-120px) rotate(24deg);opacity:0'),(t,'transform:translate(420px,-120px) rotate(24deg);opacity:1'),(t+.4,'transform:translate(-14px,4px) rotate(-5deg)'),(t+.6,'transform:none'),(t+1.05,'transform:none'),(t+1.27,'transform:scaleY(0);opacity:1'),(t+1.28,'transform:scaleY(0);opacity:0'),(P,'transform:scaleY(0);opacity:0')])
    s.add(f'<g class="mo {b} o"><path class="ink" d="M{x+16:.0f} {y}H{x+wd-16:.0f}q16 0 16 16V{y+38}q0 16 -16 16H{x+30:.0f}l-22 14 4 -18q-12 -4 -12 -14V{y+16}q0 -16 16 -16Z" fill="{SUN}"/>'+s.text(sms,x+22,y+36,27)+'</g>')
s.save()

# ---------------------------------------------------------------- JobPilot
s=S('jobpilot',340,SUN,'JobPilot','A form fills itself in field by field. The submit button waits for a person.')
line(s,LR,6.4); words(s,'JobPilot',['Fills in job applications.','You press submit.'],372)
s.add(f'<rect class="ink" x="44" y="24" width="290" height="240" rx="20" fill="{PAPER}"/>')
flds=[('Name',150,MINT),('Email',196,MINT),('Notice period',120,CORAL)]
cur=[(0,'transform:translate(330px,250px)')]
for i,(lb,wd,col) in enumerate(flds):
    y=42+i*50; t=.7+i*1.3
    box=s.kf([(0,f'fill:#ECE8F7'),(t+.2,'fill:#ECE8F7'),(t+.9,f'fill:{col}'),(9.3,f'fill:{col}'),(9.8,'fill:#ECE8F7'),(P,'fill:#ECE8F7')])
    pop=s.kf([(0,'transform:none'),(t+.1,'transform:none'),(t+.25,'transform:scale(1.06)'),(t+.5,'transform:none'),(P,'transform:none')])
    tx=s.kf([(0,'clip-path:inset(0 100% 0 0)'),(t+.2,'clip-path:inset(0 100% 0 0)'),(t+.9,'clip-path:inset(0 0 0 0)'),(9.3,'clip-path:inset(0 0 0 0)'),(9.7,'clip-path:inset(0 100% 0 0)'),(P,'clip-path:inset(0 100% 0 0)')],ease='steps(9)')
    val=['Mahesh','mahesh@…','Needs you'][i]
    s.add(f'<g class="{pop} o"><rect class="{box}" x="62" y="{y}" width="254" height="42" rx="10" fill="{col}" stroke="{INK}" stroke-width="4"/><g class="{tx}">'+s.text(val,76,y+31,27)+'</g></g>')
    cur+=[(t,f'transform:translate(230px,{y+22}px)'),(t+.95,f'transform:translate(262px,{y+26}px)')]
sb=s.kf([(0,'transform:none'),(4.9,'transform:none')]+[(5+i*.35,f'transform:scale({1.1 if i%2==0 else 1}) rotate({[-3,0,3,0][i%4]}deg)') for i in range(10)]+[(8.4,'transform:none'),(P,'transform:none')])
s.add(f'<g class="{sb} o"><rect class="ink" x="62" y="200" width="146" height="48" rx="24" fill="{COBALT}"/>'+s.text('Submit',135,234,28,PAPER,'middle')+'</g>')
cur+=[(5,'transform:translate(262px,214px)'),(9,'transform:translate(262px,214px)'),(P,'transform:translate(330px,250px)')]
s.add(f'<g class="{s.kf(cur,ease="cubic-bezier(.6,0,.2,1)")}" transform="translate(262 214)"><path class="ink" d="M0 0L0 40L11 31L19 48L29 43L21 27L35 25Z" fill="{PINK}" style="stroke-width:5"/></g>')
s.save()

# ---------------------------------------------------------------- Bmstracker
s=S('bmstracker',430,PINK,'Bmstracker','A bell rings and movie tickets burst out when new shows open.')
line(s,'M700 -20V262Q700 324 640 324H262C196 324 146 284 184 260C228 234 262 318 204 346C160 366 140 362 140 384',7.8)
words(s,'Bmstracker',['A Telegram bot that pings you','when new movie shows open.'],56)
R=random.Random(7)
for i in range(9):
    ang=-80+i*20; dx=(i-4)*26; dy=-60-R.randint(0,60); col=[SUN,PAPER,MINT][i%3]
    c=s.kf([(0,'transform:translate(0,0) scale(.2);opacity:0'),(2.2+i*.12,'transform:translate(0,0) scale(.2);opacity:0'),(2.3+i*.12,'transform:translate(0,0) scale(.4);opacity:1'),(3+i*.12,f'transform:translate({dx}px,{dy}px) rotate({ang}deg);opacity:1'),(4.6+i*.12,f'transform:translate({dx*1.3:.0f}px,{dy+380}px) rotate({ang*4}deg);opacity:1'),(4.7+i*.12,f'transform:translate({dx*1.3:.0f}px,{dy+380}px);opacity:0'),(P,'opacity:0')],ease='ease-out')
    s.add(f'<g class="mo {c} o"><path class="ink" d="M652 122h96v14a11 11 0 0 0 0 22v14h-96v-14a11 11 0 0 0 0 -22Z" fill="{col}" style="stroke-width:5"/></g>')
bell=s.kf([(0,'transform:none'),(1.2,'transform:none')]+[(1.3+i*.13,f'transform:rotate({(-1)**i*(24-i*.9):.0f}deg)') for i in range(22)]+[(4.4,'transform:none'),(P,'transform:none')])
bd=s.kf([(0,'transform:scale(0)'),(2,'transform:scale(0)'),(2.25,'transform:scale(1.4)'),(2.5,'transform:none'),(9.4,'transform:none'),(9.7,'transform:scale(0)'),(P,'transform:scale(0)')])
s.add(f'<g class="{bell}" style="transform-origin:700px 60px"><g class="ink"><circle cx="700" cy="226" r="17" fill="{INK}"/><path d="M700 62C644 62 640 112 638 150C637 182 624 194 614 212H786C776 194 763 182 762 150C760 112 756 62 700 62Z" fill="{SUN}"/><circle cx="700" cy="54" r="11" fill="{PAPER}"/></g></g>')
s.add(f'<g class="{bd} o"><circle class="ink" cx="766" cy="84" r="27" fill="{CORAL}"/>'+s.text('1',766,96,34,PAPER,'middle')+'</g>')
ar=s.kf([(i*1.25,f'transform:translateY({0 if i%2==0 else 8}px)') for i in range(9)])
s.add(f'<g class="{ar}"><path class="ink" d="M112 380H168L140 416Z" fill="{PAPER}"/></g>')
s.save()
for f in sorted(os.listdir(OUT)):
    if f.endswith('.svg'): print(f, os.path.getsize(f'{OUT}/{f}')//1024,'KB')
