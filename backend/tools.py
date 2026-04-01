import requests
import json
from langchain.tools import tool
from typing import Optional
import logging
from database import fetch_coldroom_data, fetch_refinery_data

logger = logging.getLogger(__name__)

HF_COLDROOM_URL = "https://zaheer140-newanomly.hf.space/predict"
HF_TANK_1_6_URL = "https://zaheer140-tank-lstm.hf.space/predict"
HF_TANK_7_13_URL = "https://zaheer140-tank-lstm-7-13.hf.space/predict"

def call_hf_endpoint(url: str, payload: dict) -> dict:
    try:
        # In case the HF space takes time, add a timeout
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logger.error(f"Error calling {url}: {e}")
        return {"error": str(e)}

@tool
def check_coldroom_anomalies(coldroom_id: Optional[str] = None) -> str:
    """Checks the anomaly status for coldrooms. If coldroom_id is provided, filters for that specific room."""
    data = fetch_coldroom_data()
    if not data:
        return "No data found for the requested coldroom(s) in the database."
    
    logger.info(f"SUCCESS: Fetched {len(data)} rows of sensor data for Coldroom from Postgres DB. Sending to Hugging Face...")
    
    # HF endpoint takes list of json items
    result = call_hf_endpoint(HF_COLDROOM_URL, data)
    
    if "error" in result:
        return f"Failed to get prediction from model: {result['error']}"
        
    # N8N Logic Mimic: Filter HF prediction result by coldroom_id.
    # We assume 'result' is a list of predicted items.
    if coldroom_id and isinstance(result, list):
        filtered_result = [r for r in result if r.get("coldroom_name", "").lower() == coldroom_id.lower()]
        if filtered_result:
            result = filtered_result
    
    # Simple formatting of the result
    return f"Coldroom Analysis Result: {json.dumps(result, indent=2)}"

@tool
def check_refinery_tanks_1_to_6(tank_id: Optional[str] = None) -> str:
    """Checks anomaly status for physical refinery tanks 1 through 6. (e.g., physical_01 to physical_06)"""
    data = fetch_refinery_data()
    if not data:
         return "No data found for the requested tank(s) in the database."

    logger.info(f"SUCCESS: Fetched {len(data)} rows of sensor data for Refinery Tanks 1-6 from Postgres DB. Sending to Hugging Face...")

    result = call_hf_endpoint(HF_TANK_1_6_URL, data)

    if "error" in result:
        return f"Failed to get prediction from model: {result['error']}"
        
    # N8N Logic Mimic: Filter HF prediction result by tank_id.
    if tank_id and isinstance(result, list):
        filtered_result = [r for r in result if r.get("tank_id", "").lower() == tank_id.lower()]
        if filtered_result:
            result = filtered_result
    
    return f"Refinery Tanks 1-6 Analysis Result: {json.dumps(result, indent=2)}"

@tool
def check_refinery_tanks_7_to_13(tank_id: Optional[str] = None) -> str:
    """Checks anomaly status for physical refinery tanks 7 through 13. (e.g., physical_07 to physical_13)"""
    data = fetch_refinery_data()
    if not data:
         return "No data found for the requested tank(s) in the database."

    logger.info(f"SUCCESS: Fetched {len(data)} rows of sensor data for Refinery Tanks 7-13 from Postgres DB. Sending to Hugging Face...")

    result = call_hf_endpoint(HF_TANK_7_13_URL, data)

    if "error" in result:
        return f"Failed to get prediction from model: {result['error']}"
        
    # N8N Logic Mimic: Filter HF prediction result by tank_id.
    if tank_id and isinstance(result, list):
        filtered_result = [r for r in result if r.get("tank_id", "").lower() == tank_id.lower()]
        if filtered_result:
            result = filtered_result
    
    return f"Refinery Tanks 7-13 Analysis Result: {json.dumps(result, indent=2)}"
