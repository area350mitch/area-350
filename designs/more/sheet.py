from PIL import Image,ImageDraw,ImageFont
import sys,subprocess
B='/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-ExtraBold.ttf'
def sheet(files,names,subs,pre,col,out,w,h,n=2):
    H=h+104;rows=-(-len(files)//n);im=Image.new('RGB',(w*n+20*(n+1),H*rows+20),(9,10,15));d=ImageDraw.Draw(im)
    for i,f in enumerate(files):
        x=20+(i%n)*(w+20);y=20+(i//n)*H;im.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(x,y));d.text((x+4,y+h+10),f'{pre}{i+1}',font=ImageFont.truetype(B,58),fill=col[i%2]);b=100+14*(len(pre)-1);d.text((x+b,y+h+8),names[i],font=ImageFont.truetype(B,38),fill=(240,240,248));d.text((x+b,y+h+52),subs[i],font=ImageFont.truetype(B,26),fill=(165,168,185))
    im.save(out,quality=90);im.resize((930,int(im.height*930/im.width))).save('/tmp/v.jpg')
if __name__=='__main__':
    sheet([f'c{k}.png' for k in range(1,7)],['Stalker','Weaver','Brute','Floater','Hunter','Crawler'],['Fast, bent legs, tail','Four arms, no face','Huge, crystal back','Hangs in the air','Armor and light spear','Six legs, blades'],'A',[(120,255,170),(140,200,255)],'Aliens A1 to A6.jpg',640,900)
    sheet([f'c{k}.png' for k in range(7,13)],['Officer','Heavy','Night Ops','Alien Containment','Exosuit','The Agent'],['Helmet, vest, rifle','Big armor and shield','Green night vision','Sealed suit, capture cannon','Robot legs, big gun','Black coat, red light'],'O',[(255,110,110),(120,170,255)],'SWAT team O1 to O6.jpg',640,900)
