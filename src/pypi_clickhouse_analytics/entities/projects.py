from pydantic import BaseModel


class ProjectMeta(BaseModel):
    name: str
    author: str
    author_email: str | None = None
    description: str
    home_page: str | None = None
    license: str
    requires_python: str