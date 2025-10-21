from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Car(BaseModel):
    make: str
    model: str
    year: int
    is_available: bool = True


# In-memory storage for car models
cars = []


@app.get("/")
def root():
    return {"message": "Welcome to the Car API"}


@app.post("/cars", response_model=list[Car])
def create_car(car: Car):
    cars.append(car)
    return cars


@app.get("/cars", response_model=list[Car])
def list_cars(limit: int = 5):
    """List available cars, with an optional limit."""
    return cars[0:limit]


@app.get("/cars/{car_id}", response_model=Car)
def get_car(car_id: int) -> Car:
    """Get a car by its index (car_id)."""
    if car_id < len(cars):
        return cars[car_id]
    else:
        raise HTTPException(status_code=404, detail=f"Car {car_id} not found")