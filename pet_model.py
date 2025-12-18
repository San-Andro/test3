from pydantic import BaseModel
from typing import List, Optional


class PetModel(BaseModel):
    id: int
    name: str
    category: Optional[dict] = None
    photoUrls: List[str]
    tags: Optional[List[dict]] = None
    status: str

    class Config:
        orm_mode = True