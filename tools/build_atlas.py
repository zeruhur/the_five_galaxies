"""Generate the web plates with Python 3.9+. Monochrome assets remain the print sources."""
from pathlib import Path
import math,random,html
D=Path(__file__).resolve().parents[1]/'assets'
import re, xml.etree.ElementTree as ET
W,H=1440,810
themes={
'dark':dict(bg='#101820',panel='#16242f',panel2='#1b2c39',ink='#f1eee5',muted='#aebcc6',soft='#7c98a9',line='#3a5363',cyan='#93c4dd',copper='#e7ad80',red='#f09b87',star='#b8d7e8',halo='#20394c',aqu='#e9b083',sko='#94c9df',ely='#a6cba3',ava='#c9b9e8'),
'light':dict(bg='#f4f1e9',panel='#fffdf7',panel2='#e8ebe4',ink='#192c38',muted='#4e626c',soft='#637c88',line='#bac9c9',cyan='#205a75',copper='#92532e',red='#9b4134',star='#587984',halo='#dce6e6',aqu='#92532e',sko='#205a75',ely='#536f44',ava='#705b8a')}
def e(s): return html.escape(str(s))
def text(x,y,s,size=17,fill='ink',weight=400,anchor='start',spacing=0,style=''):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="var(--{fill})" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{spacing}" {style}>{e(s)}</text>'
def line(x1,y1,x2,y2,stroke='line',width=1,dash=''):
 return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="var(--{stroke})" stroke-width="{width}" '+(f'stroke-dasharray="{dash}"' if dash else '')+'/>'
def rect(x,y,w,h,fill='panel',stroke='line',r=6):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="var(--{fill})" stroke="var(--{stroke})"/>'
def circle(x,y,r,fill='cyan',stroke=None,width=1,opacity=1):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="var(--{fill})"'+(f' stroke="var(--{stroke})" stroke-width="{width}"' if stroke else '')+f' opacity="{opacity}"/>'
def spiral(cx,cy,rx,ry,angle,seed,irregular=False):
 # An illustrative, non-georeferenced galaxy icon; no stars or systems identify real map coordinates.
 rng=random.Random(seed); out=[f'<g transform="translate({cx} {cy}) rotate({angle})">']
 out.append(f'<ellipse rx="{rx}" ry="{ry}" fill="var(--halo)" opacity=".55"/>')
 stars=[[],[],[]]
 for i in range(130 if rx<100 else 900):
  if irregular:
   r=math.sqrt(rng.random()); t=rng.random()*math.tau
  else:
   r=rng.random()**.7; t=(i%2)*math.pi+2.7*r*math.pi+rng.gauss(0,.27)
  x=math.cos(t)*r*rx;y=math.sin(t)*r*ry
  stars[i%3].append(f'M{x:.1f} {y:.1f}h.1')
 for i,points in enumerate(stars):
  out.append(f'<path d="{"".join(points)}" stroke="var(--star)" stroke-width="{1+i*.7}" stroke-linecap="round" opacity="{.28+i*.19}"/>')
 if rx<100:
  out.append(f'<ellipse rx="{rx*.24}" ry="{ry*.28}" fill="var(--copper)" opacity=".4"/>')
 else:
  for i in range(10,0,-1):
   out.append(f'<ellipse rx="{rx*.024*i:.2f}" ry="{ry*.028*i:.2f}" fill="var(--copper)" opacity=".038"/>')
 out.append('</g>');return ''.join(out)
def start(title, subtitle, theme, uid):
 t=themes[theme];style=';'.join(f'--{k}:{v}' for k,v in t.items())
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{uid}-title" style="{style}" font-family="DejaVu Sans, Arial, sans-serif"><title id="{uid}-title">{e(title)}</title><rect width="{W}" height="{H}" fill="var(--bg)"/>'+text(42,43,'THE FIVE GALAXIES  /  GALACTIC ATLAS',14,'copper',700,spacing=2)+text(42,96,title,43,'ink',650)+text(43,124,subtitle,15,'muted')+line(42,143,1398,143)
def footer(s):
 return line(42,749,1398,749)+text(42,779,s,12,'muted')+text(1398,779,'Roberto Bisceglie · CC BY-SA 4.0',12,'muted',anchor='end')+'</svg>'
