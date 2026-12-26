import sys; sys.argv=['x','salmone']
import cairocffi as ca, math
from series import *
from rig import *
import props3
S=2048
sf=ca.ImageSurface(ca.FORMAT_ARGB32,S,S); c=ca.Context(sf); c.scale(S/1080,S/1080)
burst(c,1.0,'#f2b632','#eda71f',540,560)
c.save(); c.arc(540,540,500,0,7); c.clip()
seby(c,235,1120,.98,.9,look=(.45,0),mood=.9,face=.3,blink=0)
stella(c,868,1075,1.12,.9,look=(-.4,-.5),tongue=1,mouth_=.3)
miriam(c,545,1235,1.3,.9,look=(0,-.05),mood=1,m=0,face=0,apron=True,blink=0)
c.move_to(-20,760); c.curve_to(300,700,780,700,1100,760); c.line_to(1100,1100); c.line_to(-20,1100); c.close_path(); fs(c,hx('#c8332b'),14)
text(c,'Le ricette di',540,808,66,(1,.95,.82),ow=0)
text(c,'MIRIAM',540,925,138,hx('#ffe9b0'),ow=18,font='Lilita One')
c.restore()
c.arc(540,540,510,0,7); c.set_source_rgb(*INK); c.set_line_width(52); c.stroke()
c.arc(540,540,510,0,7); c.set_source_rgb(*hx('#c8332b')); c.set_line_width(34); c.stroke()
sf.write_to_png('q2/logo_raw.png')
