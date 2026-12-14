import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generateur4 as gen4
from generateur4 import P, plume, rocaille, empreinte, D
V = {
 'rocaille-prairie': dict(bg='#F4EEDC', bg2='#E4DBB8', line='#3A8F2E', soft='#3A8F2E', dots=['#D2602A','#E8B53A','#3A8F2E','#D2602A','#7CC242','#E8B53A'], frame='#D3C79A'),
 'rocaille-pomme': dict(bg='#F6F1DE', bg2='#E7E0BC', line='#4E9A12', soft='#4E9A12', dots=['#C4652F','#F0C23A','#4E9A12','#C4652F','#8ED13A','#F0C23A'], frame='#D6CC9E'),
 'rocaille-jade': dict(bg='#F3EEDF', bg2='#E2DBC2', line='#178A62', soft='#178A62', dots=['#E0A83C','#D9572B','#178A62','#E0A83C','#4CC596','#D9572B'], frame='#CFC6A6'),
 'rocaille-vif': dict(bg='#F8F4E4', bg2='#ECE5C6', line='#22A24A', soft='#22A24A', dots=['#F06A28','#F6C431','#22A24A','#F06A28','#7FDB5A','#F6C431'], frame='#D9CFA4'),
}
os.makedirs(D + '/svg5', exist_ok=True)
sortie = {'avis-c-courbe': plume(P['avis-blanc'], True)}
for k, th in V.items(): sortie[k] = rocaille(th)
for k, dd in sortie.items():
  s = dd.svg().replace('<feGaussianBlur stdDeviation="7"', '<feGaussianBlur stdDeviation="3"')
  open(f'{D}/svg5/{k}.svg', 'w').write(s)
print('ok')
