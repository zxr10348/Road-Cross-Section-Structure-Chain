"""Recompute micro node counts, strict-direction CS/13 and mean absolute LE."""
import argparse,csv,json
from pathlib import Path
import numpy as np
from metrics_core import normalize,counts,edit_distance,metrics
HERE=Path(__file__).resolve().parent
METRICS=['Node P','Node R','Node F1','CS','LE']
def read_csv(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write_csv(p,rows):
    with Path(p).open('x',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def recompute(source,gt_dir):
    output=[];seen=set();reference={}
    for r in read_csv(source):
        i=r['image_id'];key=(r['method'],i)
        if key in seen:raise ValueError('Duplicate method/image record')
        seen.add(key)
        gt=normalize(json.loads((Path(gt_dir)/(i+'.json')).read_text(encoding='utf-8'))['final_chain'])
        if normalize(r['gt_chain'])!=gt:raise ValueError('GT mismatch: '+i)
        if i in reference and gt!=reference[i]:raise ValueError('Cross-method GT mismatch')
        reference[i]=gt;p=normalize(r['pred_chain']);tp,fp,fn=counts(p,gt);d=edit_distance(p,gt);cs=max(0,1-d/13);le=abs(len(p)-len(gt))
        for k,v in [('tp',tp),('fp',fp),('fn',fn),('chain_similarity',cs),('length_error',le)]:
            if k in r and abs(float(r[k])-v)>1e-9:raise ValueError('Saved metric mismatch: '+str(key)+' '+k)
        output.append(dict(method=r['method'],image_id=i,pred_chain=' - '.join(p),gt_chain=' - '.join(gt),tp=tp,fp=fp,fn=fn,chain_similarity=cs,length_error=le,edit_distance=d,pred_len=len(p),gt_len=len(gt)))
    names=list(dict.fromkeys(r['method'] for r in output));overall=[]
    for name in names:
        rr=[r for r in output if r['method']==name]
        if len(rr)!=110 or {r['image_id'] for r in rr}!=set(reference):raise ValueError('Expected aligned 110 images')
        arr=np.array([[r[k] for k in ['tp','fp','fn','chain_similarity','length_error']]+[1] for r in rr]);v=metrics(arr.sum(0))
        overall.append(dict(method=name,**dict(zip(METRICS,map(float,v)))))
    return output,overall
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--predictions',type=Path,default=HERE/'results/E7_2_per_sample.csv');ap.add_argument('--gt-dir',type=Path,default=HERE.parent/'Dataset/Evaluation110/structure_chains');ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    rr,overall=recompute(a.predictions,a.gt_dir);a.output.mkdir(parents=True,exist_ok=False);write_csv(a.output/'per_sample.csv',rr);write_csv(a.output/'overall.csv',overall);print(json.dumps(overall,indent=2))
if __name__=='__main__':main()
