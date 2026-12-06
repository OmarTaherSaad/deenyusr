import re
"""Re-embed the figure scripts (rig, poses, insets, engine) into src/salah/salah_source.html.
Run after editing any file in this folder, then run src/salah/i18n/build.py."""
import os
S=os.path.dirname(os.path.abspath(__file__))+'/'
p=os.path.join(S,'..','salah_source.html');s=open(p,encoding='utf-8').read()
a=s.index('<script>\n/* 2D side-view prayer figure.');b=s.index('</script>',a)+len('</script>')
rd=lambda f:open(S+f).read().replace('})(this);','})(window);')
s=s[:a]+'<script>\n'+rd('rig.js')+'\n'+rd('poses.js')+'\n'+rd('insets.js')+'\n</script>'+s[b:]
a=s.index('/* ===== 2D figure');b=s.index('/* Steps render */')
TR=re.search(r'var TR=(\[.*?\n\]);',s[a:b],re.S).group(1)
eng=open(S+'engine2d.js').read().replace('__TR__',TR).replace('function norm(p){','function normPose(p){').replace('P[k]=norm(PZ[k])','P[k]=normPose(PZ[k])')
s=s[:a]+eng+s[b:]
open(p,'w',encoding='utf-8').write(s)
print('ok',len(s))
