from fastapi import APIRouter
from backend.providers.service import get_endpoint,get_group
from backend.scrapers.base_scraper import ROBOTS_CACHE
router=APIRouter(prefix='/api/scrapers',tags=['scrapers'])
@router.get('')
async def all_scrapers(): return await get_group('scrapers')
@router.get('/{endpoint_id}')
async def one(endpoint_id:str): return await get_endpoint(endpoint_id.upper())
@router.get('/debug/robots-cache')
async def robots_cache(): return ROBOTS_CACHE
