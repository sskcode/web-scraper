from dataclasses import dataclass
from typing import Optional

@dataclass
class Product:
    name: str
    price: str
    currency: str = "LKR"
    url: Optional[str] = None
    image: Optional[str] = None
    specs: Optional[dict] = None
    source: str = ""
