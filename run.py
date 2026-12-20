"""Select parcels for a limited inspection belt from first fault signals."""
import argparse,json
from pathlib import Path

def sort(data,mode,k,latency):
    n=len(data['truth'])
    starts=[min([v for v in r if v is not None],default=9999) for r in data['truth']]
    signals=[min([v for v in r if v is not None],default=9999) for r in data[mode]]
    last=[-1]*n
    hits=sent=risk=0
    for now in range(16,129,16):
        waiting=[i for i in range(n) if signals[i]+latency<=now]
        waiting.sort(key=lambda i:(last[i],signals[i],i))
        chosen=waiting[:k]
        risk+=sum(t<=now for t in starts)
        hits+=sum(starts[i]<=now for i in chosen)
        sent+=len(chosen)
        for i in chosen:last[i]=now
    return hits,sent-hits,risk-hits

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--lanes',type=int,default=12)
    p.add_argument('--lag',type=int,default=0)
    a=p.parse_args()
    if min(a.lanes,a.lag)<0:p.error('negative capacity or lag')
    for dataset in ['drift','mixed']:
        d=json.loads(Path(__file__).with_name(dataset+'.json').read_text())
        for m in ['TabPFN','rule']:
            print(dataset,m,'flagged risk / unnecessary / missed risk',sort(d,m,a.lanes,a.lag))
