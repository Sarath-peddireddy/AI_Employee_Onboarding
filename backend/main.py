from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sqlite3
import json
from datetime import datetime
import os
from openai import OpenAI
import pytesseract
from PIL import Image
import io
import PyPDF2
from dotenv import load_dotenv
import httpx

# Load environment variables
load_dotenv()

# Configure Tesseract OCR path
tesseract_path = os.getenv("TESSERACT_PATH")
if tesseract_path:
    pytesseract.pytesseract.pytesseract_cmd = tesseract_path

app = FastAPI()

# CORS
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DeepSeek client with environment variables
deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
deepseek_api_base = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com")

if not deepseek_api_key:
    raise ValueError("DEEPSEEK_API_KEY not found in .env file")

client = OpenAI(
    api_key=deepseek_api_key,
    base_url=deepseek_api_base,
    http_client=httpx.Client()
)

# Database setup
DB_PATH = os.getenv("DATABASE_PATH", "onboarding.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE,
        password TEXT,
        name TEXT,
        role TEXT,
        department TEXT,
        manager_id INTEGER,
        joining_date TEXT,
        status TEXT,
        created_at TEXT
    )''')
    
    # Documents table
    c.execute('''CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        doc_type TEXT,
        filename TEXT,
        extracted_data TEXT,
        status TEXT,
        uploaded_at TEXT
    )''')
    
    # Tasks table
    c.execute('''CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        title TEXT,
        description TEXT,
        category TEXT,
        status TEXT,
        due_date TEXT,
        created_at TEXT
    )''')
    
    # Chat history table
    c.execute('''CREATE TABLE IF NOT EXISTS chat_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        message TEXT,
        response TEXT,
        timestamp TEXT
    )''')
    
    # Insert demo data
    c.execute("SELECT COUNT(*) FROM users")
    if c.fetchone()[0] == 0:
        # Demo users
        demo_users = [
            ('hr@company.com', 'password', 'HR Admin', 'hr', 'Human Resources', None, '2024-01-01', 'active', datetime.now().isoformat()),
            ('manager@company.com', 'password', 'John Manager', 'manager', 'Engineering', None, '2024-01-01', 'active', datetime.now().isoformat()),
            ('newbie@company.com', 'password', 'Sarah Newbie', 'employee', 'Engineering', 2, '2024-02-01', 'onboarding', datetime.now().isoformat()),
        ]
        c.executemany("INSERT INTO users (email, password, name, role, department, manager_id, joining_date, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", demo_users)
    
    conn.commit()
    conn.close()

init_db()

# Models
class LoginRequest(BaseModel):
    email: str
    password: str

class ChatRequest(BaseModel):
    message: str
    user_id: int

class DocumentUpload(BaseModel):
    user_id: int
    doc_type: str

class TaskUpdate(BaseModel):
    task_id: int
    status: str

# Routes
@app.get("/")
def root():
    return {"message": "AI Onboarding Platform API"}

@app.post("/api/login")
def login(req: LoginRequest):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE email=? AND password=?", (req.email, req.password))
    user = c.fetchone()
    conn.close()
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    return {
        "id": user[0],
        "email": user[1],
        "name": user[3],
        "role": user[4],
        "department": user[5],
        "status": user[8]
    }

@app.get("/api/users/{user_id}")
def get_user(user_id: int):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE id=?", (user_id,))
    user = c.fetchone()
    conn.close()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "id": user[0],
        "email": user[1],
        "name": user[3],
        "role": user[4],
        "department": user[5],
        "joining_date": user[7],
        "status": user[8]
    }

@app.get("/api/tasks/{user_id}")
def get_tasks(user_id: int):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Generate tasks if none exist
    c.execute("SELECT COUNT(*) FROM tasks WHERE user_id=?", (user_id,))
    if c.fetchone()[0] == 0:
        # Get user info
        c.execute("SELECT name, department, role FROM users WHERE id=?", (user_id,))
        user_info = c.fetchone()
        
        if user_info:
            # Generate AI tasks
            try:
                response = client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[
                        {"role": "system", "content": "You are an HR onboarding assistant. Generate a JSON array of 8-10 onboarding tasks for a new employee. Each task should have: title, description, category (Documents/IT Setup/Training/Compliance/Team Integration), and relative due_days (1-30)."},
                        {"role": "user", "content": f"Generate onboarding tasks for {user_info[0]}, {user_info[2]} in {user_info[1]} department."}
                    ],
                    temperature=0.7,
                    max_tokens=1000
                )
                
                tasks_text = response.choices[0].message.content
                # Extract JSON from response
                start_idx = tasks_text.find('[')
                end_idx = tasks_text.rfind(']') + 1
                if start_idx != -1 and end_idx > start_idx:
                    tasks_json = json.loads(tasks_text[start_idx:end_idx])
                    
                    for task in tasks_json:
                        due_date = datetime.now()
                        c.execute(
                            "INSERT INTO tasks (user_id, title, description, category, status, due_date, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                            (user_id, task['title'], task['description'], task['category'], 'pending', due_date.isoformat(), datetime.now().isoformat())
                        )
                    conn.commit()
            except Exception as e:
                print(f"AI task generation failed: {e}")
                # Fallback tasks
                default_tasks = [
                    ("Upload ID Proof", "Upload Aadhaar or Passport", "Documents", "pending"),
                    ("Complete IT Setup", "Set up email and laptop", "IT Setup", "pending"),
                    ("Policy Acknowledgment", "Read and sign company policies", "Compliance", "pending"),
                    ("Team Introduction", "Meet your team members", "Team Integration", "pending"),
                ]
                for title, desc, cat, status in default_tasks:
                    c.execute(
                        "INSERT INTO tasks (user_id, title, description, category, status, due_date, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (user_id, title, desc, cat, status, datetime.now().isoformat(), datetime.now().isoformat())
                    )
                conn.commit()
    
    c.execute("SELECT * FROM tasks WHERE user_id=?", (user_id,))
    tasks = c.fetchall()
    conn.close()
    
    return [
        {
            "id": t[0],
            "title": t[2],
            "description": t[3],
            "category": t[4],
            "status": t[5],
            "due_date": t[6]
        }
        for t in tasks
    ]

@app.post("/api/tasks/update")
def update_task(req: TaskUpdate):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE tasks SET status=? WHERE id=?", (req.status, req.task_id))
    conn.commit()
    conn.close()
    return {"message": "Task updated"}

@app.post("/api/chat")
def chat(req: ChatRequest):
    try:
        # Get user context
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT name, department, role FROM users WHERE id=?", (req.user_id,))
        user = c.fetchone()
        
        # Generate AI response
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": f"You are a helpful HR onboarding assistant. The employee is {user[0]}, {user[2]} in {user[1]}. Answer their questions about onboarding, company policies, leave, IT setup, and general queries. Be concise and helpful."},
                {"role": "user", "content": req.message}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        answer = response.choices[0].message.content
        
        # Save chat history
        c.execute(
            "INSERT INTO chat_history (user_id, message, response, timestamp) VALUES (?, ?, ?, ?)",
            (req.user_id, req.message, answer, datetime.now().isoformat())
        )
        conn.commit()
        conn.close()
        
        return {"response": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat failed: {str(e)}")

@app.post("/api/documents/upload")
async def upload_document(file: UploadFile = File(...), user_id: int = 1, doc_type: str = "id_proof"):
    try:
        contents = await file.read()
        
        # OCR extraction
        extracted_text = ""
        try:
            if file.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                image = Image.open(io.BytesIO(contents))
                extracted_text = pytesseract.image_to_string(image)
            elif file.filename.lower().endswith('.pdf'):
                pdf_reader = PyPDF2.PdfReader(io.BytesIO(contents))
                for page in pdf_reader.pages:
                    extracted_text += page.extract_text()
        except Exception as e:
            extracted_text = f"OCR failed: {str(e)}"
        
        # Save to database
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            "INSERT INTO documents (user_id, doc_type, filename, extracted_data, status, uploaded_at) VALUES (?, ?, ?, ?, ?, ?)",
            (user_id, doc_type, file.filename, extracted_text, "uploaded", datetime.now().isoformat())
        )
        conn.commit()
        conn.close()
        
        return {
            "message": "Document uploaded successfully",
            "filename": file.filename,
            "extracted_data": extracted_text[:200]  # First 200 chars
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@app.get("/api/documents/{user_id}")
def get_documents(user_id: int):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM documents WHERE user_id=?", (user_id,))
    docs = c.fetchall()
    conn.close()
    
    return [
        {
            "id": d[0],
            "doc_type": d[2],
            "filename": d[3],
            "status": d[5],
            "uploaded_at": d[6]
        }
        for d in docs
    ]

@app.get("/api/dashboard/stats")
def dashboard_stats():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute("SELECT COUNT(*) FROM users WHERE status='onboarding'")
    active_onboarding = c.fetchone()[0]
    
    c.execute("SELECT COUNT(*) FROM tasks WHERE status='completed'")
    completed_tasks = c.fetchone()[0]
    
    c.execute("SELECT COUNT(*) FROM documents WHERE status='uploaded'")
    docs_uploaded = c.fetchone()[0]
    
    conn.close()
    
    return {
        "active_onboarding": active_onboarding,
        "completed_tasks": completed_tasks,
        "documents_uploaded": docs_uploaded
    }

@app.get("/api/users")
def get_all_users():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, name, email, department, role, status, joining_date FROM users WHERE role='employee' OR role='manager'")
    users = c.fetchall()
    conn.close()
    
    return [
        {
            "id": u[0],
            "name": u[1],
            "email": u[2],
            "department": u[3],
            "role": u[4],
            "status": u[5],
            "joining_date": u[6]
        }
        for u in users
    ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
