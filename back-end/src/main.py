from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import src.models,src.schemas
from src.database import SessionLocal, engine
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import defer, joinedload, selectinload
from cachetools import TTLCache
from fastapi.encoders import jsonable_encoder
import os
from typing import Annotated

projects_cache = TTLCache(maxsize=1, ttl=1800)  # 30 minutes

# Create all tables in the database
#app.models.Base.metadata.create_all(bind=engine)

# Create the FastAPI application
app = FastAPI()

# Add CORS middleware to allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("NUXT_URL")],  # Webapp URL
    allow_credentials=True,
    allow_methods=["GET"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# READ - Get all publishers
@app.get("/publishers/", response_model=list[src.schemas.Publisher])
def read_publishers(db: Session = Depends(get_db)):
    
    publishers = db.query(src.models.Publisher).options(
        selectinload(src.models.Publisher.competitions)
    ).all()

    return publishers

# READ - Get all competitions
@app.get("/competitions/", response_model=list[src.schemas.Competition])
def read_competitions(db: Session = Depends(get_db)):

    competitions = (
        db.query(src.models.Competition)
        .options(
            # Pour améliorer les performances, on va charger toutes les tables nécessaires en 1 requête pour en mémoire aller tous chercher facilement
            selectinload(src.models.Competition.projects) # Charge tous les projets en 1 requête
            .joinedload(src.models.Project.company),       # Joint la compagnie
            selectinload(src.models.Competition.projects)
            .joinedload(src.models.Project.theme)         # Joint le thème
        )
        .all()
    )
    
    return competitions

# READ - Get all regions
@app.get("/regions/", response_model=list[src.schemas.Region])
def read_regions(db: Session = Depends(get_db)):
    regions = (
    db.query(src.models.Region)
    .options(
        selectinload(src.models.Region.deps)
        .joinedload(src.models.Department.projects)
        .joinedload(src.models.Project.theme)
    )
    .all()
    )
    return regions

# READ - Get all departments
@app.get("/departments/", response_model=list[src.schemas.Department])
def read_departments(db: Session = Depends(get_db)):
    regions = (
    db.query(src.models.Department)
    .options(
        selectinload(src.models.Department.projects)
        .joinedload(src.models.Project.theme)
    )
    .all()
    )
    return regions

# READ - Get all company
@app.get("/companies/", response_model=list[src.schemas.Company])
def read_companies(db: Session = Depends(get_db)):
    companies = (db.query(src.models.Company)
                 .options(
                     selectinload(src.models.Company.projects)
                     .joinedload(src.models.Project.department)
                     .joinedload(src.models.Department.region)
                     ,
                     selectinload(src.models.Company.projects)
                     .joinedload(src.models.Project.theme)
                 )
                 .all())
    
    return companies

# READ - Get all projects with details
@app.get("/projects/", response_model=list[src.schemas.Project])
async def read_projects(
    filters: src.schemas.ProjectFilters = Depends(),
    db: Session = Depends(get_db)
    ): # Filters schemas and Response schemas must be separated !!!
    
    projects = db.query(src.models.Project).options(
        selectinload(src.models.Project.theme),
        selectinload(src.models.Project.company),
        selectinload(src.models.Project.department)
        .joinedload(src.models.Department.region),
        selectinload(src.models.Project.competition)
    )

    # Add filters
    if filters.begin_year is not None:
        projects = projects.filter(
            src.models.Project.beginning_year >= filters.begin_year
        )
    
    if filters.ending_year is not None:
        projects = projects.filter(
            src.models.Project.ending_year <= filters.ending_year
        )

    if filters.vague is not None:
        projects = projects.filter(
        src.models.Project.vague == filters.vague
        ) 
    
    # Direct filters by id for the two params themes
    if filters.theme is not None:
          projects = projects.join(src.models.Project.theme).filter(
            src.models.Theme.theme.ilike(f"%{filters.theme}%")
          )

    if filters.gen_theme is not None:
          projects = projects.join(src.models.Project.theme).filter(
            src.models.Theme.general_theme.ilike(f"%{filters.gen_theme}%")
          )

    if filters.proj_name is not None:
        projects = projects.filter(
            src.models.Project.name.ilike(f"%{filters.proj_name}%")
        )

    if filters.comp_name is not None:
        projects = projects.join(src.models.Project.company).filter(
            src.models.Company.name.ilike(f"%{filters.comp_name}%")
        )
        
    projects_cache["projects"] =  [
    src.schemas.Project.model_validate(p).model_dump()
    for p in projects
    ] # Useful to not have the ORM objects results, permits to explore the data without having to recursing

    return projects.all()

# READ - Get all publishers
@app.get("/themes/", response_model=list[src.schemas.Theme])
async def read_themes(db: Session = Depends(get_db)):
    
    themes = db.query(src.models.Theme).options(
        selectinload(src.models.Theme.projects)
    ).all()

    return themes