# P() 문단에서 너무 긴 줄 찾기: python3 longlines.py build_x.py [기준 글자수]
import sys,re,ast
src=open(sys.argv[1],encoding='utf-8').read(); lim=int(sys.argv[2]) if len(sys.argv)>2 else 36
for m in re.finditer(r"^b\+=P\((.*)\)\s*$",src,flags=re.M):
    try: args=ast.literal_eval('('+m.group(1)+',)')
    except Exception as e: print('PARSE?',m.group(1)[:60]); continue
    for a in args:
        t=re.sub(r'\*\*|==|`|\[\[|\]\]','',a)
        if len(t)>lim and not a.startswith('**==') and not a.startswith('"**') and '|http' not in a and not a.startswith('#'):
            print(len(t),a[:90])
