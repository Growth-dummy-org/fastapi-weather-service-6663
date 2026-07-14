from pydantic import BaseModel


class Weather(BaseModel):
    id: int
    name: str
    done: bool = False
    archived: str | None = None
