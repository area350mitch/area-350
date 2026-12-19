import sys
from PIL import Image
l=sys.argv[1:];im=Image.new('RGB',(390*len(l),780))
for i,n in enumerate(l):im.paste(Image.open(f'n_{n}.png').convert('RGB').resize((390,780)),(390*i,0))
im.save('/tmp/hs.png')
