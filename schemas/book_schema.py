from pydantic import BaseModel

class Book(BaseModel):
    titulo: str
    autor: str
    ano_publicacao: int
    isbn: str
