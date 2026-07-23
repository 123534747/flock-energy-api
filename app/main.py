from typing import Any
from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException

from app.client import (
    UrjaPortalClient,
    UrjaAuthError,
    UrjaNotFoundError,
)

app = FastAPI(
    title="Urja Meter API",
    version="1.0.0",
    description="REST wrapper for the legacy Urja Meter Portal",
)

client = UrjaPortalClient()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/meters/search")
def search_meters(q: str, page: int = 1):
    try:
        return client.search_meters(q, page)
    except UrjaAuthError as e:
        raise HTTPException(status_code=401, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/meters/{meter_id}")
def meter_details(meter_id: str):
    try:
        return client.get_meter_details(meter_id)
    except UrjaNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/meters/{meter_id}/geo")
def meter_geo(meter_id: str):
    try:
        return client.get_meter_geo(meter_id)
    except UrjaNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/meters/{meter_id}/energy")
def meter_energy(meter_id: str):
    try:
        return client.get_meter_energy(meter_id)
    except UrjaNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))