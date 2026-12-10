import math
import threading
import time
import colorsys
import cv2
import mediapipe as mp
import numpy as np
import pygame

pygame.init()
W,H=1100,740
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption('Orbis | Gesture Particle Simulator')
clock=pygame.time.Clock()
font=pygame.font.SysFont('Arial',17)
title=pygame.font.SysFont('Georgia',42)
colors=[(236,236,242),(96,200,255),(96,240,172),(255,201,92),(255,112,172),(172,134,255),(255,69,69),(54,228,223)]
N=3000
i=np.arange(N); y=1-2*(i+.5)/N; r=np.sqrt(1-y*y); t=i*2.399963
x,z=r*np.cos(t),r*np.sin(t)
sphere=np.column_stack((x,y,z))
rng=np.random.default_rng(42)
# Two tubular strands and dotted molecular bridges.
a=np.linspace(0,5*np.pi,1100); strand=np.repeat([0,1],1100)
theta=np.tile(a,2)+strand*np.pi
height=np.tile(np.linspace(-1.35,1.35,1100),2)
dna_strands=np.column_stack((.58*np.cos(theta),height,.58*np.sin(theta)))+rng.normal(0,.025,(2200,3))
bt=np.repeat(np.linspace(0,5*np.pi,40),20); f=np.tile(np.linspace(-1,1,20),40)
bridges=np.column_stack((.58*f*np.cos(bt),bt/(5*np.pi)*2.7-1.35,.58*f*np.sin(bt)))
dna=np.vstack((dna_strands,bridges)); geometry=sphere.copy(); shape='Sphere'
strand_colors=[(96,200,255),(172,134,255)]; active_strand=0; dual=np.array(strand_colors,dtype=float)
offset=np.zeros((N,2)); velocity=np.zeros_like(offset)
center=np.array([W/2, (H-105)/2]); radius=165.; target_radius=165.
angle=0.; spin=.25; charge=0.; pinching=False; burst=0.; two_base=None
mode='Manual'; selected=colors[5]; current=np.array(selected,dtype=float)
fingers=5; candidate=5; stable=0; background=False; editing=False; hextext='AC86FF'; message=''
buttons=[pygame.Rect(24+j*110,H-92,102,30) for j in range(3)]
swatches=[pygame.Rect(24+j*39,H-48,29,29) for j in range(8)]
hexbox=pygame.Rect(355,H-48,135,29)
picker=False
shape_buttons=[pygame.Rect(850+j*110,65,100,30) for j in range(2)]
strand_buttons=[pygame.Rect(850+j*110,102,100,28) for j in range(2)]
svbox=pygame.Rect(710, H-345, 340, 170)
huebox=pygame.Rect(710,H-160,340,20)
hue,sat,val=colorsys.rgb_to_hsv(*(v/255 for v in selected))
def gradient(h):
    rgb=np.array(colorsys.hsv_to_rgb(h,1,1))
    ss=np.linspace(0,1,svbox.width)[:,None,None]
    vv=np.linspace(1,0,svbox.height)[None,:,None]
    return pygame.surfarray.make_surface(((1-ss+ss*rgb)*vv*255).astype(np.uint8))
svsurf=gradient(hue)
huesurf=pygame.Surface(huebox.size)
for k in range(huebox.width):
    pygame.draw.line(huesurf,tuple(int(v*255) for v in colorsys.hsv_to_rgb(k/(huebox.width-1),1,1)),(k,0),(k,huebox.height))
drag=None
cap=cv2.VideoCapture(0,cv2.CAP_DSHOW)
if not cap.isOpened():
    pygame.quit(); raise SystemExit('Camera could not be opened')
cap.set(cv2.CAP_PROP_FRAME_WIDTH,640); cap.set(cv2.CAP_PROP_FRAME_HEIGHT,480)

def label(text,pos,color=(190,190,205),f=font):
    screen.blit(f.render(text,True,color),pos)

