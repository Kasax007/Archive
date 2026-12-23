import re,json,sys
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); ox,oz=P['ox'],P['oz']
for l in open(b+f'out/{sys.argv[1]}-s.log',errors='replace'):
    m=re.search(r'(\d\d:\d\d:\d\d).*?: (?:System chat: )?(.+?) has the following entity data: \[(-?[\d.E]+)d, (-?[\d.E]+)d, (-?[\d.E]+)d\]',l)
    if m: print(m[1],m[2],round(float(m[3])-ox,1),round(float(m[4]),2),round(float(m[5])-oz,1))
    elif 'DONE' in l or 'Sprint completed' in l: print(re.sub(r'-?\d{4,}','N',l.strip())[:170])
