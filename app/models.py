from pydantic import BaseModel
from typing import Optional, Any


class MeterSearchResult(BaseModel):
    meterId: str
    serialNo: Optional[str] = None
    make: Optional[str] = None
    phaseType: Optional[str] = None
    installStatus: Optional[str] = None
    dtCode: Optional[str] = None


class MeterGeo(BaseModel):
    latitude: float
    longitude: float


class EnergyReading(BaseModel):
    timestamp: str
    kwh: Optional[float] = None
    kvah: Optional[float] = None
    voltR: Optional[float] = None


class MeterDetails(BaseModel):
    details: dict[str, Any]