def distance(a,b,w,h):
    return math.hypot((a.x-b.x)*w,(a.y-b.y)*h)

def count(lm,w,h):
    d=lambda a,b: distance(lm[a],lm[b],w,h)
    n=sum(d(t,0)>1.08*d(j,0) for t,j in [(8,6),(12,10),(16,14),(20,18)])
    return n+int(d(4,5)/max(d(0,9),1)>.72 and d(4,17)>d(3,17))

latest=None
stop=threading.Event()
worker_error=None
def camera_worker():
    global latest,worker_error
    try:
        with mp.solutions.hands.Hands(max_num_hands=2,model_complexity=0,min_detection_confidence=.6,min_tracking_confidence=.5) as hands:
            while not stop.is_set():
                ok,frame=cap.read()
                if not ok:
                    worker_error='Camera frame unavailable'; break
                rgb=cv2.cvtColor(cv2.flip(frame,1),cv2.COLOR_BGR2RGB)
                small=cv2.resize(rgb,(320,240))
                detected=hands.process(small).multi_hand_landmarks or []
                latest=(rgb,detected,time.monotonic())
                stop.wait(.025)
    except Exception as e:
        worker_error=str(e)
    finally:
        cap.release()
worker=threading.Thread(target=camera_worker,daemon=True)
worker.start()
last_sample=None
try:
        running=True
        while running:
            dt=min(clock.tick(60)/1000,.05)
            for e in pygame.event.get():
                if e.type==pygame.QUIT: running=False
                if e.type==pygame.MOUSEBUTTONDOWN and e.button==1:
                    editing=False
                    for j,b in enumerate(shape_buttons):
                        if b.collidepoint(e.pos):
                            shape=['Sphere','DNA'][j]; picker=False
                            if shape=='DNA':
                                selected=strand_colors[active_strand]; hue,sat,val=colorsys.rgb_to_hsv(*(v/255 for v in selected)); svsurf=gradient(hue)
                    if shape=='DNA':
                        for j,b in enumerate(strand_buttons):
                            if b.collidepoint(e.pos):
                                active_strand=j; selected=strand_colors[j]; mode='Manual'
                                hue,sat,val=colorsys.rgb_to_hsv(*(v/255 for v in selected)); svsurf=gradient(hue)
                    if hexbox.collidepoint(e.pos): picker=not picker
                    elif picker and svbox.collidepoint(e.pos):
                        drag='sv'; sat=(e.pos[0]-svbox.x)/(svbox.width-1); val=1-(e.pos[1]-svbox.y)/(svbox.height-1); selected=tuple(int(v*255) for v in colorsys.hsv_to_rgb(hue,sat,val)); mode='Manual'
                    elif picker and huebox.collidepoint(e.pos):
                        drag='hue'; hue=(e.pos[0]-huebox.x)/(huebox.width-1); svsurf=gradient(hue); selected=tuple(int(v*255) for v in colorsys.hsv_to_rgb(hue,sat,val)); mode='Manual'
                    elif picker: picker=False
                    for j,b in enumerate(buttons):
                        if b.collidepoint(e.pos): mode=['Manual','Gesture','Rainbow'][j]
                    for j,b in enumerate(swatches):
                        if b.collidepoint(e.pos):
                            selected=colors[j]; mode='Manual'; hextext='%02X%02X%02X'%selected
                            hue,sat,val=colorsys.rgb_to_hsv(*(v/255 for v in selected)); svsurf=gradient(hue)
                if e.type==pygame.MOUSEBUTTONUP and e.button==1: drag=None
                if e.type==pygame.KEYDOWN:
                    if e.key==pygame.K_ESCAPE: running=False
                    elif editing:
                        if e.key==pygame.K_RETURN:
                            try:
                                if len(hextext)!=6: raise ValueError()
                                selected=tuple(int(hextext[j:j+2],16) for j in (0,2,4)); mode='Manual'; editing=False; message=''
                            except ValueError: message='Enter six HEX digits'
                        elif e.key==pygame.K_BACKSPACE: hextext=hextext[:-1]
                        elif e.unicode.upper() in '0123456789ABCDEF' and e.unicode and len(hextext)<6: hextext+=e.unicode.upper()
                    elif e.key==pygame.K_b: background=not background
                    elif e.key==pygame.K_r:
                        center[:]=[W/2,(H-105)/2]; radius=target_radius=165.; offset.fill(0); velocity.fill(0); burst=charge=0.; pinching=False; two_base=None
            if not running: break
            if picker and drag:
                mx,my=pygame.mouse.get_pos()
                if drag=='hue':
                    hue=float(np.clip((mx-huebox.x)/(huebox.width-1),0,1)); svsurf=gradient(hue)
                else:
                    sat=float(np.clip((mx-svbox.x)/(svbox.width-1),0,1)); val=float(np.clip(1-(my-svbox.y)/(svbox.height-1),0,1))
                selected=tuple(int(v*255) for v in colorsys.hsv_to_rgb(hue,sat,val)); mode='Manual'
            sample=latest
            fresh=sample is not last_sample
            last_sample=sample
            rgb=None; detected=[]; w,h=640,480
            if sample is not None:
                rgb,detected,stamp=sample; h,w=rgb.shape[:2]
                if time.monotonic()-stamp>1: detected=[]
            target=np.array([W/2,(H-105)/2]); status='Show your hand'; new_pinch=False
            if len(detected)==1:
                two_base=None; lm=detected[0].landmark
                target=np.array([lm[9].x*W,lm[9].y*(H-105)])
                ratio=distance(lm[4],lm[8],w,h)/max(distance(lm[0],lm[9],w,h),1)
                new_pinch=ratio<(.42 if pinching else .28)
                if not new_pinch and fresh:
                    n=count(lm,w,h)
                    if n==candidate: stable+=1
                    else: candidate=n; stable=1
                    if stable>=5: fingers=n
                status='One hand | Move and rotate'
            elif len(detected)==2:
                a,b=[q.landmark[9] for q in detected]
                d=max(math.hypot((a.x-b.x)*W,(a.y-b.y)*(H-105)),40)
                if two_base is None: two_base=(d,target_radius)
                target_radius=np.clip(two_base[1]*d/two_base[0],55,320)
                target=np.array([(a.x+b.x)*W/2,(a.y+b.y)*(H-105)/2]); status='Two hands | Resize'
            else: two_base=None
            old=center.copy(); center+=(target-center)*(1-math.exp(-12*dt)); radius+=(target_radius-radius)*(1-math.exp(-8*dt))
            spin+=(.25+np.clip((center[0]-old[0])/max(dt,.001)*.004,-7,7)-spin)*(1-math.exp(-4*dt)); angle+=spin*dt
            geometry+=((dna if shape=='DNA' else sphere)-geometry)*(1-math.exp(-4*dt))
            gx,gy,gz=geometry.T
            rx=gx*math.cos(angle)+gz*math.sin(angle); rz=-gx*math.sin(angle)+gz*math.cos(angle)
            if new_pinch and burst<=0: charge=min(1,charge+dt/1.3); status=f'Charging | {charge:.0%}'
            elif pinching and not new_pinch:
                if len(detected)==1 and charge>.12 and burst<=0:
                    direction=np.column_stack((rx,gy)); direction/=np.maximum(np.linalg.norm(direction,axis=1,keepdims=True),.001)
                    velocity=direction*np.random.uniform(350,1000,(N,1))*(.5+charge); burst=1.1
                charge=0.
            pinching=new_pinch
            if burst>0:
                burst-=dt; offset+=velocity*dt; velocity*=math.exp(-1.6*dt)
            else:
                velocity+=(-18*offset-7*velocity)*dt; offset+=velocity*dt
            goal=selected if mode=='Manual' else colors[fingers] if mode=='Gesture' else np.array(colorsys.hsv_to_rgb((pygame.time.get_ticks()/6000)%1,.8,1))*255
            current+=(np.array(goal)-current)*(1-math.exp(-6*dt))
            if shape=='DNA' and mode=='Manual': strand_colors[active_strand]=selected
            dual+=(np.array(strand_colors)-dual)*(1-math.exp(-6*dt))
            screen.fill((8,9,12))
            if background and rgb is not None:
                img=cv2.resize(rgb,(W,H-105)); img=(img*.4).astype(np.uint8)
                screen.blit(pygame.surfarray.make_surface(img.swapaxes(0,1)),(0,0))
            p=3.2/(3.2-rz); rr=radius*(1-.16*charge)
            pos=np.column_stack((rx*p,gy*p))*rr+center+offset
            coords=pos.astype(np.int32).tolist()
            base=np.broadcast_to(current,(N,3)).copy()
            if shape=='DNA' and mode=='Manual':
                base[:1100]=dual[0]; base[1100:2200]=dual[1]; base[2200:]=(dual[0]+dual[1])*.35
            shades=np.clip(base*(.3+.7*(rz[:,None]+1)/2),0,255).astype(np.uint8).tolist()
            sizes=np.maximum(1,(2*p).astype(int)).tolist()
            draw=pygame.draw.circle
            for j in np.argsort(rz).tolist():
                draw(screen,shades[j],coords[j],sizes[j])
            if charge>0:
                ring=pygame.Rect(0,0,int(rr*2.4),int(rr*2.4)); ring.center=tuple(center.astype(int))
                pygame.draw.arc(screen,tuple(current.astype(int)),ring,-math.pi/2,-math.pi/2+2*math.pi*charge,3)
            label('Orbis',(24,16),(240,240,250),title); label(status,(25,70)); label('B: Camera  |  R: Reset  |  Esc: Exit',(W-350,25))
            for j,b in enumerate(shape_buttons):
                name=['Sphere','DNA'][j]; pygame.draw.rect(screen,(65,65,90) if shape==name else (35,37,48),b,border_radius=7); label(name,(b.x+10,b.y+5))
            if shape=='DNA':
                for j,b in enumerate(strand_buttons):
                    pygame.draw.rect(screen,(65,65,90) if active_strand==j else (35,37,48),b,border_radius=7); label(f'Strand {j+1}',(b.x+7,b.y+4),strand_colors[j])
            pygame.draw.rect(screen,(18,20,29),(0,H-105,W,105))
            for j,b in enumerate(buttons):
                name=['Manual','Gesture','Rainbow'][j]; pygame.draw.rect(screen,(65,65,90) if mode==name else (35,37,48),b,border_radius=7); label(name,(b.x+10,b.y+5))
            for j,b in enumerate(swatches):
                pygame.draw.ellipse(screen,colors[j],b)
                if mode=='Manual' and selected==colors[j]: pygame.draw.ellipse(screen,(255,255,255),b.inflate(6,6),2)
            pygame.draw.rect(screen,(45,47,60),hexbox,border_radius=5); label('Colour picker',(hexbox.x+8,hexbox.y+5))
            label('Click to choose any colour',(510,H-43)); label(worker_error or f'{N} particles | {fingers} fingers | {clock.get_fps():.0f} FPS',(510,H-85))
            if picker:
                pygame.draw.rect(screen,(25,27,38),(690,H-390,380,260),border_radius=12)
                label('Choose colour - click or drag',(710,H-380))
                screen.blit(svsurf,svbox); screen.blit(huesurf,huebox)
                pygame.draw.circle(screen,(255,255,255),(int(svbox.x+sat*(svbox.width-1)),int(svbox.y+(1-val)*(svbox.height-1))),6,2)
                pygame.draw.circle(screen,(255,255,255),(int(huebox.x+hue*(huebox.width-1)),huebox.centery),7,2)
            pygame.display.flip()
finally:
    stop.set(); worker.join(timeout=2); pygame.quit()
