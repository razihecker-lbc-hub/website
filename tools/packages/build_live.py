import re, json, os, shutil, sys
SRC=os.environ.get('PKG_SRC','/home/claude/canvas/project'); OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/website/packages'
IMGSRC=os.environ.get('PKG_IMG','/home/claude/canvas/up')
IMG={'1e09a3b7ac79b6cf2fde35a4a8e54bda':'shield-stanford.png','3669217d6b327a631dd68595631e624a':'mit.jpg','57aae27a87f7617e12ce02ed5bb91b40':'razi.jpg',
'6a3e769da250f23e0380dc7e7a0da047':'shield-harvard.png','946f9ee477357453b6bf3c7c9105446e':'shield-nyu.png','a4e42cdde1f6af895224871a25a824e4':'princeton.jpg',
'b59ee5723fec1070e9366599e3df7c7c':'yale.jpg','b721e40070666a2c45338226f626f088':'harvard.jpg','c3158655b008d60ac9bda71565dea139':'shield-columbia.svg',
'e644faf734c8279be449c9f195d2e2cf':'shield-princeton.svg','fe72a5a811bc789acf9827fcb198df5a':'texts.jpg',
'0cd23cc6020b0a0052edbacf7789f99e':'ji.jpg','9c81735b92a1e331a990a30dc0034bd0':'gabriel.jpg','767c5ea5595546125fc59bdc2cdc7abd':'zach.jpg',
'3f3178111e86b97ae623e4f45bf68fc9':'shivank.jpg','7bae08c86b9154712441cd3c0771ff81':'johnny.jpg','69bc72c90e82541252e1f43836813067':'katie.jpg',
'39af8192e6e22ca43cfd5734bada39cd':'cornell.png'}
LOCAL={'harvard.jpg':'bridge.jpg','texts.jpg':'texts-light.jpg'}
def parse(fn):
    s=open(os.path.join(SRC,fn)).read()
    x=re.search(r'<x-dc>(.*)</x-dc>',s,re.S).group(1)
    helmet=re.search(r'<helmet>(.*?)</helmet>',x,re.S)
    tpl=x.replace(helmet.group(0),'') if helmet else x
    sm=re.search(r"<script type=\"text/x-dc\" data-dc-script data-props='(.*?)'>(.*?)</script>",s,re.S)
    props=json.loads(sm.group(1)); defaults={k:v.get('default') for k,v in props.items() if not k.startswith('$') and 'default' in v}
    tpl=re.sub(r'<sc-(if|for)\b',lambda m:'<template data-sc="%s"'%m.group(1),tpl)
    tpl=re.sub(r'</sc-(if|for)>','</template>',tpl)
    tpl=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'/packages/img/'+IMG[m.group(1)],tpl)
    tpl=tpl.replace('grid-template-columns: 1fr 1fr 1fr 1fr;','grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));')
    tpl=tpl.replace('grid-template-columns: repeat(3, 1fr);','grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));')
    tpl=tpl.replace('<div style="position: absolute; top: 18px; left: 50%; margin-left: -235px; z-index: 40;">','<div class="popwrap" style="position: absolute; top: 18px; left: 50%; margin-left: -235px; z-index: 40;">')
    tpl=tpl.replace('<div style="position: absolute; right: 0; bottom: calc(100% + 16px); z-index: 30;">','<div class="popwrap" style="position: absolute; right: 0; bottom: calc(100% + 16px); z-index: 30;">')
    js=sm.group(2).replace("Object.assign({ 'form-name': formName, family: q.f || '', page: window.location.href }, fields)",
      "Object.assign({ 'form-name': formName, family: q.f || '', page: window.location.href, subject: (formName === 'package-request' ? 'Package request: ' + (fields.package || '') + (fields.price ? ' (' + fields.price + ')' : '') : 'Founder package inquiry') + (q.f ? ' · ' + q.f + ' family' : '') + (fields.name ? ' · ' + fields.name : '') }, fields)")
    return dict(helmet=helmet.group(1) if helmet else '', tpl=tpl, defaults=defaults, js=js)
