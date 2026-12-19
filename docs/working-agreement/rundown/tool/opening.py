"""Draw a separate static reading sheet for the nine starting cards. Requires Karla and rsvg-convert."""
from pathlib import Path
from xml.sax.saxutils import escape
import json, sys, subprocess
tool=Path(__file__).resolve().parent
root=tool.parent
bundle=json.loads(subprocess.check_output([sys.executable,tool/'build.py','--data']))
groups=bundle['views']['table']['groups']
cards=bundle['cards']
expected=['AT11','GL04','AT12','EV09','EV07','EV14','GL01','GL07','CH01']
assert [k for g in groups for k in g['ids']]==expected, 'Adjust the reading sheet after revising the opening order.'
prompts=[
'Which promise is still unmet?',
'What outcome would prove it works?',
'What will the next improvement displace?',
'How did I get this, and how sure am I?',
'Would 96% and 99% change the decision?',
'Which conclusions now need another look?',
'Why did we start this in the first place?',
'What changed, and what still stands?',
'Which specific action did James authorize?']
headings=[
['Recognize when it is already','good enough'],['Set an observable finish'],['Show the cost of one more pass'],
['Show class and confidence','separately'],['Rounded confidence numbers'],['Trace what depends on an input'],
['Recover the starting intention'],['Show the change in scope'],['Separate permission','from agreement']]
palette=[('#006C5C','#DAEDE5','#EAF3ED'),('#495D99','#E3E7F7','#EEF0F7'),('#995225','#F8E4CE','#F7EFE5')]
ink='#183337';muted='#4A6568'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="920" viewBox="0 0 1600 920">']
def box(x,y,w,h,color,r=0,border='none'):
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" rx="{r}" stroke="{border}"/>')
def text(x,y,value,size=20,weight=500,color=ink,anchor='start',tracking=0):
 svg.append(f'<text x="{x}" y="{y}" font-family="Karla, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" letter-spacing="{tracking}">{escape(value)}</text>')
def line(x,y,end,c):
 svg.append(f'<path d="M{x} {y} H{end}" stroke="{c}" stroke-width="1.5"/>')
box(0,0,1600,920,'#FAFBF7')
box(54,38,36,36,ink,9)
for i,n in enumerate([15,21,12]):box(62+i*8,45,5,n,'#AAE5D0' if i==1 else '#FFFFFF',1.5)
text(106,64,'WORKING AGREEMENT',18,750,'#19645A',tracking=2.1)
text(1546,63,'DISCUSSION DRAFT   /   01',16,650,muted,'end',1.7)
text(52,143,'First conversation',57,790,ink,tracking=-1.8)
text(1546,139,f'9 starting cards   /   {len(cards)} in the library',23,600,muted,'end')
for i,g in enumerate(groups):
 x=52+504*i
 color,swatch,paper=palette[i]
 box(x,187,486,653,paper,20)
 box(x+21,209,46,33,swatch,8)
 text(x+44,232,f'0{i+1}',18,750,color,'middle',.6)
 text(x+81,235,g['title'],31,750,ink,tracking=-.9)
 for j,k in enumerate(g['ids']):
  n=i*3+j;y=264+j*188;c=cards[k]
  assert ' '.join(headings[n])==c['title']
  box(x+17,y+2,452,174,'#1b4130',12);svg[-1]=svg[-1].replace('stroke="none"','opacity=".055"')
  box(x+17,y,452,174,'#FFFFFF',12,'#DCE5E0')
  text(x+38,y+32,k,17,780,color,tracking=.8)
  text(x+450,y+32,c['origin'],17,600,muted,'end')
  for row,heading in enumerate(headings[n]):text(x+37,y+72+row*30,heading,25,750,ink,tracking=-.6)
  line(x+37,y+120,x+449,'#E7ECE8');text(x+37,y+150,prompts[n],19,500,muted,tracking=-.28)
text(54,887,'Use the card IDs to compare, move or revisit an idea.',21,600,ink,tracking=-.25)
text(1546,887,'The arrangement is open for discussion.',19,500,muted,'end')
svg.append('</svg>')
subprocess.run(['rsvg-convert','-f','png','-o',root/'opening.png'],input='\n'.join(svg).encode(),check=True)
