import string
from typing import List, Optional
from fastapi import APIRouter
from pydantic import BaseModel
from ..db import supabase
from datetime import datetime
from uuid import UUID

router = APIRouter()

class Team(BaseModel):
    id: UUID
    created_at: datetime
    updated_at: datetime
    name: str
    country: str
    emblem: str
    country_colors: dict
    country_flag: str
    team_details: Optional['TeamDetail'] = None

class TeamDetail(Team):
    id: UUID
    created_at: datetime
    updated_at: datetime
    world_cup_wins: int
    win_ratio: float
    ranking: int
    coach: Optional[str]
    team_id: UUID

@router.get("/teams/")
async def get_teams():
    response = supabase.table("team").select("*").execute()
    print(response)
    return response.data

@router.get("/teams/{team_id}")
async def get_team(team_id: str):
    team = supabase.table("team").select("*").eq("id", team_id).execute()
    team_details = supabase.table("team_details").select("*").eq("team_id", team_id).execute()
    
    if team.data and team_details.data:
        team.data[0]['team_details'] = team_details.data[0]
        return team.data[0]
    else:
        return {"message": "Team not found"}
    
    return team.data