def galaxy_card(x,y,w,h,title,polities,note,seed,irregular=False):
 parts=[rect(x,y,w,h),spiral(x+64,y+70,45,24,-28,seed,irregular)]
 # title and entries to the right; notes separate at foot
 tx=x+116; yy=y+32
 for j, t in enumerate(title.split('|')): parts.append(text(tx,yy+j*23,t,18 if 'Magellanic' in title else 19,'ink',700))
 yy+=len(title.split('|'))*23+1
 for p in polities:
  parts.append(circle(tx+3,yy-5,2.4,'cyan'));parts.append(text(tx+13,yy,p,13,'muted',500));yy+=20
 if note:
  parts.append(line(x+17,y+h-36,x+w-17,y+h-36))
  parts.append(text(x+18,y+h-14,note,12,'copper',600))
 return ''.join(parts)
def route(x1,y1,x2,y2,dark=False):
 col='red' if dark else 'cyan'; out=[line(x1,y1,x2,y2,col,2.5,'7 7' if dark else ''),circle(x1,y1,5,'panel',col,2),circle(x2,y2,5,'panel',col,2)]
 if dark:
  mx=(x1+x2)/2;my=(y1+y2)/2
  out.extend([circle(mx,my,10,'bg','red',1.5),line(mx-4,my-4,mx+4,my+4,'red',2),line(mx-4,my+4,mx+4,my-4,'red',2)])
 return ''.join(out)
def local(theme):
 s=[start('The Local Group','SY 5.151.267  ·  WAN topology and political presence  ·  schematic, not to scale',theme,'local-'+theme)]
 # Topological links: the four operative corridors in the canonical map, and the suspended LMC–SMC link.
 links=[(438,241,630,241,False),(310,371,380,470,False),(775,357,594,470,False),(664,562,794,603,False),(1102,525,1187,475,True)]
 for l in links:s.append(route(*l))
 s+= [text(534,226,'ACTIVE WAN',11,'cyan',700,'middle',1),text(1152,535,'OFFLINE',12,'red',700,'middle',.7),
 galaxy_card(56,178,382,193,'Andromeda',['Dominion of Aquilaria','United Federation of Avaros','Technocratic Union of Skopalia','Commonwealth of Elyros'],'Elyros outer colonies expanding',8),
 galaxy_card(630,170,380,187,'Triangulum',['Technocratic Union of Skopalia','Commonwealth of Elyros','Confederacy of Enthor'],'Xalith ruins · access controlled',18),
 galaxy_card(270,470,394,195,'Milky Way',['United Federation of Avaros','Terran Compact · Orion’s Arm','Empire of Wrulis · outposts','Union of Praovin · isolated'],'Accord Station · access disputed',38),
 galaxy_card(794,525,308,162,'Large Magellanic|Cloud',['Empire of Wrulis','Confederacy of Enthor'],'Contested border regions',48,True),
 galaxy_card(1080,294,304,181,'Small Magellanic|Cloud',['Commonwealth of Elyros','Empire of Wrulis','Confederacy of Enthor','Omalian Collective'],None,51,True),
 line(53,716,91,716,'cyan',3),circle(53,716,4,'panel','cyan',2),circle(91,716,4,'panel','cyan',2),text(106,721,'Operational WAN corridor',13,'muted',500),
 line(365,716,405,716,'red',3,'6 5'),text(420,721,'Inactive / destroyed WAN corridor',13,'muted',500),
 text(1397,721,'4 operational · LMC–SMC dark since SY 5.151.264',14,'red',650,'end'),
 footer('Intergalactic routes · Station positions are schematic.')]
 return ''.join(s)
def pin(n,x,y,col):
 return circle(x,y,13,'panel',col,2)+text(x,y+5,n,13,col,750,'middle')
