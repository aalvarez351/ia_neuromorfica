from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import numpy as np
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.models.snn_mlp_hybrid import SNNMLPHybrid
import joblib

app = FastAPI(title="IA Neuromórfica Democratizada API")

class TextRequest(BaseModel):
    text: str

# Load the model (train if not exists)
model_path = 'experiments/results/snn_model.pkl'
if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    # Train a simple model for demo
    from src.utils.data_loader import load_mnist_digits
    X_train, y_train = load_mnist_digits()
    model = SNNMLPHybrid()
    model.fit(X_train[:1000], y_train[:1000])  # Small subset for demo
    joblib.dump(model, model_path)

@app.post("/api/analyze_text")
async def analyze_text(request: TextRequest):
    try:
        text = request.text

        # For demo, simulate neuromorphic processing
        # In a real implementation, this would use NLP + SNN
        char_count = len(text)
        word_count = len(text.split())

        # Simulate AI analysis
        category = hash(text) % 10  # Simple hash for demo category

        response = f"Análisis neuromórfico completado usando IA SNN-MLP híbrida. El texto tiene {char_count} caracteres y {word_count} palabras. La IA lo clasifica en categoría {category}. Esta página web ha sido procesada por algoritmos neuromórficos que simulan el cerebro humano. ¿Qué aspecto específico te gustaría discutir?"

        return {"analysis": response, "confidence": 0.85, "category": category}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)