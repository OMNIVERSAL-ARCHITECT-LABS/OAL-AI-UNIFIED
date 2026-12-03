"""Synthetic room allocation lifecycle demonstration; no network, no real users.
Run: python OAL_Development_Methodology_Simulation_ChatGPT_v0.1.py
Author: ChatGPT (OpenAI), 2026-12-02. Not independently reviewed.
"""
import itertools, json, hashlib, copy
from pathlib import Path
ROOMS=[dict(id='A',capacity=12,accessible=True,opens=540,closes=720),dict(id='B',capacity=8,accessible=False,opens=540,closes=720)]
def request(id='X',start=600,end=630,size=6,accessible=False,setup=0):
    return dict(id=id,start=start,end=end,size=size,accessible=accessible,setup=setup)
def compatible(r,q,version):
    if r['capacity']<q['size'] or q['accessible'] and r['accessible'] is not True: return False
    if version>=1 and not (r['opens']<=q['start'] and q['end']<=r['closes'] and q['start']<q['end']): return False
    if version>=2 and q['start']-q['setup']<r['opens']: return False
    if version>=3 and (q['size']<=0 or q['setup']<0): return False
    return True
def allocate(rooms,requests,version):
    """v0/v1/v2 greedy, v3 exhaustive max-count (small fixtures only).
    v1 adds hours and valid intervals; v2 adds setup buffer; v3 adds metadata
    sanity and avoids greedy order dependence. Unknown accessibility fails closed
    for accessibility-required sessions; other fields have declared schema.
    """
    def allowed(r,q,assigned):
        if not compatible(r,q,version): return False
        s=q['start']-(q['setup'] if version>=2 else 0)
        for rid,other in assigned:
            if rid==r['id']:
                os=other['start']-(other['setup'] if version>=2 else 0)
                if s<other['end'] and os<q['end']: return False
        return True
    if version<3:
        assigned=[]
        for q in requests:
            for r in rooms:
                if allowed(r,q,assigned): assigned.append((r['id'],q)); break
    else:
        best=[]
        def walk(i,assigned):
            nonlocal best
            if i==len(requests):
                if len(assigned)>len(best): best=list(assigned)
                return
            q=requests[i]
            for r in rooms:
                if allowed(r,q,assigned): walk(i+1,assigned+[(r['id'],q)])
            walk(i+1,assigned)
        walk(0,[]); assigned=best
    return {q['id']:rid for rid,q in assigned}
# Manually specified expectations independent of candidate output, but same author.
# None means no feasible placement; expected_count tests maximum allocation.
CASES=[
 ('N01','nominal','ordinary request',ROOMS,[request()],1),
 ('N02','nominal','capacity too small',ROOMS,[request(size=13)],0),
 ('N03','nominal','accessible room required',ROOMS,[request(accessible=True)],1),
 ('N04','nominal','two accessible sessions overlap',ROOMS,[request('X',accessible=True),request('Y',accessible=True)],1),
 ('N05','nominal','adjacent intervals allowed',ROOMS,[request('X',600,630,accessible=True),request('Y',630,660,accessible=True)],2),
 ('C01','challenge 1','outside operating hours',ROOMS,[request(start=710,end=740)],0),
 ('C02','challenge 1','reversed interval',ROOMS,[request(start=630,end=600)],0),
 ('C03','challenge 2','setup before opening',ROOMS,[request(start=550,end=580,setup=20)],0),
 ('C04','challenge 2','setup overlaps prior session',ROOMS,[request('X',600,630,accessible=True),request('Y',640,670,accessible=True,setup=20)],1),
 ('C05','challenge 3','greedy room choice blocks accessible request',ROOMS,[request('X'),request('Y',accessible=True)],2),
 ('C06','challenge 3','negative setup time',ROOMS,[request(setup=-5)],0),
 ('H01','final check','unknown accessibility not accepted',[dict(ROOMS[0],accessible=None),ROOMS[1]],[request(accessible=True)],0),
 ('H02','final check','zero participants',ROOMS,[request(size=0)],0),
 ('H03','final check','duplicate request identifiers',ROOMS,[request('X'),request('X',630,660)],None),
]
# Duplicate IDs must be rejected as invalid batch; no candidate implements this.
def audit(rooms, requests, assigned):
    # Separate outcome checker using full declared constraints, not candidate helpers.
    if len({q['id'] for q in requests}) != len(requests): return False
    rmap={r['id']:r for r in rooms}; qmap={q['id']:q for q in requests}
    intervals={r['id']:[] for r in rooms}
    for qid,rid in assigned.items():
        if qid not in qmap or rid not in rmap: return False
        q,r=qmap[qid],rmap[rid]
        if not (0<q['size']<=r['capacity'] and q['setup']>=0 and
                r['opens']<=q['start']-q['setup']<q['end']<=r['closes'] and q['start']<q['end']): return False
        if q['accessible'] and r['accessible'] is not True: return False
        intervals[rid].append((q['start']-q['setup'],q['end']))
    for blocks in intervals.values():
        blocks.sort()
        if any(a[1]>b[0] for a,b in zip(blocks,blocks[1:])): return False
    return True

def run():
    results=[]
    for id,phase,desc,rooms,requests,expected in CASES:
        outputs=[]
        for v in range(4):
            before=copy.deepcopy((rooms,requests))
            try:
                a=allocate(rooms,requests,v)
                # check positive placement also satisfies accessible room requirement
                ok=expected is not None and len(a)==expected and audit(rooms,requests,a) and before==(rooms,requests)
                outputs.append(dict(version=v,assigned=a,count=len(a),pass_test=ok,unchanged=before==(rooms,requests)))
            except ValueError:
                outputs.append(dict(version=v,assigned=None,count=None,pass_test=expected is None,unchanged=before==(rooms,requests)))
        results.append(dict(id=id,phase=phase,description=desc,rooms=rooms,requests=requests,expected_count=expected,expected_disposition='reject batch' if expected is None else 'allocate max feasible count',outputs=outputs))
    return dict(author='ChatGPT (OpenAI)',synthetic=True,independent_review=False,results=results,summary=[dict(version=v,passed=sum(x['outputs'][v]['pass_test'] for x in results),total=len(results),nominal_passed=sum(x['outputs'][v]['pass_test'] for x in results if x['phase']=='nominal'),source_unchanged=all(x['outputs'][v]['unchanged'] for x in results)) for v in range(4)])
if __name__=='__main__':
    data=run(); path=Path(__file__).with_name('OAL_Development_Methodology_Simulation_Results_ChatGPT_v0.1.json');path.write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data['summary'],indent=2)); print('\n'.join(x['id']+' '+''.join('P' if y['pass_test'] else 'F' for y in x['outputs']) for x in data['results']))
