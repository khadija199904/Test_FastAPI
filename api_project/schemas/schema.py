from pydantic import BaseModel

class add_book(BaseModel):
    title : str
    author : str



