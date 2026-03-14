from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Import agents
from agents.idea_agent import generate_concept
from agents.feature_agent import generate_features
from agents.ui_agent import generate_ui
from agents.architecture_agent import generate_architecture
from agents.code_agent import generate_code

app = FastAPI(title="Agentic App Creator")

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request format
class Idea(BaseModel):
    idea: str


# Root route
@app.get("/")
def home():
    return {"message": "Agentic App Creator API Running 🚀"}


# Main API
@app.post("/generate")
def generate(data: Idea):

    idea = data.idea

    # Agent 1 → Concept
    concept = generate_concept(idea)

    # Agent 2 → Features
    features = generate_features(concept)

    # Agent 3 → UI Screens
    ui = generate_ui(features)

    # Agent 4 → Architecture
    architecture = generate_architecture(features)

    # Agent 5 → Starter Code
    code = generate_code(architecture)

    return {
        "concept": concept,
        "features": features,
        "ui_screens": ui,
        "architecture": architecture,
        "starter_code": code
    }