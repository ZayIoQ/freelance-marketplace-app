from pydantic import BaseModel, ConfigDict, Field
from typing import Annotated


class ItemBase(BaseModel):
    title: Annotated[str, Field(..., min_length=3, max_length=20)]
    price: Annotated[float, Field(..., title="robuxs", ge=0.0)]
    price_usdt: Annotated[float, Field(..., title="USDT", ge=0.0)]
    description: Annotated[str, Field(..., min_length=3, max_length=500)]
    image_url: str | None = None

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ItemResponse(ItemBase):
    model_config = ConfigDict(from_attributes=True)

class UserUpdate(BaseModel):
    username: Annotated[str, Field(None, min_length=3, max_length=15)]
    skin: Annotated[str, Field(None, min_length=3, max_length=10)]