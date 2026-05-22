from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

import yaml
import uvicorn


PORT = 33349

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


def safe_str(value) -> str:
    if value is None:
        return ""

    return str(value).strip()


def normalize_date(date_value) -> str:
    date_str = safe_str(date_value)

    if not date_str:
        return ""

    try:
        day, month = date_str.split(".")

        return f"{int(day):02d}.{int(month):02d}"

    except Exception:
        return date_str


def build_dot_style(color_value: str) -> str:
    color_str = safe_str(color_value)

    if not color_str:
        color_str = "white"

    colors = color_str.split("/")

    if len(colors) == 1:
        return f"background: {colors[0]};"

    return (
        "background: linear-gradient("
        "135deg, "
        f"{colors[0]} 0%, "
        f"{colors[0]} 50%, "
        f"{colors[1]} 50%, "
        f"{colors[1]} 100%"
        ");"
    )


def process_med(med: dict):
    medicine_name = safe_str(
        med.get("medicine")
    )

    if not medicine_name:
        return None

    return {
        "medicine": medicine_name,

        "dose": safe_str(
            med.get("dose")
        ),

        "time": safe_str(
            med.get("time")
        ),

        "date_start": normalize_date(
            med.get("date_start")
        ),

        "date_end": normalize_date(
            med.get("date_end")
        ),

        "dot_style": build_dot_style(
            med.get("color")
        )
    }


def load_data():
    with open("birds.yaml", "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    birds_result = []

    for bird in data.get("birds", []):

        bird_name = safe_str(
            bird.get("name")
        )

        if not bird_name:
            continue

        meds = []

        for med in bird.get("meds", []):
            processed = process_med(med)

            if processed:
                meds.append(processed)

        birds_result.append({
            "name": bird_name,
            "meds": meds
        })

    global_meds = []

    for med in data.get("global", []):
        processed = process_med(med)

        if processed:
            global_meds.append(processed)

    return {
        "birds": birds_result,
        "global": global_meds
    }


@app.get("/")
async def index(request: Request):
    data = load_data()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "birds": data["birds"],
            "global_meds": data["global"]
        }
    )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=PORT,
        reload=False
    )