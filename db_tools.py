import os
import aiohttp
from datetime import datetime
from pydantic import BaseModel, Field


class Tools:
    def __init__(self):
        pass

    # Add your custom tools using pure Python code here, make sure to add type hints and descriptions
    # If the admin turned on the tool sandbox (Monty), only standard modules such as json, re, math and
    # datetime can be imported, and http_request(method, url, params=None, headers=None, json=None, data=None)
    # is the way to reach the network. Remove the aiohttp weather example below in that case.

    async def execute_sql_query(self, db_path: str, query: str) -> list[dict]:
        """
        Executes a read-only SQL query against the specified database file path.
        This tool enforces read-only access to prevent data modification.
        """
        import sqlite3
        conn = None
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()

            # Enforce read-only constraint
            if not query.strip().upper().startswith("SELECT"):
                raise ValueError("Only SELECT queries are permitted for reading database information.")

            cursor.execute(query)
            rows = cursor.fetchall()
            columns = [description[0] for description in cursor.description]
            return [dict(zip(columns, row)) for row in rows]
        except sqlite3.Error as e:
            return [{"error": str(e)}]
        except Exception as e:
            return [{"error": str(e)}]
        finally:
            if conn:
                conn.close()
