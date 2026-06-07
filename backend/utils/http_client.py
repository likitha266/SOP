import asyncio,random,httpx
class ResilientClient:
 def __init__(self,provider_name:str,base_delay:float=1.0,max_retries:int=3): self.provider_name=provider_name; self.base_delay=base_delay; self.max_retries=max_retries
 async def get(self,url:str,**kwargs)->dict:
  retry_after=None
  for a in range(self.max_retries+1):
   try:
    async with httpx.AsyncClient(timeout=20) as c: r=await c.get(url,**kwargs)
    retry_after=r.headers.get('Retry-After')
    if r.status_code==429 or r.status_code>=500:
     if a==self.max_retries: return {'error':f'HTTP {r.status_code}','provider':self.provider_name,'retry_after':retry_after}
     wait=float(retry_after or (self.base_delay*(2**a)+random.random())); print(f'Rate limited, waiting {wait:.2f}s'); await asyncio.sleep(wait); continue
    r.raise_for_status(); return r.json()
   except Exception as e:
    if a==self.max_retries: return {'error':str(e),'provider':self.provider_name,'retry_after':retry_after}
    await asyncio.sleep(self.base_delay*(2**a)+random.random())
  return {'error':'unknown failure','provider':self.provider_name,'retry_after':retry_after}
