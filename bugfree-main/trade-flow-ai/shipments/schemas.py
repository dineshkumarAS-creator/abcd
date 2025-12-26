from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Incoterm(str, Enum):
    EXW = "EXW"
    FOB = "FOB"
    CIF = "CIF"
    DDP = "DDP"


class CargoType(str, Enum):
    FCL = "FCL"
    LCL = "LCL"
    AIR = "AIR"


class ShipmentCreate(BaseModel):
    origin_port: str = Field(..., min_length=2)
    destination_port: str = Field(..., min_length=2)
    incoterm: Incoterm = Incoterm.FOB
    cargo_type: CargoType = CargoType.FCL

    container_type: Optional[str] = None
    container_qty: int = Field(1, ge=1)

    goods_description: Optional[str] = None
    hs_code: Optional[str] = None

    gross_weight_kg: Optional[float] = Field(default=None, ge=0)
    net_weight_kg: Optional[float] = Field(default=None, ge=0)
    volume_cbm: Optional[float] = Field(default=None, ge=0)
    total_packages: Optional[int] = Field(default=None, ge=0)
    package_type: Optional[str] = None

    preferred_etd: Optional[datetime] = None
    preferred_eta: Optional[datetime] = None
    declared_value_usd: Optional[float] = Field(default=None, ge=0)
    insurance_required: bool = False
    special_instructions: Optional[str] = None


class ShipmentUpdate(BaseModel):
    origin_port: Optional[str] = None
    destination_port: Optional[str] = None

    incoterm: Optional[Incoterm] = None
    cargo_type: Optional[CargoType] = None

    container_type: Optional[str] = None
    container_qty: Optional[int] = Field(default=None, ge=1)

    goods_description: Optional[str] = None
    hs_code: Optional[str] = None

    gross_weight_kg: Optional[float] = Field(default=None, ge=0)
    net_weight_kg: Optional[float] = Field(default=None, ge=0)
    volume_cbm: Optional[float] = Field(default=None, ge=0)
    total_packages: Optional[int] = Field(default=None, ge=0)
    package_type: Optional[str] = None

    preferred_etd: Optional[datetime] = None
    preferred_eta: Optional[datetime] = None
    declared_value_usd: Optional[float] = Field(default=None, ge=0)
    insurance_required: Optional[bool] = None
    status: Optional[str] = None
