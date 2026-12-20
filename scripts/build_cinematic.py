from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import math,random
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'assets'
D='/usr/share/fonts/truetype/artifacts'
BEBAS=f'{D}/bebas-neue/BebasNeue_400Regular.ttf'
SERIF=f'{D}/cormorant-garamond/CormorantGaramond_700Bold.ttf'
SERIFIT=f'{D}/cormorant-garamond/CormorantGaramond_400Regular_Italic.ttf'
SANS=f'{D}/inter/Inter_400Regular.ttf'
SANSB=f'{D}/inter/Inter_600SemiBold.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
CREAM=(231,221,193); GOLD=(171,174,121); DARK=(16,20,15)
def f(p,s):
 try:return ImageFont.truetype(p,s)
 except:return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def mix(a,b,t):return tuple(round(x+(y-x)*max(0,min(1,t))) for x,y in zip(a,b))
def text(d,xy,s,z,fill=CREAM,ft=SANS,anchor=None):d.text(xy,s,font=f(ft,z),fill=fill,anchor=anchor)
def fit_photo(w,h,center=(.45,.5)):return ImageOps.fit(Image.open(A/'media/overgrown-street.png').convert('RGB'),(w,h),centering=center)
def texture(w,h):
 # editorial paper/dark charcoal grain, not a grid
 rng=random.Random(22); im=Image.new('RGB',(w,h))
 colors=[]
 for y in range(h):
  for x in range(w):
   v=math.exp(-((x-w*.5)/(w*.7))**2-((y-h*.35)/(h*.85))**2)
   q=rng.randrange(-2,3);colors.append((int(12+10*v+q),int(17+11*v+q),int(13+8*v+q)))
 im.putdata(colors)
 return im
def base_bg(w,h,mobile):
 photo=fit_photo(w,h,(.43,.5))
 back=Image.new('RGB',(w,h),DARK); mask=Image.new('L',(w,h)); data=[]
 for y in range(h):
  for x in range(w):
   if mobile: v=min(1,max(0,(y-h*.32)/(h*.36)))
   else:v=min(1,max(0,(x-w*.42)/(w*.33)))
   v=v*v*(3-2*v); data.append(round(255*(.72+.25*v) if mobile and y>h*.53 else 255*(.46+.51*v)))
 mask.putdata(data)
 return Image.composite(back,photo,mask)
