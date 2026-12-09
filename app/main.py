from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

from app import data
from app.models import HealthResponse, RoutineResponse

app = FastAPI(title="Class Routine API")

ALL_DAYS = ["saturday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday"]


@app.get("/routine", response_model=RoutineResponse, response_model_exclude_none=True)
def get_routine(day: Optional[str] = Query(None, description="Weekday name, case-insensitive")):
    if day is None or not day.strip():
        raise HTTPException(
            status_code=400,
            detail="Missing 'day' query parameter. Use one of: " + ", ".join(ALL_DAYS),
        )

    key = day.strip().lower()
    if key not in ALL_DAYS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid day '{day}'. Use one of: " + ", ".join(ALL_DAYS),
        )

    label = key.capitalize()

    if key in data.NO_CLASS_DAYS:
        return {"day": label, "message": "No classes today! Enjoy", "classes": []}

    if not data.WEEKLY_ROUTINE or key not in data.WEEKLY_ROUTINE:
        raise HTTPException(status_code=503, detail="Routine data is not available")

    return {"day": label, "classes": data.WEEKLY_ROUTINE[key]}


@app.get("/health", response_model=HealthResponse)
def health():
    if not data.WEEKLY_ROUTINE:
        return JSONResponse(status_code=503, content={"status": "not found"})
    return {"status": "ok"}