def andromeda(theme):
 uid='and-'+theme
 s=[start('Andromeda','SY 5.151.267  ·  political presence and points of interest  ·  territorial extents approximate',theme,uid)]
 # Original schematic coordinate frame: ellipse and border endpoints retained, translated intact.
 s.append('<g transform="translate(22 87)">')
 s.append(f'<defs><clipPath id="{uid}-clip"><ellipse cx="460" cy="305" rx="380" ry="218"/></clipPath></defs>')
 s.append(f'<ellipse cx="460" cy="305" rx="380" ry="218" fill="var(--halo)" opacity=".35" stroke="var(--line)" stroke-width="2.2"/>')
 s.append(f'<g clip-path="url(#{uid}-clip)" opacity=".58">')
 s.append(spiral(460,305,355,190,-12,136))
 # Concentric contours communicate galactic shape, not territories.
 s.append(f'<ellipse cx="460" cy="305" rx="270" ry="155" fill="none" stroke="var(--line)" stroke-width=".7" opacity=".8"/><ellipse cx="460" cy="305" rx="170" ry="98" fill="none" stroke="var(--line)" stroke-width=".7" opacity=".7"/>')
 s.append('</g>')
 # Boundaries preserved exactly; no inferred closed territorial polygons.
 s.append(line(493,96,690,350,'copper',2.2,'8 6'));s.append(line(690,350,510,512,'soft',2.1))
 # distinct positions with label blocks
 s.append(rect(165,324,290,64,'panel','line',5));s.append(text(310,347,'DOMINION OF AQUILARIA',16,'aqu',750,'middle'));s.append(text(310,371,'Lynem · hereditary monarchy',12,'muted',500,'middle'))
 s.append(rect(571,224,224,64,'panel','line',5));s.append(text(683,246,'TECH. UNION',15,'sko',750,'middle'));s.append(text(683,265,'OF SKOPALIA',15,'sko',750,'middle'));s.append(text(683,280,'Che-esune · technocracy',11,'muted',500,'middle'))
 s.append(rect(562,404,231,61,'panel','line',5));s.append(text(677,427,'CWLTH. OF ELYROS',15,'ely',750,'middle'));s.append(text(677,449,'Wrulisu · outer colonies',11,'muted',500,'middle'))
 # exact source markers with numbers instead of crowded notes
 s.append(pin('1',545,190,'copper'));s.append(pin('2',390,248,'ava'));s.append(pin('3',258,278,'aqu'))
 # two WAN points from canonical regional map
 s.append(circle(191,458,7,'panel','cyan',2));s.append(text(203,478,'To Milky Way',13,'cyan',650))
 s.append(circle(788,196,7,'panel','cyan',2));s.append(text(776,180,'To Triangulum',13,'cyan',650,'end'))
 s.append('</g>')
 s.append(text(50,650,'POLITICAL PRESENCE',11,'copper',700,spacing=1.5))
 s.append(text(50,674,'Labels indicate powers and known locations, not surveyed territorial polygons.',13,'muted'))
 s.append(line(50,706,90,706,'copper',2.2,'8 6'));s.append(text(102,711,'Disputed boundary',13,'muted'))
 s.append(line(292,706,332,706,'soft',2));s.append(text(344,711,'Established boundary',13,'muted'))
 s.append(circle(544,706,6,'panel','cyan',2));s.append(text(558,711,'WAN node',13,'muted'))
 # Canonical descriptions as readable dossiers, with actual power names explicit.
 s.append(rect(930,167,468,555))
 s.append(text(954,201,'POINTS OF INTEREST',13,'copper',750,spacing=1.5))
 cards=[
 (228,'1','The Cormorant Array','Aquilaria–Skopalia border','Celestial Dominion ruin. Both powers monitor','the exterior; internal sections remain sealed.','copper'),
 (351,'2','Avaros Station Meridian','United Federation of Avaros','Neutral diplomatic ground. Delayed maintenance','supplies threaten life-support redundancy.','ava'),
 (474,'3','The Aquilarian Sacred Belt','Dominion of Aquilaria','Restricted Lynem heritage zone. Skopalia has','filed four unresolved treaty challenges.','aqu')]
 for y,n,name,tag,l1,l2,col in cards:
  s.append(pin(n,970,y+13,col));s.append(text(995,y+11,name,18,'ink',650))
  s.append(text(995,y+34,tag,13,col,650));s.append(text(995,y+56,l1,13,'muted'));s.append(text(995,y+75,l2,13,'muted'));s.append(line(954,y+98,1374,y+98))
 s.append(text(954,617,'Avaros maintains a diplomatic presence at Meridian.',13,'muted'))
 s.append(text(954,641,'Its territorial limits are unspecified.',13,'muted'))
 s.append(footer('Political geography · Andromeda · Schematic chart'))
 return ''.join(s)
