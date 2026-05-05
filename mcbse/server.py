"""
MCBSE API Server
FastAPI wrapper for MCBSE engine
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
import uvicorn

from .engine import CognitiveEngine

app = FastAPI(
    title="MCBSE API",
    description=(
        "HTTP wrapper around the MCBSE reference scaffold. The underlying "
        "channels are heuristic — see RELEASE_STATUS.md."
    ),
    version="0.1.0"
)

# Global engine instance
engine = CognitiveEngine()


class ProcessRequest(BaseModel):
    input: str
    context: Optional[Dict[str, Any]] = None


class ProcessResponse(BaseModel):
    L1: Dict[str, float]
    L2: Dict[str, Any]
    L3: Dict[str, Any]
    timestamp: float


class RetrieveRequest(BaseModel):
    query: str
    min_resonance: float = 0.5
    items: List[Dict[str, Any]]


@app.get("/")
async def root():
    return {
        "name": "MCBSE API",
        "version": "0.1.0",
        "patent": "UK 2604079.0 (Pending)",
        "endpoints": ["/process", "/retrieve", "/channels/report"]
    }


@app.post("/process", response_model=ProcessResponse)
async def process(request: ProcessRequest):
    """Process input through MCBSE channels"""
    try:
        state = engine.process(request.input, request.context)
        return ProcessResponse(
            L1=state.L1,
            L2=state.L2,
            L3=state.L3,
            timestamp=state.timestamp
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/retrieve")
async def retrieve(request: RetrieveRequest):
    """Retrieve items by resonance matching"""
    matches = []
    
    for item in request.items:
        text = item.get('text', str(item))
        state = engine.process(text)
        
        if state.L1['resonance'] >= request.min_resonance:
            matches.append({
                'item': item,
                'resonance': state.L1['resonance'],
                'salience': state.L1['salience']
            })
    
    # Sort by resonance
    matches.sort(key=lambda x: x['resonance'], reverse=True)
    
    return {'matches': matches, 'total': len(matches)}


@app.get("/channels/report")
async def channel_report():
    """Get current channel state report"""
    return {'report': engine.get_channel_report()}


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {'status': 'healthy', 'engine': 'initialized'}


def main():
    """Run API server"""
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
