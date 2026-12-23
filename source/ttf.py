"""Tiny TrueType reader: turns strings into SVG path data."""
import struct
class Font:
    def __init__(s,p):
        d=s.d=open(p,'rb').read(); n=struct.unpack('>H',d[4:6])[0]; s.t={}
        for i in range(n):
            tag,_,o,l=struct.unpack('>4sIII',d[12+16*i:28+16*i]); s.t[tag.decode()]=(o,l)
        h=s.t['head'][0]; s.upm=s.u16(h+18); long=s.u16(h+50)
        ng=s.u16(s.t['maxp'][0]+4); lo=s.t['loca'][0]
        s.loca=[struct.unpack('>I',d[lo+4*i:lo+4*i+4])[0] if long else 2*s.u16(lo+2*i) for i in range(ng+1)]
        nh=s.u16(s.t['hhea'][0]+34); hm=s.t['hmtx'][0]
        s.adv=[s.u16(hm+4*min(i,nh-1)) for i in range(ng)]
        s.cmap={}; c=s.t['cmap'][0]
        for i in range(s.u16(c+2)):
            o=c+struct.unpack('>I',d[c+8+8*i:c+12+8*i])[0]
            if s.u16(o)==4:
                k=s.u16(o+6)//2
                for j in range(k):
                    e=s.u16(o+14+2*j); a=s.u16(o+16+2*k+2*j); dl=s.u16(o+16+4*k+2*j); rp=o+16+6*k+2*j; r=s.u16(rp)
                    for ch in range(a,min(e,0xFFFE)+1):
                        g=(ch+dl)&0xFFFF if r==0 else s.u16(rp+r+2*(ch-a))
                        if r and g: g=(g+dl)&0xFFFF
                        if g: s.cmap[ch]=g
    def u16(s,o): return struct.unpack('>H',s.d[o:o+2])[0]
    def i16(s,o): return struct.unpack('>h',s.d[o:o+2])[0]
    def glyph(s,g):
        o=s.t['glyf'][0]+s.loca[g]
        if s.loca[g]==s.loca[g+1]: return []
        n=s.i16(o); p=o+10; d=s.d
        if n<0:
            out=[]
            while 1:
                f,gi=s.u16(p),s.u16(p+2); p+=4
                if f&1: dx,dy=s.i16(p),s.i16(p+2); p+=4
                else: dx,dy=struct.unpack('bb',d[p:p+2]); p+=2
                a,b,c_,e=1,0,0,1
                if f&8: a=e=s.i16(p)/16384; p+=2
                elif f&64: a,e=s.i16(p)/16384,s.i16(p+2)/16384; p+=4
                elif f&128: a,b,c_,e=[s.i16(p+2*i)/16384 for i in range(4)]; p+=8
                out+=[[(a*x+c_*y+dx,b*x+e*y+dy,on) for x,y,on in c] for c in s.glyph(gi)]
                if not f&32: return out
        ends=[s.u16(p+2*i) for i in range(n)]; p+=2*n; p+=2+s.u16(p); N=ends[-1]+1; fl=[]
        while len(fl)<N:
            f=d[p]; p+=1; fl.append(f)
            if f&8: fl+= [f]*d[p]; p+=1
        def co(sh,sm):
            nonlocal p; v=0; r=[]
            for f in fl:
                if f&sh: v+= d[p] if f&sm else -d[p]; p+=1
                elif not f&sm: v+=s.i16(p); p+=2
                r.append(v)
            return r
        X=co(2,16); Y=co(4,32); out=[]; a=0
        for e in ends: out.append([(X[i],Y[i],fl[i]&1) for i in range(a,e+1)]); a=e+1
        return out
    def width(s,t,z): return sum(s.adv[s.cmap[ord(c)]] for c in t)*z/s.upm
    def path(s,t,x,y,z,anchor='start'):
        k=z/s.upm; w=s.width(t,z); x-= {'start':0,'middle':w/2,'end':w}[anchor]; r=[]
        F=lambda a,b:f'{x+a*k:.1f} {y-b*k:.1f}'
        for ch in t:
            g=s.cmap[ord(ch)]
            for c in s.glyph(g):
                q=[]
                for i,(a,b,on) in enumerate(c):
                    A,B,O=c[i-1]
                    if not on and not O: q.append(((a+A)/2,(b+B)/2,1))
                    q.append((a,b,on))
                i0=next(i for i,v in enumerate(q) if v[2]); q=q[i0:]+q[:i0+1]
                r.append('M'+F(*q[0][:2])); i=1
                while i<len(q):
                    if q[i][2]: r.append('L'+F(*q[i][:2])); i+=1
                    else: r.append('Q'+F(*q[i][:2])+' '+F(*q[i+1][:2])); i+=2
                r.append('Z')
            x+=s.adv[g]*k
        return ''.join(r)
