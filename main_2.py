from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import os, json
from datetime import datetime

app = FastAPI()

@app.get("/join-us", response_class=HTMLResponse)
def join_us_page():
    # client/join-us.html 파일을 읽어서 그대로 반환
    file_path = os.path.join("client", "join-us.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

@app.post("/join")
def join_submit(
    name: str = Form(...),
    address: str = Form(...),
    phone: str = Form(...),
    email: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
):
    data = {
        "name": name,
        "address": address,
        "phone": phone,
        "email": email,
        "age": age,
        "gender": gender,
        "received_at": datetime.now().isoformat(timespec="seconds"),
    }

    # (1) 터미널 출력
    print("✅ join data:", data)

    # (2) 파일 저장 (data 폴더에 json으로)
    os.makedirs("data", exist_ok=True)
    filename = f"join_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    save_path = os.path.join("data", filename)
    with open(save_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return {"ok": True, "saved": save_path, "data": data}