# Label positions are editorial. Positions of markers and boundaries come from
# the monochrome plates. Multiple stations can share a dossier number.
regions={
'milky_way':('Milky Way',[
 (315,305,'UNITED FED. OF AVAROS','Representative democracy','ava'),
 (658,393,'TERRAN COMPACT','Orion’s Arm · Rim Concord','cyan')],
 [('Wrulis extraction outposts','Expanding ahead of a border treaty.'),
 ('Union of Praovin','One isolated system. Contact denied.'),
 ('Accord Station','Terran WAN node under dual authority.','Access remains disputed.'),
 ('Warshaa','Lynem and Tesu interests compete for control.'),
 ('Precursor Belts','Ruins partly overlap the Rim Concord.')]),
'triangulum':('Triangulum',[
 (256,308,'SKOPALIA','Gravitite deposits','sko'),(488,361,'ELYROS','Primary territory','ely'),(684,304,'ENTHOR','Hetsu clans','copper')],
 [('Skopalian Cluster','Administrative and research centre.','Gravitite extraction hub.'),
 ('Elyrian Prime','The administrative centre lies between','Skopalia and Enthor, exposed on both sides.'),
 ('The Xalith Rift','Skopalia restricts surveys of this oddspace','anomaly. SY-7’s last transmission is classified.'),
 ('The Hetsusian Enclave','Each clan negotiates access to the Xalith','ruins independently.')]),
'lmc':('Large Magellanic Cloud',[
 (300,308,'EMPIRE OF WRULIS','Contested succession','red'),(629,310,'ENTHOR','Hetsu border clans','copper')],
 [('Vault Station Elys-3','Imperial quarantine bars Elyros from the','Elysian genetic vault. The reason is classified.'),
 ('Tarantula Nebula extraction zone','Wrulis claims the hyperion gas deposits.','Hetsu crews also work the site.'),
 ('The Three Borders','Wrulis and Enthor meet unmapped space.','Neither side acknowledged the last treaty bid.')]),
'smc':('Small Magellanic Cloud',[
 (237,342,'ELYROS','Colony clusters','ely'),(460,164,'WRULIS','Outposts','red'),(645,303,'ENTHOR','Hetsu clans','copper'),(455,398,'OMALIAN','Collective','ava')],
 [('The Omalian Nexus','All transit through the luminaite deposits','is logged. Violations are reported the same day.'),
 ('Colony Station Margin','The largest IHC station serves as an informal','neutral trading post.'),
 ('The Supernova Corridor','The former WAN site is a gap in the charts.','Three competing claims block reconstruction.'),
 ('IHC stations','Neutrality remains provisional.')])}