MOBILE='''
@media (max-width: 899px){
 .hero3{grid-template-columns:1fr 1fr!important;gap:10px 14px!important}
 .hero3>:nth-child(2){grid-column:1/-1;order:-1}
 .side{display:flex!important;flex-direction:row;justify-content:center;gap:5%}
 .side .pol{width:44%!important;margin-top:10px!important}
}
@media (max-width: 700px){
 .cork{padding:14px 10px 0!important}
 h1{font-size:33px!important}
 .mk{font-size:25px!important}
 h2{font-size:27px!important}
 .cork div[style*="padding: 3"],.cork div[style*="padding: 2"],.cork button[style*="padding: 2"]{padding-left:18px!important;padding-right:18px!important}
 .popwrap{position:fixed!important;left:8px!important;right:8px!important;top:8px!important;bottom:auto!important;margin:0!important;max-height:calc(100vh - 16px);overflow:auto;z-index:100!important}
 .popwrap>div{width:auto!important}
 [style*="font-size: 58px"]{font-size:44px!important}
 [style*="font-size: 52px"]{font-size:40px!important}
 [style*="font-size: 46px"]{font-size:33px!important}
 .pol p{font-size:16px}
 .tipbox{width:240px}
}
'''
FORMS = ('<form name="package-request" data-netlify="true" netlify-honeypot="bot-field" hidden>'
  '<input name="bot-field"><input name="package"><input name="price"><input name="monthly"><input name="name"><input type="email" name="email">'
  '<textarea name="note"></textarea><input name="family"><input name="page"><input name="subject"></form>\n'
  '<form name="founder-inquiry" data-netlify="true" netlify-honeypot="bot-field" hidden>'
  '<input name="bot-field"><input name="name"><input type="email" name="email"><input name="grade"><textarea name="note"></textarea>'
  '<input name="family"><input name="page"><input name="subject"></form>\n')
def build(page, comp, title, out):
    parts={comp:parse(page),'AskRazi':parse('AskRazi.dc.html'),'RequestPackage':parse('RequestPackage.dc.html')}
    used=[n for n in parts if n==comp or ('name="%s"'%n) in parts[comp]['tpl']]
    head=parts[comp]['helmet']
    html=['<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex, nofollow">\n<title>%s</title>\n<link rel="icon" href="/assets/logo-lion-gold.png">\n'%title, head, '<style>'+MOBILE+'</style>\n</head>\n<body>\n<div id="app"></div>\n']
    for n in used: html.append('<template id="tpl-%s">%s</template>\n'%(n,parts[n]['tpl']))
    html.append(FORMS)
    html.append('<script src="/packages/runtime.js"></script>\n<script>\n')
    for n in used:
        html.append('DC.define(%s, %s, function (DCLogic) {\n%s\nreturn Component;\n}, %s);\n'%(json.dumps(n),json.dumps(parts[n]['defaults']),parts[n]['js'],json.dumps('tpl-'+n)))
    html.append('DC.mount(document.getElementById("app"), %s);\n</script>\n</body>\n</html>\n'%json.dumps(comp))
    open(out,'w').write(''.join(html))
os.makedirs(OUT+'/img',exist_ok=True)
for f in set(IMG.values()): shutil.copy(os.path.join(IMGSRC, LOCAL.get(f,f)), OUT+'/img/'+f) if os.path.exists(os.path.join(IMGSRC, LOCAL.get(f,f))) else None
shutil.copy(os.environ.get('PKG_RUNTIME','/home/claude/canvas/live/runtime.js'), OUT+'/runtime.js') if os.path.exists(os.environ.get('PKG_RUNTIME','/home/claude/canvas/live/runtime.js')) else None
PAGES=os.environ.get('PKG_PAGES','applications,guidance').split(',')
if 'applications' in PAGES: build(os.environ.get('PKG_CA','Between.dc.html'),'Applications','League Bound · College Applications',OUT+'/applications.html')
if 'guidance' in PAGES: build(os.environ.get('PKG_CG','GuidanceBetween.dc.html'),'Guidance','League Bound · College Guidance',OUT+'/guidance.html')
print('built', os.listdir(OUT))
