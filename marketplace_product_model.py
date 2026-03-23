from typing import List

from pydantic import BaseModel, Field

class MarketPlaceProductModel(BaseModel):

    titles: List[str] = Field(description="5 topics of Product title", min_length=5)
    content: str = Field(description="Product description")