def ascii_photo(image,span,cell=(5,8)):
 x,y,w,h=span;dx,dy=cell
 sample=image.resize((w//dx,h//dy),Image.Resampling.BOX)
 glyph=' .,:;irs+ox%#@'
 out=[]
 for j in range(sample.height):
  for i in range(sample.width):
   r,g,b=sample.getpixel((i,j)); lum=(r*.299+g*.587+b*.114)/255
   v=lum**.65
   if v<.06:continue
   ch=glyph[min(len(glyph)-1,max(1,int(v*(len(glyph)-1))))]
   col=mix((44,54,35),(r,g,b),.86); col=mix(col,(235,227,185),.17+.10*v)
   # fade at right edge and bottom of optical overlay
   fade=min(1,(1-i/sample.width)*4)
   col=mix(DARK,col,fade)
   out.append((x+i*dx,y+j*dy,ch,col))
 return out
def drawcells(d,cells,scan=None,ft=None):
 if ft is None:ft=f(MONO,8)
 for x,y,c,col in cells:
  if scan is not None:
   v=math.exp(-((y-scan)/14)**2)
   col=mix(col,(223,242,164),v*.83)
  d.text((x,y),c,font=ft,fill=col,anchor='lt')
def tattoo_draw(im,xy,wh,color=CREAM,opacity=.84):
 # Render the ORIGINAL supplied ink design into the layout as a mask.
 src=Image.open(A/'media/tattoo-reference.webp').convert('L')
 mask=ImageOps.invert(src).resize(wh,Image.Resampling.LANCZOS).point(lambda x:int(x*opacity))
 im.paste(Image.new('RGB',wh,color),xy,mask)
def frame_lines(d,w,h):
 d.line((22,22,w-22,22),fill=(117,125,81),width=1)
 d.line((22,h-22,w-22,h-22),fill=(117,125,81),width=1)
 for x in (22,w-22):
  for y in (22,h-22):
   d.line((x,y,x+(16 if x==22 else -16),y),fill=(193,189,142),width=2);d.line((x,y,x,y+(16 if y==22 else -16)),fill=(193,189,142),width=2)
def hero(lang,mobile=False):
 en=lang=='en';w,h=(720,830) if mobile else (1440,540)
 im=base_bg(w,h,mobile)
 # original photograph converted to colored ASCII, retaining its depth underneath
 if mobile:
  span=(0,0,720,340);source=fit_photo(720,340,(.46,.45));cell=(5,7)
 else:
  span=(0,0,800,540);source=fit_photo(800,540,(.40,.5));cell=(5,8)
 cells=ascii_photo(source,span,cell)
 d=ImageDraw.Draw(im);drawcells(d,cells,ft=f(MONO,8))
 # reserve clean reading area; botanical ink on dark, no box or grid
 if mobile:
  tattoo_draw(im,(450,370),(225,380),(202,201,155),.73)
  d=ImageDraw.Draw(im);frame_lines(d,w,h)
  text(d,(40,355),'@TRUEMELLOO',16,GOLD,MONO)
  text(d,(35,387),'MELLO DEV',104,CREAM,BEBAS)
  d.line((40,502,408,502),fill=(154,163,106))
  text(d,(40,527),'CREATIVE DEVELOPER',24,CREAM,SANSB)
  text(d,(40,560),'VISUAL DESIGNER',24,CREAM,SANSB)
  text(d,(40,633),'Creativity grows' if en else 'A criatividade',30,CREAM,SERIFIT)
  text(d,(40,667),'beyond the ruins.' if en else 'floresce entre ruínas.',30,CREAM,SERIFIT)
  text(d,(40,778),'ART  /  CODE  /  DESIGN',14,GOLD,MONO)
 else:
  tattoo_draw(im,(1247,226),(152,258),(200,202,150),.80)
  d=ImageDraw.Draw(im);frame_lines(d,w,h)
  text(d,(779,56),'@TRUEMELLOO',17,GOLD,MONO)
  # elegant title with a subtle letterpress shadow, not another generic terminal
  text(d,(775,102),'MELLO DEV',139,(7,10,7),BEBAS)
  text(d,(772,99),'MELLO DEV',139,CREAM,BEBAS)
  d.line((782,248,1394,248),fill=(130,139,91))
  text(d,(782,271),'CREATIVE DEVELOPER',27,CREAM,SANSB)
  text(d,(782,307),'VISUAL DESIGNER',27,CREAM,SANSB)
  text(d,(782,372),'Creativity grows' if en else 'A criatividade floresce',32,CREAM,SERIFIT)
  text(d,(782,407),'beyond the ruins.' if en else 'entre as ruínas.',32,CREAM,SERIFIT)
  text(d,(782,480),'ART  /  CODE  /  DESIGN',15,GOLD,MONO)
 name='hero-'+lang+('-mobile' if mobile else '')
 im.save(A/(name+'-static.png'),optimize=True)
 # Scan light crosses the ASCII field while underlying image and typography remain stable.
 frames=[]
 for n in range(34):
  t=n/33;scan=-28+(span[3]+56)*t
  fr=im.copy();dr=ImageDraw.Draw(fr)
  if 0<scan<span[3]:
   # localized translucent beam, not a solid horizontal stripe
   y0=max(0,int(scan)-20);y1=min(h,int(scan)+21)
   # render gradient per row with fading horizontal edges
   strip=fr.crop((22,y0,min(span[2],w-22),y1))
   alpha=Image.new('L',strip.size); ap=[]
   for yy in range(strip.height):
    a=math.exp(-((yy+y0-scan)/5.7)**2)*.45
    for xx in range(strip.width):ap.append(int(255*a*min(1,(strip.width-xx)/80,xx/35)))
   alpha.putdata(ap);light=Image.new('RGB',strip.size,(181,216,137));fr.paste(light,(22,y0),alpha)
   dr=ImageDraw.Draw(fr);drawcells(dr,[c for c in cells if abs(c[1]-scan)<29],scan=scan,ft=f(MONO,8))
  # tiny natural motes on the image, luminous rather than a grid
  rng=random.Random(38)
  for j in range(18):
   x=rng.randint(30,span[2]-25);y=rng.randint(30,span[3]-25);phase=2*math.pi*t+j*.73
   opacity=.5+.5*math.sin(phase);r=1.1+opacity*.8
   if opacity>.35:dr.ellipse((x+4*math.sin(phase)-r,y+3*math.cos(phase)-r,x+4*math.sin(phase)+r,y+3*math.cos(phase)+r),fill=mix((65,78,43),(207,220,160),opacity))
  frames.append(fr)
 pal=frames[17].quantize(colors=256,method=Image.Quantize.MEDIANCUT)
 q=[fr.quantize(palette=pal,dither=Image.Dither.NONE) for fr in frames]
 q[0].save(A/(name+'.gif'),save_all=True,append_images=q[1:],duration=110,loop=0,optimize=True,disposal=1)
def card(key,title,sub,detail,color,idx):
 w,h=850,260
 im=texture(w,h);d=ImageDraw.Draw(im)
 # add subtle photographic foliage in logo area (created scene, not stock art)
 pic=fit_photo(300,h,(.13+idx*.13,.6)); black=Image.new('RGB',pic.size,(13,20,14)); pic=Image.blend(pic,black,.72)
 im.paste(pic,(0,0));d=ImageDraw.Draw(im)
 d.rectangle((9,9,w-10,h-10),outline=(94,108,73),width=1);d.line((300,29,300,h-29),fill=(92,106,72),width=1)
 # branded mark in a dark photo-backed display; original geometry and colors preserved
 logo=Image.open(A/'logos'/f'{key}.webp').convert('RGBA');bounds=logo.getchannel('A').getbbox()
 if bounds:logo=logo.crop(bounds)
 logo.thumbnail((228,205),Image.Resampling.LANCZOS)
 im.paste(logo,(150-logo.width//2,130-logo.height//2),logo);d=ImageDraw.Draw(im)
 text(d,(326,37),sub,15,color,MONO)
 text(d,(322,71),title,64,CREAM,SERIF)
 d.line((326,162,820,162),fill=(113,124,82))
 text(d,(326,186),detail,19,(193,205,162),SANSB)
 # fine framing corners, and scan movement outside original mark
 for x in (23,276):
  for y in (23,h-23):
   d.line((x,y,x+(13 if x==23 else -13),y),fill=(180,185,131),width=2);d.line((x,y,x,y+(13 if y==23 else -13)),fill=(180,185,131),width=2)
 im.save(A/'project'/f'{key}-static.png',optimize=True)
 frames=[]
 total=2*(253+214)
 for n in range(30):
  fr=im.copy();dr=ImageDraw.Draw(fr)
  for k in range(12):
   p=((n/30-k*.0075)%1)*total
   if p<253:x,y=23+p,23
   elif p<467:x,y=276,23+p-253
   elif p<720:x,y=276-(p-467),237
   else:x,y=23,237-(p-720)
   r=2.8*(1-k/13);c=mix((81,103,57),(249,239,177),1-k/12)
   dr.ellipse((x-r,y-r,x+r,y+r),fill=c)
  for j in range(42):
   xx=326+((n/30*494+j)%494);v=math.sin(j/42*math.pi)
   dr.line((xx,162,xx,163),fill=mix((113,124,82),color,v))
  frames.append(fr)
 pal=frames[0].quantize(colors=256)
 q=[fr.quantize(palette=pal,dither=Image.Dither.NONE) for fr in frames]
 q[0].save(A/'project'/f'{key}.gif',save_all=True,append_images=q[1:],duration=110,loop=0,optimize=True,disposal=1)
if __name__=='__main__':
 for lang in ('pt','en'):
  for m in (False,True):hero(lang,m)
 for i,(k,t,s,p,c) in enumerate([
  ('tux','TUX HERO','RHYTHM GAME','IBM BOB 2026  /  AWARD',(190,157,220)),
  ('tarot','Tarot Atlas','INTERACTIVE STUDY','78 CARDS  /  3D VIEWER',(217,185,128)),
  ('picolovers','Picolovers','BRAND & WEB EXPERIENCE','IDENTITY  /  INTERACTIVE CATALOG',(236,161,195)),
  ('ponto','Ponto Gamer','ACADEMIC WEB PROJECT','HTML  /  CSS',(159,192,207))]):card(k,t,s,p,c,i)
