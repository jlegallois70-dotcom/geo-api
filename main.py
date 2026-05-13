from fastapi import FastAPI

app = FastAPI()

@app.get("/generate")
def generate(topic: str):
    if "normandie" in topic.lower():
        return [
            {"nom": "Omaha Beach", "lat": 49.3889, "lon": -0.9911},
            {"nom": "Utah Beach", "lat": 49.4130, "lon": -1.1750},
            {"nom": "Sword Beach", "lat": 49.3300, "lon": -0.2700}
        ]
    
    return [
        {"nom": "Lieu inconnu", "lat": 48.0, "lon": 2.0}
    ]
