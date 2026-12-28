"""python3 tools/story_check.py : length, beat order and beat positions."""
import csv,os,re
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows=[l.rstrip('\n').split('|') for l in open(root+'/voice/phrases.tsv') if l.strip()]
W=[len(r[2].split()) for r in rows]; total=sum(W)
beats=[];pos={}
done=0
for r,n in zip(rows,W):
    if r[1] not in beats: beats.append(r[1]); pos[r[1]]=done/total
    done+=n
ok=lambda c:'OK  ' if c else 'MISS'
print(ok(250<=total<=350),'words',total,'(250-350)')
print(ok(rows[0][2].startswith('In this world,')),'line 1')
print(ok(beats==['HOOK','YOU SEE','BUT','TURN','ESCALATION','TWIST','PAYOFF','END']),'beat order')
for b in beats: print('     %-11s at %3.0f%%'%(b,pos[b]*100))
print(ok(.11<=pos["TURN"]<=.31),'turn placement')
print(ok(.58<=pos['TWIST']<=.76),'twist at 60-75%')
# write voice/story.txt (phrases.tsv is the source of truth)
out='';cur=None
for r in rows:
    if r[1]!=cur: cur=r[1]; out+=('\n\n' if out else '')+'[%s]\n'%cur
    else: out+=' '
    out+=r[2]
open(root+'/voice/story.txt','w').write(out+'\n')
