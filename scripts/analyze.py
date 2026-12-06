import json,glob,os,sys,urllib.request,collections,datetime as dt
from zoneinfo import ZoneInfo
ROOT=os.environ.get('CW_ROOT',os.path.expanduser('~/.claude/projects'))
TZNAME=os.environ.get('CW_TZ','UTC'); ZH=ZoneInfo(TZNAME); UTC=dt.timezone.utc
WORK=os.environ.get('CW_WORK','work'); os.makedirs(WORK,exist_ok=True)
PF=os.path.join(WORK,'prices.json')
if not os.path.exists(PF):
    urllib.request.urlretrieve('https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json',PF)
prices=json.load(open(PF))
def parse(ts): return dt.datetime.fromisoformat(ts.replace('Z','+00:00'))
def proj(folder):
    home=os.path.expanduser('~').replace('/','-')
    n=folder[len(home):].lstrip('-') if folder.startswith(home) else folder
    return n or 'home (~)'
def tool_name(n):
    if n.startswith('mcp__'):
        s=n.split('__')[1]
        for p in ('claude_ai_','plugin_data_','plugin_'):
            if s.startswith(p): s=s[len(p):]
        return 'MCP '+s.replace('_',' ').title().replace('Supabase','Supabase')
    return n
msgs=[]            # (datetime, project, sessionId)
usage={}           # (id,reqId) -> (model, usage dict, dt, project)
tools=collections.Counter(); sessions=set()
for f in glob.glob(ROOT+'/*/*.jsonl'):
    pj=proj(os.path.basename(os.path.dirname(f)))
    for l in open(f):
        try:d=json.loads(l)
        except: continue
        t=d.get('type')
        if t not in('user','assistant') or not d.get('timestamp'): continue
        m=d.get('message') or {}
        c=m.get('content')
        if t=='user':
            if isinstance(c,list) and c and all(isinstance(b,dict) and b.get('type')=='tool_result' for b in c): continue
        ts=parse(d['timestamp']); sid=d.get('sessionId')
        msgs.append((ts,pj,sid)); sessions.add(sid)
        if t=='assistant':
            if isinstance(c,list):
                for b in c:
                    if isinstance(b,dict) and b.get('type')=='tool_use': tools[tool_name(b['name'])]+=1
            u=m.get('usage')
            if u:
                key=(m.get('id'),d.get('requestId'))
                if key==(None,None): key=('uuid',d.get('uuid'))
                prev=usage.get(key)
                # keep the final (largest output) snapshot of a streamed message
                if prev is None or (u.get('output_tokens',0) or 0)>=(prev[1].get('output_tokens',0) or 0):
                    usage[key]=(m.get('model'),u,ts,pj)
msgs.sort()
FIELDS=['input_tokens','output_tokens','cache_read_input_tokens','cache_creation_input_tokens']
tok=dict.fromkeys(FIELDS,0); bymodel={}
for (model,u,ts,pj) in usage.values():
    for k in FIELDS: tok[k]+=u.get(k,0) or 0
    bm=bymodel.setdefault(model,dict.fromkeys(FIELDS,0))
    for k in FIELDS: bm[k]+=u.get(k,0) or 0
def price(model):
    for k in (model,'anthropic/'+str(model)):
        if k in prices: return prices[k]
    return None
cost={}; unpriced=[]
for model,bm in bymodel.items():
    p=price(model)
    if not p or not p.get('input_cost_per_token'): unpriced.append((model,sum(bm.values()))); continue
    cost[model]=(bm['input_tokens']*p['input_cost_per_token']+bm['output_tokens']*p['output_cost_per_token']
      +bm['cache_read_input_tokens']*p.get('cache_read_input_token_cost',0)+bm['cache_creation_input_tokens']*p.get('cache_creation_input_token_cost',0))
perday=collections.Counter(m[0].astimezone(UTC).date().isoformat() for m in msgs)
perhour=[0]*24
for m in msgs: perhour[m[0].astimezone(ZH).hour]+=1
perproj=collections.Counter(m[1] for m in msgs)
days=sorted(perday); ds=[dt.date.fromisoformat(x) for x in days]
best=cur=1; bs=be=ds[0]; s0=ds[0]
for i in range(1,len(ds)):
    if (ds[i]-ds[i-1]).days==1: cur+=1
    else: cur=1; s0=ds[i]
    if cur>best: best=cur; bs,be=s0,ds[i]
# work blocks
blocks=[]; st=pv=msgs[0][0]; n=1
for m in msgs[1:]:
    if (m[0]-pv).total_seconds()<=1800: n+=1
    else: blocks.append((pv-st,st,pv,n)); st=m[0]; n=1
    pv=m[0]
blocks.append((pv-st,st,pv,n))
lb=max(blocks)
busy=max(perday.items(),key=lambda x:x[1])
first,last=msgs[0][0],msgs[-1][0]
out=dict(
 first=first.astimezone(UTC).date().isoformat(), last=last.astimezone(UTC).date().isoformat(),
 messages=len(msgs), sessions=len(sessions), tokens=tok, tokens_total=sum(tok.values()),
 cost_total=sum(cost.values()), cost_by_model=cost, tokens_by_model=bymodel, unpriced=unpriced,
 perday=[(d,perday[d]) for d in days], perhour=perhour, projects=perproj.most_common(), tools=tools.most_common(),
 streak=dict(days=best,start=bs.isoformat(),end=be.isoformat()), busiest=dict(date=busy[0],count=busy[1]),
 longest_block=dict(seconds=lb[0].total_seconds(),start=lb[1].astimezone(ZH).isoformat(),end=lb[2].astimezone(ZH).isoformat(),messages=lb[3]),
 tz=TZNAME, deduped_usage_entries=len(usage), active_days=len(days), n_blocks=len(blocks))
json.dump(out,open(os.path.join(WORK,'stats.json'),'w'),indent=1,default=str)
print('wrote',os.path.join(WORK,'stats.json'),'| messages',out['messages'],'| tokens',out['tokens_total'],'| est. cost $%.2f'%out['cost_total'])
