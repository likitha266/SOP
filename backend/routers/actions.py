from fastapi import APIRouter,HTTPException
from backend.cache import list_actions,update_action_status
router=APIRouter(prefix='/api/actions',tags=['actions'])
@router.get('')
async def actions(): return list_actions()
@router.patch('/{action_id}')
async def patch(action_id:str,payload:dict):
 a=update_action_status(action_id,payload.get('status','Done'))
 if not a: raise HTTPException(status_code=404,detail='Action not found')
 return a
