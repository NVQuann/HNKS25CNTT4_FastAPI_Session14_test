from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import TeamCreate, TeamResponse
from model import TeamModel
import team_services

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "World Cup API is running"
    }


@app.get("/teams", response_model=list[TeamResponse])
def get_all(db: Session = Depends(get_db)):
    return team_services.get_all_teams(db)


@app.get("/teams/{team_id}", response_model=TeamResponse)
def get_team(team_id: int, db: Session = Depends(get_db)):

    team = team_services.get_team_by_id(db, team_id)

    if team is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return team


@app.post("/teams", response_model=TeamResponse)
def create(team: TeamCreate,
           db: Session = Depends(get_db)):
    return team_services.create_team(db, team)


@app.put("/teams/{team_id}",response_model=TeamResponse)
def update(team_id: int,
           team: TeamCreate,
           db: Session = Depends(get_db)):

    result = team_services.update_team(db,team_id,team)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return result


@app.delete("/teams/{team_id}")
def delete(team_id: int,
           db: Session = Depends(get_db)):

    result = team_services.delete_team(db,team_id)

    if result is False:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return {
        "message": "Delete successfully"
    }


@app.get("/teams/search",
         response_model=list[TeamResponse])
def search(group_name: str,
           db: Session = Depends(get_db)):

    return team_services.search_team(db,group_name)


@app.get("/teams/sort",
         response_model=list[TeamResponse])
def sort(order: str = "desc",
         db: Session = Depends(get_db)):

    return team_services.sort_team(db,order)