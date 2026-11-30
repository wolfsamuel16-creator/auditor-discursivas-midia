import sys,base64,pathlib,re
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2])
h=src.read_text(encoding='utf-8')
h=re.sub(r'IMG:(\w+)',lambda m:'data:image/jpeg;base64,'+base64.b64encode((src.parent/'img'/(m.group(1)+'.jpg')).read_bytes()).decode(),h)
out.write_text(h,encoding='utf-8')
