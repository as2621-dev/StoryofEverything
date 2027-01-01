"""The barge with two men, one man and no man (barge-2, barge-1, barge-0), small faces for the men, and the man on the line in the clothes of the first man (man-line1)."""
import numpy as np; from PIL import Image, ImageDraw
D="../build_r1/shared/assets/h8/"; im=Image.open(D+"barge.webp").convert("RGBA")
def face(im,cx,cy,k=1.0):
    s=8; w=60; t=im.crop((cx-w//2,cy-w//2,cx+w//2,cy+w//2)).resize((w*s,w*s),Image.LANCZOS); d=ImageDraw.Draw(t); P=lambda x,y:((x*k+w/2)*s,(y*k+w/2)*s); ink=(58,38,30,255)
    for sx in (-1,1):
        x,y=P(6.6*sx,-1); d.ellipse([x-1.7*s,y-2.1*s,x+1.7*s,y+2.1*s],fill=ink)                    # eyes
        d.line([P(3.4*sx,-7.4),P(9.6*sx,-5.4)],fill=(92,62,44,255),width=int(1.7*s))                 # worried brows
    x,y=P(0,9.5); d.ellipse([x-3.4*s,y-2.3*s,x+3.4*s,y+2.3*s],fill=(122,58,46,255))                  # a small open mouth
    d.line([P(0,1.5),P(1.4,4.6),P(-.8,5)],fill=(196,134,100,255),width=int(1.2*s),joint="curve")
    im.paste(t.resize((w,w),Image.LANCZOS),(cx-w//2,cy-w//2))
two=im.copy(); face(two,1895,76,.95); face(two,2068,71,.92); two.save(D+"barge-2.webp",quality=94,method=6)
def erase(a,man):
    H,W=a.shape[:2]; y,x=np.mgrid[0:H,0:W]
    if man==1: m=((x>1780)&(x<1958)&(y<263))|((x>1806)&(x<1926)&(y<np.where(x>1836,325,322.5)))|((x>=1958)&(x<1987)&(y<201))
    else: m=(x>=1987)&(x<2176)&(y<np.where(x<2009,201,273.6-(x-2010)*.0595))
    a[m,3]=0; x0,x1=(1967,1987) if man==1 else (1987,2008); a[191:203,x0:x1]=a[203:215,x0:x1]
one=np.array(two); erase(one,1); Image.fromarray(one).save(D+"barge-1.webp",quality=94,method=6)
no=one.copy(); erase(no,2); Image.fromarray(no).save(D+"barge-0.webp",quality=94,method=6)
# the first man: blue jacket, brown trousers
m=np.array(Image.open(D+"man-line.webp").convert("RGBA")).astype(float); H,W=m.shape[:2]; y,x=np.mgrid[0:H,0:W]; L=m[...,:3].mean(2); sat=m[...,:3].max(2)-m[...,:3].min(2); dark=(L<95)&(sat<42)
hem=(.52+(x/W-.43)*.197)*H; hair=(y<.262*H)&(x<.715*W); jac=dark&~hair&(y<hem+2); tro=dark&~hair&(y>=hem+2)
for q,c in ((jac,(42,62,84)),(tro,(66,51,38))): m[q,:3]=np.clip(np.array(c)*(L[q]/L[q].mean())[:,None],0,255)
Image.fromarray(m.astype("uint8")).save(D+"man-line1.webp",quality=94,method=6)
# the two men in blankets, each alone
b=Image.open(D+"blankets.webp").convert("RGBA"); W,H=b.size
for n,(x0,x1) in {"blanket-1":(0,round(W*.505)),"blanket-2":(round(W*.505),W)}.items(): b.crop((x0,0,x1,H)).save(D+n+".webp",quality=94,method=6)
# the running child with one string hand: the upper body of kid-run-a on the legs of kid-run-b
a=np.array(Image.open(D+"kid-run-a.webp").convert("RGBA")).astype(int); b=np.array(Image.open(D+"kid-run-b.webp").convert("RGBA")).astype(int)
def parts(q):
    H,W=q.shape[:2]; y,x=np.mgrid[0:H,0:W]; blue=(q[...,2]>q[...,0]+12)&(q[...,3]>128)&(y>.45*H)&(y<.74*H); return blue,y,x
ba,ya,xa=parts(a); bb,yb,xb=parts(b)
Ha,Wa=a.shape[:2]; Hb,Wb=b.shape[:2]; ta=a.copy(); ta[~((ya<.565*Ha)&~ba),3]=0; lb=b.copy(); lb[~((yb>.50*Hb)&(bb|(yb>.60*Hb))),3]=0
c=Image.new("RGBA",(Wb+40,Hb),(0,0,0,0)); L=Image.fromarray(lb.astype("uint8")); T=Image.fromarray(ta.astype("uint8"))
sh=np.array(L); sh[int(.60*Hb):,:,3]=0
for dy in (-24,-16,-8): c.alpha_composite(Image.fromarray(np.roll(sh,dy,0)),(20,0))
c.alpha_composite(L,(20,0)); c.alpha_composite(T,(20-9,23)); c.save(D+"kid-run-c.webp",quality=94,method=6); print("kid c",c.size)
