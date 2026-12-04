"""mk-koreisha: 高齢運転者標識 (道路交通法施行規則 別記様式第五の二の二) digambar geometris mengikuti figur resmi e-Gov:
4 lobus tetes simetris titik (エ黄緑・オ橙・カ緑・キ黄), pemisah putih, tepi 水色 + 黒. Jalankan: python3 mk_koreisha.py svg/mk-koreisha.svg"""
import math,sys
def drop(cx,cy,r,tx,ty):
    d=math.hypot(tx-cx,ty-cy); a=math.atan2(ty-cy,tx-cx); b=math.acos(r/d)
    p1=(cx+r*math.cos(a+b),cy+r*math.sin(a+b)); p2=(cx+r*math.cos(a-b),cy+r*math.sin(a-b))
    return f"M{tx:.2f},{ty:.2f}L{p1[0]:.2f},{p1[1]:.2f}A{r},{r} 0 1 1 {p2[0]:.2f},{p2[1]:.2f}Z"
C=50
def sym(cx,cy,r,tx,ty): return (2*C-cx,2*C-cy,r,2*C-tx,2*C-ty)
E_=(60,27,16.5,50.5,49.5); O=(24.5,44,13,48.5,51)
lobes=[('e',E_,'#9FC93C'),('o',O,'#F39800'),('ka',sym(*O),'#009944'),('ki',sym(*E_),'#FFD400')]
paths=[(k,drop(*g),c) for k,g,c in lobes]
def layer(sw,col): return ''.join(f'<path d="{p}" fill="{col}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>' for _,p,_ in paths)
body=layer(13,'#1A1A1A')+layer(8.5,'#7FCDF2')+layer(3.2,'#FFFFFF')+''.join(f'<path d="{p}" fill="{c}"/>' for _,p,c in paths)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 104 104" width="100%">{body}</svg>'
open(sys.argv[1],'w').write(svg)
