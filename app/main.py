from fastapi import FastAPI
from .db import supabase
from .api import team_api

app = FastAPI()

app.include_router(team_api.router)

