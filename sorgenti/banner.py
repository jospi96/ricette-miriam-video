import sys; sys.argv=['x','salmone']
import cairocffi as ca
from series import *
from rig import *
sf=ca.ImageSurface(ca.FORMAT_ARGB32,2560,1440); c=ca.Context(sf)
c.save(); c.translate(1280,720); c.scale(2.4,2.4); c.translate(-540,-560); burst(c,1.0,'#f2b632','#eda71f',540,560); c.restore()
# area sicura: x 507-2053, y 509-931
c.save(); c.rectangle(0,0,2560,925); c.clip()
c.translate(870,925); c.scale(.8,.8); c.translate(-870,-925)
seby(c,650,1130,.78,.9,look=(.5,0),mood=.9,face=.3,blink=0)
miriam(c,875,1150,.84,.9,look=(.2,0),mood=1,face=.1,apron=True,blink=0)
stella(c,1085,1060,.78,.9,look=(-.5,-.4),tongue=1,mouth_=.3)
c.restore()
c.rectangle(-20,925,2600,540); fs(c,hx('#c8332b'),12)
text(c,'Le ricette di',1620,625,84,(1,.97,.88),ow=18)
text(c,'MIRIAM',1620,775,190,hx('#ffe9b0'),ow=26,font='Lilita One')
text(c,'Miriam cucina, Seby fa danni, Stella giudica',1620,860,38,(1,1,1),ow=12)
sf.write_to_png('q2/b.png')
