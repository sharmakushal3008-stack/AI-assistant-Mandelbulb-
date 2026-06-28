from __future__ import annotations

from pydantic import BaseModel, Field


class Order(BaseModel):
    order_id: str
    product_id: str
    quantity: int = Field(ge=1)
    status: str
    tracking_number: str
    expected_delivery: str
    customer_name: str
    shipping_address: str
    courier: str = "Standard Shipping"

