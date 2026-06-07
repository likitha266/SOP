from apscheduler.schedulers.asyncio import AsyncIOScheduler
from backend.providers.definitions import ENDPOINTS
from backend.providers.service import get_endpoint
scheduler=AsyncIOScheduler()
def start_scheduler():
 if scheduler.running: return
 for e in ENDPOINTS: scheduler.add_job(get_endpoint,'interval',seconds=max(int(e['ttl']),60),args=[e['id']],id=f"refresh_{e['id']}",replace_existing=True)
 scheduler.start()
