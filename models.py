"""
models.py
----------

Domain models used throughout the converter.

These classes intentionally contain only business data.
Parser-specific lookup tables are NOT stored here.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Option:
    name: str
    value: str


@dataclass
class Variant:
    sku: str
    title: str = ""
    barcode: str = ""
    price: Optional[float] = None
    compare_at_price: Optional[float] = None
    inventory_qty: int = 0
    inventory_policy: str = ""
    weight: float = 0.0
    weight_unit: str = ""
    allow_backorder: bool = False
    manage_inventory: bool = True
    images: List[str] = field(default_factory=list)
    options: List[Option] = field(default_factory=list)
    metadata: Dict[str, str] = field(default_factory=dict)


@dataclass
class Product:
    handle: str
    title: str = ""
    subtitle: str = ""
    description: str = ""
    status: str = "published"
    vendor: str = ""
    product_type: str = ""
    category: str = ""
    published: bool = True
    gift_card: bool = False
    discountable: bool = True
    thumbnail: Optional[str] = None
    images: List[str] = field(default_factory=list)
    variants: List[Variant] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, str] = field(default_factory=dict)
    seo_title: str = ""
    seo_description: str = ""


@dataclass
class ConverterStats:
    products: int = 0
    variants: int = 0
    product_images: int = 0
    variant_images: int = 0
    warnings: int = 0
    errors: int = 0
