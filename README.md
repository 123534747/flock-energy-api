# Urja Meter API

A FastAPI-based REST wrapper around the legacy Urja Meter Operations Portal.

## Features

- Login with session persistence
- Search meters
- Fetch meter details
- Fetch meter geo location
- Fetch energy readings
- Automatic session renewal
- Interactive Swagger documentation

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
BASE_URL=https://urja-ops.flockenergy.tech
EMAIL=your-email
PASSWORD=your-password
SESSION_TTL=3300
REQUEST_TIMEOUT=10
```

Run:

```bash
uvicorn app.main:app --reload
```

Swagger:

```
http://127.0.0.1:8000/docs
```

## Endpoints

- GET /health
- GET /meters/search
- GET /meters/{meter_id}
- GET /meters/{meter_id}/geo
- GET /meters/{meter_id}/energy
