import asyncio,time,yaml
from pathlib import Path
from urllib.robotparser import RobotFileParser
from backend.utils.http_client import ResilientClient
ROBOTS_CACHE={}
class BaseScraper:
 def __init__(self,config_path:str): self.config_path=Path(config_path); self.config=yaml.safe_load(self.config_path.read_text(encoding='utf-8')); self.client=ResilientClient(self.config['name'])
 async def robots_allowed(self,url:str):
  ru=self.config['robots_txt_url']; now=time.time(); c=ROBOTS_CACHE.get(ru)
  if c and now-c['updated_at']<86400: return c['allowed']
  p=RobotFileParser(ru); p.read(); allowed=p.can_fetch(self.config['user_agent'],url) and bool(self.config.get('robots_txt_allowed',True)); ROBOTS_CACHE[ru]={'allowed':allowed,'updated_at':now,'robots_txt_url':ru}; return allowed
 async def fetch(self,url:str):
  if not self.config.get('enabled',True): return {'disabled':True,'message':'Scraper disabled by config'}
  if not await self.robots_allowed(url): return {'error':'robots.txt disallows this fetch'}
  await asyncio.sleep(float(self.config.get('rate_limit_seconds',2))); return await self.client.get(url,headers={'User-Agent':self.config['user_agent']})
