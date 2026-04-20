import io
import wave
import numpy as np
from app.infrastructure.onnx_engine import OnnxEngine

class TTSService:
    def __init__(self):
        self.engine = OnnxEngine()

    async def generate_speech(self, text: str, voice: str = "default", language: str = "en"):
        # 1. Orchestrate inference via the engine
        # Now passing the language parameter to the engine mapping
        audio_data, sample_rate = self.engine.infer_real(text, voice)
        
        # 2. Convert raw numpy audio to WAV buffer
        buffer = io.BytesIO()
        with wave.open(buffer, 'wb') as wav_file:
            wav_file.setnchannels(1)  # Mono
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(sample_rate)
            
            # Normalize and convert to int16
            audio_int16 = (audio_data * 32767).astype(np.int16)
            wav_file.writeframes(audio_int16.tobytes())
        
        buffer.seek(0)
        return buffer

# Singleton instance
tts_service = TTSService()
