import os
import psycopg2
from psycopg2.extras import RealDictCursor
import logging

logger = logging.getLogger(__name__)

POSTGRES_URI = os.getenv("POSTGRES_URI", "")

def get_db_connection():
    if not POSTGRES_URI:
        return None
    try:
        conn = psycopg2.connect(POSTGRES_URI, cursor_factory=RealDictCursor)
        return conn
    except Exception as e:
        logger.error(f"Failed to connect to DB: {e}")
        return None

def fetch_coldroom_data():
    """Fetches coldroom data. Returns mocked data if no DB connected."""
    conn = get_db_connection()
    if not conn:
        logger.warning("No DB connected. Cannot fetch coldroom data.")
        return []

    query = """
        SELECT 
            a.name AS coldroom_name,
            (d.value->>'Temperature')::float AS temperature,
            (d.value->>'Humidity')::float AS humidity,
            (d.value->>'Timestamp')::timestamp AS sensor_timestamp,
            d.timestamp AS db_timestamp
        FROM asset_datapoint d
        JOIN asset a ON d.entity_id = a.id
        WHERE d.entity_id IN (
            '1zT8DEEVLGvl8nUxaLL0W8', '5uhvZaKF94qAupKL1H8Vm1',
            '5rsuXBEAO4FRILtQKEPUNV', '4wpAc9iS6UsEiX6oJuvpDC',
            '4SA19NMdneRLOc0p9UUXfT', '5yeZ8X3xlpurMQ53WA9MOV',
            '7VQugAzZEx3Rdj1Dm07ofQ', '3IC18zO8okOcVDWcQ3UAjj',
            '2K03aJIUXF62nR5lZ73N2J', '4AGgJSPtDhEvAwZBFDO977',
            '4XqB7d4bMAmvXFhbj03UGd'
        )
        AND d.timestamp >= NOW() - INTERVAL '3 hours'
        AND d.attribute_name = 'data'
    """
    params = []
    
    query += " ORDER BY a.name, d.timestamp DESC"

    try:
        with conn.cursor() as cur:
            cur.execute(query, tuple(params))
            results = cur.fetchall()
            
            # Format python
            formatted_results = []
            for item in results:
                name = str(item.get("coldroom_name", "Unknown")).replace(" ", "").lower()
                
                # Exclude any untrained models to avoid polluting the Hugging Face array
                valid_coldrooms = ["coldroom1", "coldroom2", "coldroom3", "coldroom4", "coldroom6", "coldroom7", "coldroom8", "coldroom9"]
                if name not in valid_coldrooms:
                    continue
                    
                formatted_results.append({
                    "coldroom_name": name,
                    "temperature": float(item.get("temperature") if item.get("temperature") is not None else 0.0),
                    "humidity": float(item.get("humidity") if item.get("humidity") is not None else 0.0),
                    "sensor_timestamp": str(item.get("sensor_timestamp"))
                })
            return formatted_results
    except Exception as e:
        logger.error(f"Error fetching coldroom data: {e}")
        return []
    finally:
        conn.close()

def fetch_refinery_data():
    """Fetches physical refinery tank data."""
    conn = get_db_connection()
    if not conn:
        logger.warning("No DB connected. Cannot fetch refinery data.")
        return []

    query = """
        SELECT 
            a.name AS tank_id,
            (d.value->>'TankOilLevelInFeet001')::float AS level_feet,
            (d.value->>'Timestamp')::timestamp AS sensor_timestamp,
            d.timestamp AS db_timestamp
        FROM asset_datapoint d
        JOIN asset a ON d.entity_id = a.id
        WHERE d.entity_id IN (
            '2TV1OLqZSv5JwIEHomeRR1', '6UXHYoFE9as4nc25HA72AN',
            '5UwgGOBQ8VqdVZO37E1ci8', '2H7Gj65gRcLS1V6OTq72Hk',
            '7BKD81c3z8gKpGZt5bIc87', '2pd9BV69qYHsnoyiAAqJmX',
            '50Y5udYfIWJWLEbduASYwT', '6tUKaWyipyL8MfjaTntrSH',
            '6UrAIw3WfeBmCn7yYgHGKR', '64G6XlehtAyuhFP6U5V9iB',
            '7gmxORynTjM8Lmp4DDtZSP', '4la3XSG9sUisBdczxxjYLv'
        )
        AND d.timestamp >= NOW() - INTERVAL '1 hour'
        AND d.attribute_name = 'data'
        ORDER BY a.name, d.timestamp DESC
    """
    try:
        with conn.cursor() as cur:
            cur.execute(query)
            results = cur.fetchall()
            
            import re
            formatted_results = []
            for item in results:
                raw_tid = str(item.get("tank_id", "Unknown")).strip().lower()
                tid = re.sub(r'([a-z])([0-9])', r'\1_\2', raw_tid)
                # n8n code standardizes like physical_7 -> physical_07
                tid = re.sub(r'physical_(\d)$', r'physical_0\1', tid)

                formatted_results.append({
                    "tank_id": tid,
                    "level_feet": float(item.get("level_feet") if item.get("level_feet") is not None else 0.0),
                    "sensor_timestamp": str(item.get("sensor_timestamp"))
                })
            return formatted_results
    except Exception as e:
        logger.error(f"Error fetching refinery data: {e}")
        return []
    finally:
        conn.close()