def region(key,theme):
 title,labels,notes=regions[key]
 root=ET.parse(D/f'map_{key}.svg').getroot()
 s=[start(title,'SY 5.151.267  ·  political presence and points of interest  ·  territorial extents approximate',theme,key)]
 s+=['<g transform="translate(22 87)">','<ellipse cx="460" cy="305" rx="380" ry="218" fill="var(--panel)" stroke="var(--line)" stroke-width="2"/>',spiral(460,305,350,185,-10,42+len(key),key in ['smc','lmc'])]
 legend={'border-d':('copper','8 6','Disputed border'),'border-s':('soft','','Treaty border'),'border-dot':('soft','2 5','Unmapped limit' if key=='lmc' else 'Treaty limit')}
 used=[]; number=1 if key=='milky_way' else 0
 for el in root:
  c=el.get('class')
  if c in legend:
   color,dash,_=legend[c]
   s.append(line(*(el.get(k) for k in ['x1','y1','x2','y2']),color,2,dash))
   if c not in used: used.append(c)
  if c in ['dot','dot-ihc','dot-wrulis']:
   if c=='dot': number+=1
   s.append(pin(4 if c=='dot-ihc' else 1 if c=='dot-wrulis' else number,int(el.get('cx')),int(el.get('cy')),'copper'))
  if c in ['wan-node','wan-node-dead']:
   x,y=int(el.get('cx')),int(el.get('cy'))
   dead=(key=='lmc' and x==708) or key=='smc'
   s.append(circle(x,y,7,'panel','red' if dead else 'cyan',2))
   if dead:s.append(line(x-5,y-5,x+5,y+5,'red',2))
  if c=='wan-label' and not el.get('font-style'):
   label=el.text.replace('→ SMC WAN','SMC · offline').replace('LMC WAN — destroyed (SY 5.151.264)','LMC · offline')
   s.append(text(int(el.get('x'))+(-6 if el.get('text-anchor') else 6),int(el.get('y')),label,13,'red' if dead else 'cyan',650,el.get('text-anchor','start')))
 for x,y,name,detail,color in labels:
  w=max(132,len(name)*11+16,len(detail)*7+15)
  s.extend([rect(x-w/2,y-27,w,54),text(x,y-4,name,15,color,700,'middle'),text(x,y+15,detail,12,'muted',400,'middle')])
 s+=['</g>',text(50,650,'POLITICAL PRESENCE',12,'copper',700,spacing=1.5)]
 for i,c in enumerate(used):
  color,dash,label=legend[c];x=50+215*i
  s.extend([line(x,693,x+38,693,color,2,dash),text(x+48,698,label,14,'muted')])
 s.extend([circle(510,693,6,'panel','cyan',2),text(525,698,'WAN node',14,'muted'),rect(930,167,468,555),text(954,201,'POINTS OF INTEREST',13,'copper',700,spacing=1.5)])
 for i,(name,*lines) in enumerate(notes):
  y=246+i*(475//len(notes))
  s.extend([pin(i+1,970,y-5,'copper'),text(995,y,name,17,'ink',700)])
  for j,l in enumerate(lines):s.append(text(995,y+25+20*j,l,13,'muted'))
  if i+1<len(notes):s.append(line(954,y+72,1374,y+72))
 s.append(footer('Political geography · '+title+' · Schematic chart'))
 return ''.join(s)

def reference(key):
 # Retain the specialist symbols and grid of the two reference plates.
 s=(D/f'map_{key}.svg').read_text()
 if key=='species':
  s=s.replace('920 570','920 592').replace('height="570"','height="592"').replace('x="500" y="10"','x="0" y="31"').replace('y="560"','y="577"').replace('class="cell-text" fill="white"','class="cell-text" style="fill:white"')
 def color(m):
  v=m.group()[1:]
  value=int(v[0],16)
  return 'var(--'+('ink' if value<4 else 'muted' if value<9 else 'soft' if value<12 else 'line')+')'
 s=re.sub(r'#[0-9a-f]{3,6}\b',color,s).replace('white','var(--bg)').replace('black','var(--ink)')
 s=s.replace('width="12" height="12" fill="var(--ink)"','width="12" height="12" fill="var(--copper)"')
 return s.replace('.primary { fill: var(--ink)', '.primary { fill: var(--copper)').replace('.secondary { fill: none; stroke: var(--ink)', '.secondary { fill: none; stroke: var(--cyan)').replace('fill="var(--ink)" r=', 'fill="var(--cyan)" r=').replace('stroke="var(--ink)"','stroke="var(--cyan)"')
if __name__=='__main__':
 for theme,palette in themes.items():
  output=D/'atlas'/theme
  output.mkdir(parents=True,exist_ok=True)
  plates={'local_group_map':local(theme),'map_andromeda':andromeda(theme)}
  plates.update({'map_'+k:region(k,theme) for k in regions})
  plates.update({'map_'+k:reference(k) for k in ['orion_arm','species']})
  for name,svg in plates.items():
   for k,v in palette.items():svg=svg.replace(f'var(--{k})',v)
   ET.fromstring(svg)
   assert 'var(--' not in svg
   (output/(name+'.svg')).write_text(svg.replace('><','>\n<')+'\n')
