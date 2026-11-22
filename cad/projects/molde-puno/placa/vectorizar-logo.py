import cv2, ezdxf, numpy as np, sys
src="/tmp/claude-0/-home-user-claude/b95f446d-6cb4-55d9-a895-7ec7a400d5ea/images/4.jpg"
eps=float(sys.argv[1]); W_IN=3.600
img=cv2.imread(src); h,w=img.shape[:2]
print("size",w,h)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
# foreground = not near-white (covers dark navy and orange)
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
fg=((gray<200)|(hsv[:,:,1]>70)).astype(np.uint8)*255
fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
fg=cv2.GaussianBlur(fg,(3,3),0); _,fg=cv2.threshold(fg,127,255,cv2.THRESH_BINARY)
cnts,hier=cv2.findContours(fg,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
s=W_IN/w
doc=ezdxf.new("R2010"); doc.units=1  # inches
doc.layers.add("LOGO_EMBLEMA",color=7); doc.layers.add("LOGO_TEXTO",color=30)
msp=doc.modelspace(); n=0; pts_total=0
for c in cnts:
    if cv2.contourArea(c)<30: continue
    a=cv2.approxPolyDP(c,eps,True).reshape(-1,2)
    if len(a)<3: continue
    x0=a[:,0].mean()
    layer="LOGO_EMBLEMA" if x0<790 else "LOGO_TEXTO"
    pts=[(float(x)*s,float(h-y)*s) for x,y in a]
    msp.add_lwpolyline(pts,close=True,dxfattribs={"layer":layer}); n+=1; pts_total+=len(pts)
print("polylines",n,"vertices",pts_total)
out=f"logo-sixmen_eps{eps}.dxf"; doc.saveas(out)
import os; print(out,os.path.getsize(out),"bytes")
