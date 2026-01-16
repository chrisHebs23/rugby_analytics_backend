from typing import List, Optional
from fastapi import APIRouter
from pydantic import BaseModel
from ..db import supabase
from datetime import datetime

router = APIRouter()

class Team(BaseModel):
    id: int
    name: str
    created_at: datetime
    updated_at: Optional[datetime]
    

@router.get("/teams/", response_model=List[Team])
async def get_teams():
    response = supabase.table("team").select("*").execute()
    return response.data