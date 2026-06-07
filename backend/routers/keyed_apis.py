from fastapi import APIRouter
from backend.providers.service import get_endpoint,get_group
router=APIRouter(prefix='/api/keyed',tags=['keyed'])
@router.get('')
async def all_items(): return await get_group('keyed')
@router.get('/{endpoint_id}')
async def one(endpoint_id:str): return await get_endpoint(endpoint_id.upper())
