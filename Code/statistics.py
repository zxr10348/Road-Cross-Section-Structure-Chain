"""Scene-cluster bootstrap and paired permutation; predeclared E6/E7/E7_2 families."""
import argparse,json
from pathlib import Path
import numpy as np
from evaluate import read_csv,write_csv,recompute,METRICS,HERE
from metrics_core import metrics,holm,natural
def run(profile,output):
    cfg=json.loads((HERE/'config/statistics_profiles.json').read_text())[profile];rr,overall=recompute(HERE/'results'/f'{profile}_per_sample.csv',HERE.parent/'Dataset/Evaluation110/structure_chains')
    pairs=read_csv(HERE.parent/'Dataset/Evaluation110/scene_pairs.csv');pairs=sorted(pairs,key=lambda p:natural(p['scene_id']));assert len(pairs)==55
    names=[r['method'] for r in overall];proposed=names.index(cfg['proposed']);comparators=cfg.get('comparators',[n for n in names if n!=cfg['proposed']]);assert len(comparators)*2==cfg['family_size']
    all_ids=[i for p in pairs for i in [p['view_1'],p['view_2']]];assert len(set(all_ids))==110
    clusters=[]
    for name in names:
        lookup={r['image_id']:r for r in rr if r['method']==name};assert set(lookup)==set(all_ids)
        a=np.array([[lookup[i][k] for k in ['tp','fp','fn','chain_similarity','length_error']]+[1] for i in all_ids]).reshape(55,2,6).sum(1);clusters.append(a)
    clusters=np.array(clusters);point=metrics(clusters.sum(1));br,pr=[np.random.default_rng(s) for s in np.random.SeedSequence(cfg['seed']).spawn(2)]
    bi=br.integers(0,55,(cfg['resamples'],55),dtype=np.int32);sw=pr.integers(0,2,(cfg['permutations'],55),dtype=np.int8)
    boot=np.stack([metrics(x[bi].sum(1)) for x in clusters]);ci=[];diff=[];tests=[]
    for m,n in enumerate(names):
        for j,k in enumerate(METRICS):
            lo,hi=np.quantile(boot[m,:,j],[.025,.975]);ci.append(dict(method=n,metric=k,estimate=float(point[m,j]),lower_95=float(lo),upper_95=float(hi)))
    for n in comparators:
        m=names.index(n)
        for j,k in enumerate(METRICS):
            lo,hi=np.quantile(boot[proposed,:,j]-boot[m,:,j],[.025,.975]);diff.append(dict(comparison=cfg['proposed']+' - '+n,metric=k,difference=float(point[proposed,j]-point[m,j]),lower_95=float(lo),upper_95=float(hi)))
        a,b=clusters[proposed],clusters[m];shift=sw@(b-a);null=metrics(a.sum(0)+shift)-metrics(b.sum(0)-shift)
        for j in [2,3]:
            d=float(point[proposed,j]-point[m,j]);p=(int((abs(null[:,j])>=abs(d)-1e-12).sum())+1)/(cfg['permutations']+1)
            tests.append(dict(comparison=cfg['proposed']+' - '+n,metric=METRICS[j],difference=d,p_raw=p,p_holm=None,holm_family_size=cfg['family_size']))
    for r,p in zip(tests,holm([r['p_raw'] for r in tests])):r['p_holm']=float(p)
    output.mkdir(parents=True,exist_ok=False)
    for n,data in [('bootstrap_confidence_intervals.csv',ci),('paired_bootstrap_differences.csv',diff),('paired_significance_tests.csv',tests)]:write_csv(output/n,data)
    (output/'config.json').write_text(json.dumps(cfg,indent=2));return ci,tests
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--profile',choices=['E6','E7','E7_2'],default='E7_2');ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();run(a.profile,a.output)
