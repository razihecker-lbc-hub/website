"""Adds the December 2026 decision texts + three parent/student reviews to the flying-testimonials band.
24 cards -> 32 (kept a multiple of 4 so the corners keep alternating). Visible time per card stays the same."""
import re,sys
BX='text-shadow: 0 0 var(--bx, 6px) rgba(228,236,241,.92)'
def wa(name,msgs):
    s=f'''          <div style="ANIM; width: 426px; max-height: 232px; box-sizing: border-box; will-change: transform; background: #0B141A; border-radius: 12px; overflow: hidden; font-family: 'Helvetica Neue', Arial, sans-serif; border: 1px solid rgba(255,255,255,.08); box-shadow: 0 24px 60px rgba(6,12,22,.6)">
            <div style="display: flex; align-items: center; gap: 8px; padding: 5px 11px; background: #1F2C34">
              <span style="color: #E9EDEF; font-size: 12px">‹</span>
              <div style="width: 30px; height: 30px; border-radius: 50%; background: #3B4A54"></div>
              <div style="display: flex; flex-direction: column">
                <span style="font-size: 13.5px; font-weight: 600; color: transparent; {BX}">{name}</span>
                <span style="color: #8696A0; font-size: 11px">online</span>
              </div>
            </div>
            <div style="display: flex; flex-direction: column; gap: 4px; padding: 7px 8px">
'''
    for who,t,tm in msgs:
        t=re.sub(r'§(\w+)§',lambda m:f'<span style="color: transparent; {BX}">{m[1]}</span>',t)
        o=who=='o'
        st=('align-self: flex-end; max-width: 88%; background: #005C4B; border-radius: 8px 8px 2px 8px' if o else 'align-self: flex-start; max-width: 96%; background: #1F2C34; border-radius: 8px 8px 8px 2px')
        tick='<span style="color: #53BDEB; font-size: 10.5px; flex-shrink: 0">✓✓</span>' if o else ''
        s+=f'''                <div style="{st}; padding: 4px 9px; display: flex; align-items: flex-end; gap: 6px">
                  <span style="color: #E9EDEF; font-size: 17px; line-height: 1.34">{t}</span>
                  <span style="color: #8696A0; font-size: 10.5px; flex-shrink: 0">{tm}</span>{tick}
                </div>
'''
    return 'wa',s+'            </div>\n          </div>\n'
