"""Small FastAPI web application for the promotion calculator."""
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .simulator import Inputs, simulate, sweep

STATIC = Path(__file__).parent / "static"
app = FastAPI(title="Retail Promotion Profitability Simulator")


class SimRequest(BaseModel):
    price: float
    cost: float
    baseline_units: float
    discount_pct: float
    fixed_cost: float = 0

    def to_inputs(self) -> Inputs:
        return Inputs(
            price=self.price,
            cost=self.cost,
            baseline_units=self.baseline_units,
            discount=self.discount_pct / 100,
            fixed_cost=self.fixed_cost,
        )


def calculate(function):
    try:
        return function()
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))


@app.post("/api/simulate")
def api_simulate(request: SimRequest):
    return calculate(lambda: simulate(request.to_inputs()))


@app.post("/api/sweep")
def api_sweep(request: SimRequest):
    return calculate(lambda: sweep(request.to_inputs()))


app.mount("/static", StaticFiles(directory=STATIC), name="static")


@app.get("/")
def home():
    return FileResponse(STATIC / "index.html")
