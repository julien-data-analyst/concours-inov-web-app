from pydantic import BaseModel, ConfigDict
import datetime
from typing import Optional

# Base schema with common attributes
class PublisherBase(BaseModel):
    model_config = ConfigDict(from_attributes=True) # To not get the error of validation when serialize it
    name: str
    web_url: str = ""
    competitions_participated: list[int]

# Schema for reading/returning an item (includes id)
class Publisher(PublisherBase):
    id: int

    class Config:
        from_attributes = True

# Base schema with common attributes
class CompetitionBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    web_url: str = ""
    pdf_url: str = ""
    parution: datetime.datetime

# Schema for reading/returning an item (includes id)
class Competition(CompetitionBase):
    vague: int
    project_count: int
    description: str = ""
    presentation: str=""
    themes: list[str]
    companies: list[str]

    class Config:
        from_attributes = True

# Base schema with common attributes
class RegionBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str

# Schema for reading/returning an item (includes id)
class Region(RegionBase):
    listdeps: list
    project_count: int
    vague_participated: list[int]
    themes: list
    themes_gen: list

    class Config:
        from_attributes = True

# Base schema with common attributes
class ThemeBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    theme: str
    general_theme: str

# Schema for reading/returning an item (includes id)
class Theme(ThemeBase):
    project_count: int
    
    class Config:
        from_attributes = True

# Base schema with common attributes
class DepartmentBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
    dep_number: str

# Schema for reading/returning an item (includes id)
class Department(DepartmentBase):
    id: int
    project_count: int
    vague_participated: list[int]
    themes: list
    themes_gen: list
    
    class Config:
        from_attributes = True

# Base schema with common attributes
class CompanyBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
    activity: str

# Base schema with common attributes
class ProjectBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
    pdf_page: int
    vague: int
    description: Optional[str] = None
    project_amount: Optional[int] = None
    project_allowance: Optional[int] = None
    beginning_year: Optional[int] = None
    ending_year: Optional[int] = None
    month_dury: Optional[int] = None
    
# Schema for reading/returning an item (includes id)
class Project(ProjectBase):
    id: int
    theme: ThemeBase
    company: CompanyBase
    dict_regions_deps: dict
    competition: CompetitionBase
    
    class Config:
        from_attributes = True

# Schema for reading/returning an item (includes id)
class Company(CompanyBase):
    regions_dep_list: dict
    themes_list: list
    projects: list[Project]
    
    class Config:
        from_attributes = True

# Schema for filtering projects 
class ProjectFilters(BaseModel):
    proj_name: Optional[str] = None
    begin_year: Optional[int] = None
    ending_year: Optional[int] = None
    vague: Optional[int] = None
    gen_theme: Optional[str] = None
    theme: Optional[str] = None
    comp_name: Optional[str] = None