def white(inner):
    return 'em',f'''          <div style="ANIM; width: 444px; max-height: 232px; box-sizing: border-box; will-change: transform; background: #FFFFFF; border-radius: 12px; overflow: hidden; font-family: 'Helvetica Neue', Arial, sans-serif; border: 1px solid rgba(255,255,255,.14); box-shadow: 0 24px 60px rgba(6,12,22,.6)">
{inner}          </div>
'''
def email(name,date,body):
    body=re.sub(r'§(\w+)§',r'<span style="color: transparent; text-shadow: 0 0 var(--bx, 6px) rgba(32,33,36,.92)">\1</span>',body)
    return white(f'''            <div style="display: flex; align-items: center; gap: 9px; padding: 10px 12px 4px">
              <div style="width: 28px; height: 28px; border-radius: 50%; background: #188038"></div>
              <div style="display: flex; flex-direction: column">
                <span style="font-size: 13.5px; font-weight: 600; color: transparent; text-shadow: 0 0 var(--bx, 6px) rgba(32,33,36,.92)">{name}</span>
                <span style="color: #5F6368; font-size: 11.5px">{date} · to me</span>
              </div>
            </div>
            <div style="padding: 2px 12px 11px"><span style="color: #202124; font-size: 16.5px; line-height: 1.4">{body}</span></div>
''')
def review(q,n,k):
    return white(f'''            <div style="padding: 13px 16px 14px">
              <div style="color: #CAAA5F; font-size: 16px; letter-spacing: 3px">★★★★★</div>
              <div style="margin-top: 6px"><span style="color: #202124; font-size: 16.5px; line-height: 1.4">{q}</span></div>
              <div style="margin-top: 8px; color: #1B2A4A; font-size: 13px; font-weight: 700">{n} <span style="color: #A68840; font-weight: 600">· {k}</span></div>
            </div>
''')
NEW=[
 wa('Nnnnnn Nnnn',[('i','RAZI!!!!','21:00'),('i','I got into HARVARD BUSINESS SCHOOL!! 🥳🥳','21:00'),('o','WHATTTTTTT','21:01'),('i','Can’t thank you enough!','21:01')]),
 email('Nnnnn Nnn','Dec 18, 2026','§Nnnnn§ got into Yale! Yale has been his dream school for so long, so he’s more than happy to be done with college applications. Thank you for the time, effort, and advice you shared with §Nnnnn§ throughout his application journey.'),
 wa('Nnn Nnnnnnn',[('i','IM IN!!!! <img src="/mlp/schools/duke-color.png" alt="Duke" style="height: 30px; width: auto; display: inline-block; vertical-align: middle; margin-left: 8px; background: #FFFFFF; border-radius: 6px; padding: 3px">','19:26'),('o','DUDE','19:26'),('o','calling u in 5','19:26')]),
 review('Reviewed the essay and provided excellent feedback. Core idea of essay was retained and made it more impactful for readers. Best review ever had!','Renjish','Parent'),
 wa('Nnnnnn Nnnnn',[('i','Hi Razi, just received my UNC decision and I got in!!!','17:05'),('o','Dude!!!!','17:06'),('o','Let’s go!!!','17:06'),('i','Yessir!!','17:07')]),
 review('Josh wrote great essay edits and ideas to better help my daughter with her common app. He had a quick turnaround and useful information to better strengthen my essay.','Kerri','Parent'),
 wa('Nnnn Nnnnn',[('i','NYU bound!!!!!! Thank you!!!!','19:33'),('o','§Nnnnn§ so so happy for §Nnnn§','00:57'),('o','And can’t wait to meet you guys when you move her in!!','00:58')]),
 review('The class is very helpful. The tutor is professional and flexible. He guided my son with great patience. Thank you!','Lynn','Parent'),
]
R='right: clamp(8px, calc(50% - 486px), 50px)'; L='left: clamp(8px, calc(50% - 492px), 52px)'
def patch(s):
    if 'HARVARD BUSINESS SCHOOL!! 🥳🥳</span>' in s: return s
    i=s.index('data-fx-band="true"'); st=s.index('<div style="position: absolute; right: clamp(8px',i)
    en=s.index('<div style="position: absolute; inset: 0; background: radial-gradient(ellipse 30%',i)
    b=s[st:en]
    parts=re.split(r'(?=<div style="position: absolute; (?:right|left): clamp\(8px)',b); parts=[p for p in parts if p.strip()]
    assert len(parts)==24,len(parts)
    # which side / width does each slot use? corners alternate 1 R,2 L,3 R,4 L
    sides=['R' if 'right: clamp' in p[:80] else 'L' for p in parts]; print(''.join(sides))
    new=[]
    for k,h in NEW:
        new.append(f'<div style="position: absolute; {R}; top: 36px; z-index: 1; width: {426 if k=="wa" else 444}px; height: 232px; perspective: 1500px; perspective-origin: 50% 50%; transform-style: preserve-3d">\n{h}        </div>\n    \n        ')
    # Play order: new cards first, then the originals in the order they already played (last in the DOM first).
    play=new+parts[::-1]; allp=play[::-1]; out=[]
    N=len(allp); gap=62.5/24; dur=gap*N; assert N%4==0
    for n,p in enumerate(allp):
        p=re.sub(r'(?:right|left): clamp\(8px, calc\(50% - \d+px\), \d+px\)',R if n%2==0 else L,p,count=1)
        p=p.replace('ANIM;','animation: lbcPop 1s linear infinite backwards; animation-delay: 0s;')
        # later in the DOM = plays earlier, so a newer card always rises from behind the one leaving
        d=(N-1-n)*gap-dur*.87
        p,c=re.subn(r'animation: lbcPop [\d.]+s linear infinite backwards; animation-delay: -?[\d.]+s',f'animation: lbcPop {dur:.2f}s linear infinite backwards; animation-delay: {d-dur if d>0 else d:.3f}s',p,count=1); assert c==1
        out.append(p)
    s=s[:st]+''.join(out)+s[en:]
    k=24/N
    def rk(m):
        return re.sub(r'(\d+(?:\.\d+)?)%(?=\s*[,{])',lambda q: q[0] if float(q[1]) in(0,) else f'{round(100-(100-float(q[1]))*k,3):g}%',m[0])
    s,c=re.subn(r'@keyframes lbc(?:Fan(?:TR|TL|BR|BL)|PopM?) \{(?:[^{}]*\{[^{}]*\})+\s*\}',rk,s)
    print('keyframes',c)
    # phones: the desktop fan rules were winning over the single flat lane
    a='[data-site-footer] [style*="lbcPop"] { width: 100% !important; max-height: 232px !important; animation-name: lbcPopM !important; }'
    assert s.count(a)==1
    s=s.replace(a,a+'\n    [data-site-footer] [data-fx-band] > div[style*="clamp"]:nth-child(n) > [style*="lbcPop"] { animation-name: lbcPopM !important; }')
    return s
if __name__=='__main__':
    for f in sys.argv[1:]:
        s=open(f).read(); t=patch(s); open(f,'w').write(t); print(f,len(t)-len(s))
