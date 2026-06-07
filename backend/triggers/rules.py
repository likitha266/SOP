import json,operator,uuid
from datetime import datetime,timedelta,timezone
from pathlib import Path
OPS={'>':operator.gt,'<':operator.lt,'>=':operator.ge,'<=':operator.le,'==':operator.eq}
def load_rules(): return json.loads(Path(__file__).with_name('rules.json').read_text(encoding='utf-8'))
def evaluate_all(metrics:dict):
 now=datetime.now(timezone.utc); out=[]
 for r in load_rules():
  k=r['metric_key']
  if k in metrics and OPS[r['comparator']](float(metrics[k]),float(r['threshold'])):
   due=now+timedelta(hours=int(r['sla_hours']))
   out.append({'id':str(uuid.uuid5(uuid.NAMESPACE_URL,f"{r['rule_id']}:{now.date()}:{metrics[k]}")),'rule_id':r['rule_id'],'sop_id':r['sop_id'],'sop_name':r['sop_name'],'assignee':r['assignee'],'sla_hours':r['sla_hours'],'triggered_by':{'metric_key':k,'current_value':metrics[k],'comparator':r['comparator'],'threshold':r['threshold']},'triggered_at':now.isoformat(),'sla_deadline':due.isoformat(),'status':'Pending','source_endpoint':r['source_endpoint'],'description':r['description']})
 return out
