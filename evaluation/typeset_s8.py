"""Typeset the verified S8 report. Run after package_submission.py with the same output path."""
import sys,re,textwrap,json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from html import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.colors import HexColor as color
D=Path(sys.argv[1])
source=(D/'report.md').read_bytes()
base=ZipFile(D/'jubensha-S8-complete.zip')
assert source==base.read('report.md')
L=['']+source.decode().replace('report.md','report.pdf').splitlines()
assert len(L)==246 and L[116].startswith('## Q6.')
L[221]="**Complete example** · Use `final/input.md` for the original JSON without line wrapping."
for name,f in [('R','Serif-Regular'),('B','Serif-Bold'),('I','Serif-Italic'),('BI','Serif-BoldItalic'),('S','Sans-Regular'),('H','Sans-Bold'),('M','Mono-Regular')]:
 fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/liberation/Liberation'+f+'.ttf'))
fm.registerFontFamily('R',normal='R',bold='B',italic='I',boldItalic='BI')
W,H=A4
X=68
A=W-2*X
ink='#18212a'
navy='#15485b'
gray='#435762'
line='#a6b5ba'
pale='#f1f5f6'
file=D/'report.pdf'
c=Canvas(str(file),pagesize=A4,initialFontName='R')
c.setTitle('Who Took My Bow? — Designing and testing a reusable Jubensha Skill')
c.setAuthor('Jubensha project group')
def txt(x,y,s,font='R',size=11,col=ink,align='left'):
 c.setFont(font,size);c.setFillColor(color(col))
 {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,s)
def rule(y,x=X,end=X+A,col=line):
 c.setStrokeColor(color(col));c.setLineWidth(.6);c.line(x,y,end,y)
def bg(x,y,w,h,col=pale):
 c.setFillColor(color(col));c.rect(x,y,w,h,fill=1,stroke=0)
def rich(s,size,lead,w,face='R',col=ink):
 s=escape(s,quote=False)
 s=re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',s)
 s=re.sub(r'\*([^*]+)\*',r'<i>\1</i>',s)
 s=re.sub(r'`([^`]+)`',lambda m:f'<font name="M" size="{size*.86}">{m[1]}</font>',s)
 p=Paragraph(s,ParagraphStyle('body',fontName=face,fontSize=size,leading=lead,textColor=color(col)))
 p.wrap(w,900)
 return p
def table(start,end,widths,caption=''):
 global y
 if caption:
  txt(X,y-10,caption,'B',10,navy);y-=18
 rule(y,col=navy)
 for j in [start,*range(start+2,end+1)]:
  row=[s.strip() for s in L[j].strip('|').split('|')]
  assert len(row)==len(widths)
  cells=[rich(s,10,15 if start>=213 else 12,A*w-10,'B' if j==start else 'R') for s,w in zip(row,widths)]
  h=max(p.height for p in cells)+8
  if j==start:bg(X,y-h,A,h)
  x=X
  for p,w in zip(cells,widths):
   p.drawOn(c,x+5,y-p.height-4);x+=A*w
  y-=h;rule(y,col=navy if j==end else line)
 y-=11
def code(start,end):
 global y
 raw='\n'.join(L[start:end+1])
 if start!=199:
  obj=json.loads(raw)
  raw=json.dumps(obj,ensure_ascii=False,indent=2)
  raw=re.sub(r'\[.*?\]',lambda m:json.dumps(obj['theme_items']),raw,flags=re.S)
 rows=[]
 for s in raw.splitlines():
  rows+=textwrap.wrap(s,84,subsequent_indent='    ',break_on_hyphens=False)
 step=13 if start>=199 else 11;h=step*len(rows)+12
 bg(X,y-h,A,h)
 for i,r in enumerate(rows):txt(X+9,y-15-step*i,r,'M',8.6)
 y-=h+9
