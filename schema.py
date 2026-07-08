from pydantic import BaseModel,Field,ConfigDict

class CreateSlot(BaseModel):
    slot_code:str = Field(...)
    zone_name:str = Field(...)
    max_weight:int = Field(...,gt=0)


class Response(BaseModel):
    id:int
    slot_code:str
    zone_name:str
    max_weight:int
    is_available:bool
    class config():
        model_config = ConfigDict(from_attributes=True)
