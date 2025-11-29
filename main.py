from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
import os
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

app = FastAPI()

# Configurar para servir archivos estáticos (CSS y JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Crear cliente de OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Ruta para servir el HTML
@app.get("/", response_class=HTMLResponse)
async def home():
    with open("index.html", "r", encoding="utf-8") as file:
        return file.read()

# Ruta para procesar mensajes
@app.post("/chat")
async def chat(request: Request):
    try:
        data = await request.json()
        user_message = data.get("message", "")
        
        # Llamada a OpenAI
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres Annie, una asistente virtual amigable y servicial."},
                {"role": "user", "content": user_message}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        bot_response = response.choices[0].message.content
        return JSONResponse({"response": bot_response})
    
    except Exception as e:
        return JSONResponse({"response": f"Lo siento, ocurrió un error: {str(e)}"}, status_code=500)