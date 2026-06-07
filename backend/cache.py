import json, os, sqlite3, time
from pathlib import Path
DB_PATH=Path(os.getenv('DATABASE_URL','sop_dashboard.db'))
def _conn():
 c=sqlite3.connect(DB_PATH); c.row_factory=sqlite3.Row; c.execute('CREATE TABLE IF NOT EXISTS cache (key TEXT PRIMARY KEY, value TEXT, expires_at REAL, updated_at REAL)'); c.execute('CREATE TABLE IF NOT EXISTS sop_actions (id TEXT PRIMARY KEY, sop_id TEXT, rule_id TEXT, triggered_at TEXT, sla_deadline TEXT, status TEXT, resolved_at TEXT, trello_card_url TEXT, payload TEXT)'); c.commit(); return c
def cache_set(key:str,value:dict,ttl_seconds:int):
 n=time.time(); c=_conn(); c.execute('REPLACE INTO cache VALUES (?,?,?,?)',(key,json.dumps(value),n+ttl_seconds,n)); c.commit(); c.close()
def cache_get(key:str)->dict|None:
 c=_conn(); r=c.execute('SELECT value FROM cache WHERE key=? AND expires_at>=?',(key,time.time())).fetchone(); c.close(); return json.loads(r['value']) if r else None
def cache_get_stale(key:str)->tuple[dict|None,bool]:
 c=_conn(); r=c.execute('SELECT value,expires_at FROM cache WHERE key=?',(key,)).fetchone(); c.close(); return (None,False) if not r else (json.loads(r['value']),r['expires_at']<time.time())
def cache_size()->int:
 c=_conn(); n=c.execute('SELECT COUNT(*) FROM cache').fetchone()[0]; c.close(); return int(n)
def cache_updated_at(key:str):
 c=_conn(); r=c.execute('SELECT updated_at FROM cache WHERE key=?',(key,)).fetchone(); c.close(); return r['updated_at'] if r else None
def upsert_action(a:dict):
 c=_conn(); c.execute('REPLACE INTO sop_actions VALUES (?,?,?,?,?,?,?,?,?)',(a['id'],a['sop_id'],a.get('rule_id'),a['triggered_at'],a['sla_deadline'],a.get('status','Pending'),a.get('resolved_at'),a.get('trello_card_url'),json.dumps(a))); c.commit(); c.close()
def list_actions():
 c=_conn(); rows=c.execute('SELECT payload FROM sop_actions ORDER BY sla_deadline ASC').fetchall(); c.close(); return [json.loads(r['payload']) for r in rows]
def update_action_status(i:str,status:str):
 from datetime import datetime, timezone
 a=next((x for x in list_actions() if x['id']==i),None)
 if not a: return None
 a['status']=status
 if status=='Done': a['resolved_at']=datetime.now(timezone.utc).isoformat()
 upsert_action(a); return a
