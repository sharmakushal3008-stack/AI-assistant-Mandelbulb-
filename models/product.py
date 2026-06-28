from __future__ import annotations

from pydantic import BaseModel, Field


class Product(BaseModel):
    id: str
    name: str
    category: str
    brand: str
    price: float = Field(ge=0)
    rating: float = Field(ge=0, le=5)
    stock: int = Field(ge=0)
    description: str
    image_url: str

    @property
    def is_available(self) -> bool:
        return self.stock > 0

