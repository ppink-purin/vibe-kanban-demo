from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get('/api/health')
def health():
    return {'ok': True}

@app.post('/api/chat')
async def chat(req: Request):
    data = await req.json()
    msg = data.get('message', '')
    return JSONResponse({'reply': f'echo: {msg}'})