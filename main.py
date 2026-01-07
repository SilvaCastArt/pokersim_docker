from fastapi import FastAPI
from pokersim import run_simulation

app = FastAPI()

@app.get("/simulate")
def simulate(iterations: int = 10000, player_name: str = "Guest"):
    # 'iterations' and 'player_name' are now inputs from the user
    result = run_simulation(iterations)
    return {
        "message": f"Results for {player_name}",
        "iterations_requested": iterations,
        "results": result
    }