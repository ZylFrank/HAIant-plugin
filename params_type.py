from pydantic import BaseModel

class CreatePluginRequest(BaseModel):
    title: str
    description: str
    context: str
    version: str
    file_name: str
    secret: str

class DeletePluginRequest(BaseModel):
    id: int
    secret: str