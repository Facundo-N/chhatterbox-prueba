import io
import soundfile as sf
from app.infrastructure.onnx_engine import OnnxEngine

class TTSService:
    def __init__(self):
        # We can move the repo name to a config file later
        self.engine = OnnxEngine(model_repo="onnx-community/chatterbox-ONNX")

    async def generate_speech(self, text: str, voice: str):
        # Here we would implement business logic like:
        # - Text normalization
        # - Voice selection mapping
        # - Cache checks
        
        audio_data, sample_rate = self.engine.infer_mock(text)
        
        # Convert to WAV buffer
        buffer = io.BytesIO()
        sf.write(buffer, audio_data, sample_rate, format='WAV')
        buffer.seek(0)
        
        return buffer
