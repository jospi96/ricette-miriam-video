from rig import *
s=C.ImageSurface(C.FORMAT_RGB24,2000,1100); c=C.Context(s); c.set_source_rgb(.95,.9,.8); c.paint()
miriam(c,300,1050,1.1,t=1,m=.6,L=(-150,-300),R=(230,-560),point=1); seby(c,760,1050,1.1,t=1,look=(-.6,0),m=.5,L=(-170,-420),R=(150,-420))
seby(c,1160,1050,1.1,t=1,apron=True,flour=1,mood=-.6,brows=(.5,-.3),wide=1.2); stella(c,1500,1050,1.1,t=1,wide=1.15); stella(c,1820,1050,1.0,t=1,flour=0,sugar=1,look=(.7,0),paw=(20,-370,1))
s.write_to_png('t1.png')
