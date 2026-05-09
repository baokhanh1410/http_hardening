from fastapi import FastAPI, Request, Form, Response
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uuid

app = FastAPI()

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/login", response_class=HTMLResponse)
async def login(request: Request, username: str = Form(...), password: str = Form(...)):
    # Fake authentication logic
    if username and password:
        session_token = str(uuid.uuid4())
        
        response = templates.TemplateResponse("index.html", {
            "request": request, 
            "message": f"Login successful for {username}! Secure session cookie set."
        })
        
        # 3.3 Ensure the session cookie explicitly sets the secure=True and httponly=True flags.
        response.set_cookie(
            key="session_id",
            value=session_token,
            httponly=True,
            secure=True,
            samesite='lax'
        )
        return response
    
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "message": "Invalid login."
    })
