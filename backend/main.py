from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import logging

from langchain_core.messages import HumanMessage
from agents import super_agent_graph

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Industrial Supervisor Multi-Agent API")

# Add CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Super Agent Backend is running."}

@app.post("/chat", response_model=ChatResponse)
def handle_chat(request: ChatRequest):
    logger.info(f"Received query: {request.message}")
    
    # Initialize state with human message
    initial_state = {
        "messages": [HumanMessage(content=request.message)],
        "next_step": "super_agent"
    }

    try:
        # Invoke graph
        result = super_agent_graph.invoke(initial_state)
        # return the last message content
        final_message = result['messages'][-1].content
        return ChatResponse(response=final_message)
    except Exception as e:
        logger.error(f"Agent error: {e}")
        return ChatResponse(response=f"Error processing your request: {str(e)}")

if __name__ == "__main__":
    logger.info("Starting up FastAPI Server on port 8000...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
