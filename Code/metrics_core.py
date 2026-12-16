"""Original evaluation definitions; no dataset paths."""
import collections,re
import numpy as np

CLASSES=['motorway','bicycle_lane','sidewalk','guardrail','isolation_strip','curb_stone','green_belt']

ALIASES={'road':'motorway','car_road':'motorway','vehicle_lane':'motorway','lane':'motorway','main_road':'motorway','bike_lane':'bicycle_lane','bicycle':'bicycle_lane','bicyclelane':'bicycle_lane','non_motorized_lane':'bicycle_lane','curb':'curb_stone','curbstone':'curb_stone','curb_stones':'curb_stone','kerb':'curb_stone','green':'green_belt','greenbelt':'green_belt','green_area':'green_belt','isolation':'isolation_strip','separator':'isolation_strip','separation_strip':'isolation_strip','guard':'guardrail','rail':'guardrail','guard_rail':'guardrail','side_walk':'sidewalk','marking':'lane_line'}

def natural(s):return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)',s)]

def normalize(chain):
    if isinstance(chain,str):
        sep=next((x for x in ['|',' - ',','] if x in chain),None)
        chain=chain.split(sep) if sep else [chain]
    if not isinstance(chain,list):return []
    result=[]
    for x in chain:
        if x is None:continue
        x=str(x).strip().lower().replace(' ','_').replace('-','_');x=ALIASES.get(x,x)
        if x=='lane_line':x='motorway'
        if x in CLASSES and (not result or result[-1]!=x):result.append(x)
    return result

def edit_distance(a,b):
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        cur=[i]
        for j,y in enumerate(b,1):cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))
        prev=cur
    return prev[-1]

def counts(a,b):
    a,b=collections.Counter(a),collections.Counter(b)
    tp=sum((a&b).values());return tp,sum(a.values())-tp,sum(b.values())-tp

def metrics(total):
    """Last axis: TP,FP,FN,sum_CS,sum_LE,n. P/R/F1/CS in percent."""
    x=np.asarray(total,dtype=float);tp,fp,fn,cs,le,n=np.moveaxis(x,-1,0)
    def div(a,b):return np.divide(a,b,out=np.zeros_like(a),where=b!=0)
    return np.stack([100*div(tp,tp+fp),100*div(tp,tp+fn),100*div(2*tp,2*tp+fp+fn),100*div(cs,n),div(le,n)],axis=-1)

def holm(p):
    p=np.asarray(p);order=np.argsort(p);result=np.empty(len(p))
    result[order]=np.minimum(1,np.maximum.accumulate(p[order]*(len(p)-np.arange(len(p)))))
    return result
