import re, sys
src, dst, title = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src).read()
s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, s, count=1)
s = s.replace('family=Permanent+Marker&amp;', '')
s = s.replace('body{margin:0;background:#B98A5E}', 'body{margin:0;background:#FFFFFF}')
s = re.sub(r'\.cork\{[^}]*\}', '.cork{background-color:#FFFFFF;background-image:repeating-linear-gradient(to bottom,transparent 0,transparent 35px,#EDF1F6 35px,#EDF1F6 36px)}', s)
s = re.sub(r'\.pin\{[^}]*\}', '.pin{position:absolute;top:-11px;left:50%;margin-left:-42px;width:84px;height:22px;border-radius:0;background:rgba(240,222,150,0.9)!important;box-shadow:none}', s)
s = re.sub(r"\.mk\{[^}]*\}", ".mk{font-family:'Source Serif 4',Georgia,serif;font-weight:700;color:#1B2A4A;font-size:34px!important;text-shadow:none}", s)
s = s.replace(' border: 16px solid #8A5A34; box-sizing: border-box;', '')
s = s.replace('top: -6px;', 'top: -11px;')
s = s.replace('rgba(40,20,5,', 'rgba(27,42,74,')
s = re.sub(r"<p style=\"margin: ([^;]*); font-family: 'Permanent Marker', cursive; font-size: 28px; color: #FFFFFF; text-shadow: 0 2px 3px rgba\(0,0,0,0.35\);\">(.*?)</p>",
           lambda m: '<h2 style="margin: ' + m.group(1) + '; font-family: \'Source Serif 4\', Georgia, serif; font-size: 36px; font-weight: 700;">' + m.group(2) + '</h2>', s)
s = re.sub(r"font-family: 'Permanent Marker', cursive; font-size: \d+px; line-height: 1;", "font-family: 'Source Serif 4', Georgia, serif; font-size: 52px; font-weight: 700; line-height: 1;", s)
s = s.replace("pin: '#F2C230', bg: '#FFFDF5'", "pin: '#F2C230', bg: '#FFF3B8'").replace("pin: '#D94848', bg: '#FCE38A'", "pin: '#D94848', bg: '#FBDDE4'").replace("pin: '#2F7DD9', bg: '#FFFDF5'", "pin: '#2F7DD9', bg: '#DCEEFA'")
s = s.replace("style: 'padding: 12px 22px; border: none; background: ' + (g === s.grade ? '#FCE38A' : '#FFFFFF') + '; color: #1B2A4A; font-size: 16px; font-weight: ' + (g === s.grade ? 800 : 600) + '; box-shadow: 0 4px 8px rgba(27,42,74,0.28);",
              "style: 'padding: 12px 22px; border: 1.5px solid ' + (g === s.grade ? '#1B2A4A' : 'rgba(27,42,74,0.2)') + '; background: ' + (g === s.grade ? '#FCE38A' : '#FFFFFF') + '; color: #1B2A4A; font-size: 16px; font-weight: ' + (g === s.grade ? 800 : 600) + ';")
left = [m for m in re.findall(r'Permanent Marker[^;]*;', s)]
if left: print('WARN leftover marker:', len(left))
open(dst, 'w').write(s)