def flow():
 global y
 txt(X,y-9,'Figure 1.  Generation and repair within one response','B',10,navy)
 y-=16
 def arrow(x1,y1,x2,y2):
  import math
  a=math.atan2(y2-y1,x2-x1)
  c.setStrokeColor(color(navy));c.line(x1,y1,x2,y2)
  for d in [-.48,.48]:c.line(x2,y2,x2-5*math.cos(a+d),y2-5*math.sin(a+d))
 def box(x,top,w,h,labels,highlight=False):
  bg(x,top-h,w,h,navy if highlight else pale)
  for i,t in enumerate(labels):txt(x+w/2,top-h/2-3+5.4*(len(labels)-1)-i*10.8,t,'H' if highlight else 'S',9,'#ffffff' if highlight else ink,'center')
 b=X+18;w=275;z=X+A-134;mid=b+w/2
 items=[['One JSON request'],['Validate fields and compatibility'],['Compare two accounts of a local task','Choose cause, motive and decision'],['Record events F1, F2, … with times, places,','witnesses and transfers'],['Build a knowledge record for each role','Derive secrets, choices and objectives'],['Map questions to observations','Write cards C1, C2, … and test rival accounts'],['Schedule releases, ballots, branches,','fallback and personal scoring'],['Draft A–E and rehearse delivery, deduction and rulings']]
 for i,labels in enumerate(items):
  h=28 if len(labels)>1 else 20
  box(b,y,w,h,labels,i in (0,7))
  if i in (1,7):
   arrow(b+w,y-10,z,y-10)
   txt((b+w+z)/2,y-6,'invalid' if i==1 else 'pass','S',7.6,gray,'center')
   box(z,y,134,20,['Ask for correction and stop' if i==1 else 'Return A–E to the DM'],i==7)
  if i==7:audit=y-10
  y-=h;arrow(mid,y,mid,y-11);y-=11
 txt(mid+5,y+2,'defect','S',7.5,gray)
 box(b,y,w,21,['Repair the earliest affected record and rebuild dependent text'])
 c.line(b,y-10,X+4,y-10);c.line(X+4,y-10,X+4,audit);arrow(X+4,audit,b,audit)
 txt(z+67,y-13,'Repeat the audit','I',10,navy,'center')
 y-=32
tables={8:(12,[.35,.65],''),48:(52,[.21,.405,.385],'Table 1.  How each theme affects the proposed mystery'),146:(150,[.14]+[.097]*6+[.139]*2,'Table 2.  Development scores for S1 and S2'),186:(190,[.2]+[.11]*6+[.14],'Table 3.  S8 regression results'),213:(219,[.19,.5,.31],'Table 4.  Input fields and defaults'),237:(243,[.29,.71],'Table 5.  Distribution of the generated game')}
blocks={128:130,134:136,140:142,198:209,223:231}
for page,(first,last,lead,gap) in enumerate([(14,30,14,6),(32,56,14,5),(58,101,14,6),(103,114,16,11),(116,144,15,7),(146,166,15,8),(168,192,14,6),(194,219,16,10),(221,245,16,9)],1):
 y=H-68
 if page>1:
  txt(X,H-43,'WHO TOOK MY BOW?','H',8.2,navy)
  txt(X+A,H-43,['','','Game concept','Generation workflow','Consistency checks','Evaluation','Evaluation','Evaluation','Usage guide','Usage guide'][page],'I',10,gray,'right')
  rule(H-51)
 else:
  txt(W/2,y-9,'JUBENSHA     /     THEME SET 11     /     ENGLISH     /     S8','H',8.5,navy,'center')
  txt(W/2,y-46,L[1][2:],'B',30,ink,'center')
  txt(W/2,y-68,L[2][3:],'I',15,gray,'center')
  y-=84;rule(y,col=navy);y-=12
  p=rich(L[6],11.5,15,A,'I');y-=p.height;p.drawOn(c,X,y);y-=13
  table(8,*tables[8])
 rule(52);txt(X,36,'Jubensha   /   Set 11   /   S8','S',8.3,gray);txt(X+A,36,str(page)+'   /   9','S',8.5,gray,'right')
 i=first
 while i<=last:
  s=L[i]
  if i in tables:
   table(i,*tables[i]);i=tables[i][0]+1;continue
  if i in blocks:
   code(i+1,blocks[i]-1);i=blocks[i]+1;continue
  if i==62:flow();i=94;continue
  if s.startswith('## '):
   c.bookmarkPage(str(i));c.addOutlineEntry(s[3:],str(i))
   y-=4 if i!=first else 0
   txt(X,y-15,s[3:],'B',16,navy);y-=25
  elif s.startswith('### '):
   txt(X,y-13,s[4:],'B',12.6);y-=21
  elif s:
   offset=0;face='R';size=11.5
   if 107<=i<=112:
    offset=23;txt(X,y-12,s[:2],'B',12,navy);s=s[3:]
   if i==178:offset=18;face='I';s=s[2:]
   if i==40:face='B';size=11
   if i==42:s='Proposed title — *Who Took My Bow?*'
   p=rich(s,size,lead,A-offset,face)
   y-=p.height;p.drawOn(c,X+offset,y);y-=gap
  i+=1
 assert y>58, (page,y)
 c.showPage()
c.save()
with ZipFile(D/'jubensha-S8-PDF.zip','w',ZIP_DEFLATED) as out:
 for item in base.namelist():
  if item!='report.md':out.writestr(item,base.read(item))
 out.write(file,'report.pdf')
