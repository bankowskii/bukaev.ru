import re, urllib.request, urllib.parse, pathlib, html
base='https://bukaev.ru/about-us/'
req=urllib.request.Request(base,headers={'User-Agent':'Mozilla/5.0'})
src=html.unescape(urllib.request.urlopen(req,timeout=40).read().decode('utf-8','replace'))
names={'p9xsyrytrmn1gso60q0w4n3vyddl37mb':'license-front.jpg','h0tqtego7tv04wr8qt1u90kss29sfac9':'license-appendix.jpg','s4ry5brwv184ea7c81vgis44g3prib7r':'license-back.webp'}
out=pathlib.Path('assets');out.mkdir(exist_ok=True)
for stem,name in names.items():
    matches=re.findall(r'[^\s"\'<>]*'+stem+r'[^\s"\'<>]*\.(?:jpg|jpeg|webp|png)',src,re.I)
    if not matches: raise RuntimeError('Missing source asset '+stem)
    url=urllib.parse.urljoin(base,sorted(matches,key=lambda s:('resize_cache' in s,len(s)))[0])
    data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Referer':base}),timeout=40).read()
    (out/name).write_bytes(data)
    print(name,len(data),url)
