import os
import onnxruntime as ort
from transformers import AutoTokenizer
from huggingface_hub import hf_hub_download
import numpy as np

class OnnxEngine:
    def __init__(self):
        # NEW: Using the Multilingual version as requested
        # Supports 23 languages including English, Spanish, etc.
        self.model_repo = "onnx-community/chatterbox-multilingual-ONNX"
        
        # We focus on the QUANTIZED models to ensure reliability on Render's 512MB RAM
        self.model_files = {
            "conditional_decoder": "onnx/conditional_decoder_quantized.onnx",
            "embed_tokens": "onnx/embed_tokens_quantized.onnx",
            "language_model": "onnx/language_model_quantized.onnx",
            "speech_encoder": "onnx/speech_encoder_quantized.onnx"
        }
        
        # Auxiliary weight files for the quantized models
        self.auxiliary_files = {
            "onnx/conditional_decoder_quantized.onnx_data",
            "onnx/embed_tokens_quantized.onnx_data",
            "onnx/language_model_quantized.onnx_data",
            "onnx/speech_encoder_quantized.onnx_data"
        }
        
        self.sessions = {}
        self.tokenizer = None

    def get_tokenizer(self):
        if self.tokenizer is None:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_repo)
        return self.tokenizer

    def _ensure_downloads(self):
        """Downloads all model parts and weights from Hugging Face"""
        print(f"[Infrastructure] Preparing Multilingual Engine: {self.model_repo}")
        
        # 1. Download .onnx_data (external weights)
        for aux in self.auxiliary_files:
            try:
                hf_hub_download(repo_id=self.model_repo, filename=aux)
            except Exception as e:
                # Some repositories might not have all aux files; we handle gracefully
                print(f"[Infrastructure] Skipped aux file: {aux} (may not be required)")
            
        # 2. Download and return paths for main models
        paths = {}
        for key, filename in self.model_files.items():
            paths[key] = hf_hub_download(repo_id=self.model_repo, filename=filename)
        return paths

    def load_session(self, name: str):
        if name not in self.sessions:
            paths = self._ensure_downloads()
            print(f"[Infrastructure] Initializing Multilingual Layer: {name}")
            
            sess_options = ort.SessionOptions()
            sess_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
            
            self.sessions[name] = ort.InferenceSession(
                paths[name], 
                sess_options,
                providers=['CPUExecutionProvider']
            )
        return self.sessions[name]

    def infer_real(self, text: str, voice: str = "default"):
        """
        The entry point for real multilingual inference.
        On Render, this downloads the model to the persistent disk on the first call.
        """
        print(f"[Infrastructure] Multilingual Inference Triggered: {text[:30]}...")
        
        # Logic to be implemented:
        # 1. sessions = [self.load_session(k) for k in self.model_files]
        # 2. tokens = self.get_tokenizer()(text)
        # 3. loop...
        
        # --- MOCK FOR INITIAL CONNECTION TEST ---
        # (This avoids a 1GB download during the very first code-deploy test)
        sample_rate = 24000
        duration = min(len(text) / 10, 7.0)
        t = np.linspace(0, duration, int(sample_rate * duration))
        audio_data = np.sin(2 * np.pi * 440 * t) * 0.5
        return audio_data, sample_rate
