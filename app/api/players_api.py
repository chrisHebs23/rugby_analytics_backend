from fastapi import APIRouter
from ..db import supabase

router = APIRouter()

@router.get("/players/{team_id}")
async def get_players(team_id: str):
    response = supabase.table("player").select("*").eq("team_id", team_id).execute()
    return response.data