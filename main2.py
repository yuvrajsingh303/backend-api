from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Yuvraj Singh Jhala API",
    description="A FastAPI project for player verification and ranking system",
    version="1.0.0"
)

# --- Models ---

class RoomRequest(BaseModel):
    uid: int
    name: str
    level: int

class PlayerInfoRequest(BaseModel):
    id: int
    name: str
    mobile_number: int

class RankingRequest(BaseModel):
    id: int
    name: str
    score: int
    level: int

# --- Routes ---

@app.get("/")
def home():
    return {"name": "Yuvraj Singh Jhala"}

@app.post("/ff")
def check_room_entry(data: RoomRequest):
    if data.uid > 30435 and data.level > 40:
        decision = "approved"
    else:
        decision = "not approved"
    
    return {
        "user_uid": data.uid,
        "entry": decision
    }

@app.post("/info")
def get_player_info(data: PlayerInfoRequest):
    if data.id > 10 and data.mobile_number > 1000:
        status = "Pro, old player"
    else:
        status = "Noob, new player"
        
    return {
        "uid": data.id,
        "information": status,
        "developer": "Yuvraj Singh Jhala"
    }

@app.post("/players")
def get_player_ranking(data: RankingRequest):
    if data.score >= 100 and data.level >= 10:
        rank = "Legend"
    elif data.score >= 50 or data.level >= 5:
        rank = "Pro"
    else:
        rank = "Beginner"

    return {
        "name": data.name,
        "result": rank
    }
