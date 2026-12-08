import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen, gen2
from gen import TH, D
V = {
 'sylve-1': dict(bg='#FAF7F0', bg2='#EFE3CF', line='#B8582A', soft='#B8582A', dots=['#B8582A','#D27A4C','#6A8F3A','#9DBF5E','#8C3F1C','#6A8F3A'], frame='#E2CDB0'),
 'sylve-2': dict(bg='#FAF7F0', bg2='#F1E6D2', line='#5A4128', soft='#5A4128', dots=['#B8582A','#D27A4C','#6A8F3A','#9DBF5E','#B8582A','#6A8F3A'], frame='#E2CDB0'),
 'floreal-1': dict(bg='#E6F5EC', bg2='#D8EFE4', line='#3E8A60', soft='#3E8A60', dots=['#E7799F','#D45C86','#F2A0BC','#E7799F','#4E9B6E','#E7799F'], frame='#BFE0CD'),
 'floreal-2': dict(bg='#FFFFFF', bg2='#E6F5EC', line='#E7799F', soft='#E7799F', dots=['#4E9B6E','#3E8A60','#E7799F','#F7D36B','#4E9B6E','#D45C86'], frame='#BFE0CD'),
}
os.makedirs(D+'/svg3', exist_ok=True)
for k, th in V.items():
  app = k.split('-')[0]
  TH[app].clear(); TH[app].update(th)
  d = (gen.syl_a if app == 'sylve' else gen2.flo_1)()
  s = d.svg().replace('<feGaussianBlur stdDeviation="7"', '<feGaussianBlur stdDeviation="3"')
  open(f'{D}/svg3/{k}.svg', 'w').write(s)
print('ok')
