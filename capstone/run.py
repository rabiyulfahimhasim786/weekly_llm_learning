"""Starts the MCP server (port 8001) and the web API (port 8000).

Run: python -m capstone.run     then open http://127.0.0.1:8000
"""
import os
import socket
import subprocess
import sys
import time

import uvicorn

from capstone.config import MCP_PORT, jwt_secret


def port_open(port: int) -> bool:
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def main() -> None:
    jwt_secret()
    if port_open(MCP_PORT):
        raise SystemExit(f"Port {MCP_PORT} is already in use. Close the other program, or set MCP_PORT in .env.")
    server = subprocess.Popen([sys.executable, "-m", "capstone.mcp_server"])
    try:
        for _ in range(60):
            if port_open(MCP_PORT):
                break
            if server.poll() is not None:
                raise SystemExit("The MCP server stopped. Read its error above.")
            time.sleep(0.5)
        else:
            raise SystemExit("The MCP server did not start within 30 seconds.")
        uvicorn.run("capstone.main:app", host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", "8000")))
    finally:
        server.terminate()


if __name__ == "__main__":
    main()
