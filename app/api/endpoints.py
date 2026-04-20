from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.services.tts_service import TTSService

router = APIRouter()
tts_service = TTSService()

class TTSRequest(BaseModel):
    text: str
    voice: str = "default"

@router.post("/tts")
async def generate_tts(request: TTSRequest):
    if not request.text:
        raise HTTPException(status_code=400, detail="Text is required")
    
    try:
        audio_buffer = await tts_service.generate_speech(request.text, request.voice)
        return StreamingResponse(audio_buffer, media_type="audio/wav")
    except Exception as e:
        print(f"[API Error] {e}")
        raise HTTPException(status_code=500, detail="Internal Speech Generation Error")
