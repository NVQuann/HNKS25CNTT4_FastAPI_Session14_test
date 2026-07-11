from sqlalchemy.orm import Session
from model import TeamModel


def get_all_teams(db: Session):
    return db.query(TeamModel).all()


def get_team_by_id(db: Session, team_id: int):
    return db.query(TeamModel).filter(TeamModel.id == team_id).first()


def create_team(db: Session, team):
    new_team = TeamModel(
        country_name=team.country_name,
        coach_name=team.coach_name,
        group_name=team.group_name,
        points=team.points
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return new_team


def update_team(db: Session, team_id: int, team):

    db_team = get_team_by_id(db, team_id)

    if db_team is None:
        return None

    db_team.country_name = team.country_name
    db_team.coach_name = team.coach_name
    db_team.group_name = team.group_name
    db_team.points = team.points

    db.commit()
    db.refresh(db_team)

    return db_team


def delete_team(db: Session, team_id: int):

    db_team = get_team_by_id(db, team_id)

    if db_team is None:
        return False

    db.delete(db_team)
    db.commit()

    return True


def search_team(db: Session, keyword: str):

    return db.query(TeamModel).filter(TeamModel.group_name.like(f"%{keyword}%")).all()


def sort_team(db: Session, order: str):

    if order == "asc":
        return db.query(TeamModel).order_by(TeamModel.points.asc()).all()

    return db.query(TeamModel).order_by(TeamModel.points.desc()).all()