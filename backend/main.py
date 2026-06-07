import os
from fastapi import FastAPI,Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from backend.cache import cache_size,upsert_action
from backend.routers import public_apis,keyed_apis,scrapers,actions
from backend.scheduler import start_scheduler
from backend.triggers.rules import evaluate_all
load_dotenv(); app=FastAPI(title='ElevateBox SOP Operations Dashboard')
origins=['http://localhost:3000','http://127.0.0.1:3000','http://localhost:5173','http://127.0.0.1:5173',os.getenv('FRONTEND_ORIGIN','')]
app.add_middleware(CORSMiddleware,allow_origins=[o for o in origins if o],allow_credentials=True,allow_methods=['*'],allow_headers=['*'])
for r in [public_apis.router,keyed_apis.router,scrapers.router,actions.router]: app.include_router(r)
@app.on_event('startup')
async def startup(): start_scheduler()
@app.exception_handler(Exception)
async def global_error_handler(request:Request,exc:Exception): return JSONResponse(status_code=500,content={'error':str(exc),'stale_data':None})
@app.get('/health')
async def health(): return {'status':'ok','cache_size':cache_size()}
@app.get('/debug/trigger-429')
async def trigger_429(): return {'provider':'demo','error':'HTTP 429','stale_data':True,'retry_after':'60'}
async def create_sop_trello_card(t:dict)->str: return 'https://trello.com/c/demo-mode-sop-card' if not (os.getenv('TRELLO_API_KEY') and os.getenv('TRELLO_TOKEN') and os.getenv('TRELLO_SOP_LIST_ID')) else 'https://trello.com/c/configured-card-placeholder'
@app.post('/debug/simulate-trigger')
async def simulate_trigger():
 ts=evaluate_all({'equity_max_daily_change_pct':6.0})
 for x in ts: x['trello_card_url']=await create_sop_trello_card(x); upsert_action(x)
 return {'triggered':ts,'trello_card_url':ts[0]['trello_card_url'] if ts else None}

