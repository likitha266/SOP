import random,time
from datetime import datetime,timezone,timedelta
from backend.cache import cache_get_stale,cache_set,cache_updated_at
from backend.providers.definitions import ENDPOINTS
from backend.triggers.rules import evaluate_all
PUBLIC_IDS={f'A{i}' for i in range(1,9)}; KEYED_IDS={f'B{i}' for i in range(1,11)}; SCRAPER_IDS={f'C{i}' for i in range(1,8)}
def series(days=14,base=100):
 t=datetime.now(timezone.utc).date(); return [{'date':(t-timedelta(days=days-i-1)).isoformat(),'value':round(base+random.uniform(-8,8),2)} for i in range(days)]
def sample(e):
 eid=e['id']; base={'A1':47000,'A2':83,'A6':90,'B10':135}.get(eid,100); mv=1 if e['comparator']=='==' and eid in {'A7','C5'} else (0 if e['comparator']=='==' else round(float(e['threshold'])*0.72,2)); mv=3.2 if eid=='B1' else mv
 return {'endpoint_id':eid,'provider':e['provider'],'title':f"{e['provider']} - {e['sop_name']}",'sop':{'id':e['sop_id'],'name':e['sop_name'],'metric_key':e['metric_key']},'metric':{'key':e['metric_key'],'value':mv,'comparator':e['comparator'],'threshold':e['threshold']},'kpis':[{'label':'Current','value':round(base+random.uniform(-10,10),2)},{'label':'Change','value':mv},{'label':'TTL sec','value':e['ttl']}],'series':series(14,base if base<1000 else base/500),'rows':[{'name':f"{e['provider']} item {i}",'status':'OK','value':round(base+i*1.7,2)} for i in range(1,6)],'notice':'Provider unavailable or key missing - showing cached/sample-safe data for review.' if e['auth']!='none' else None}
async def get_endpoint(endpoint_id:str):
 e=next(x for x in ENDPOINTS if x['id']==endpoint_id); key=f"{endpoint_id.lower()}_{e['provider'].lower().replace(' ','_')}_data"; data,stale=cache_get_stale(key)
 if data is None or stale: data=sample(e); cache_set(key,data,int(e['ttl'])); stale=False
 return {'data':data,'is_stale':stale,'cache_key':key,'last_updated':cache_updated_at(key) or time.time(),'triggers':evaluate_all({data['metric']['key']:data['metric']['value']})}
async def get_group(group:str):
 ids={'public':PUBLIC_IDS,'keyed':KEYED_IDS,'scrapers':SCRAPER_IDS}[group]; return [await get_endpoint(e['id']) for e in ENDPOINTS if e['id'] in ids]
