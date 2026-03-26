from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from fastapi import WebSocket, WebSocketDisconnect
from ws_connection_manager import ws_connection_manager
from starlette.websockets import WebSocketState


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_adlala(request: Request, db: Session):
    res = {}
    return res


async def websocket_ws_test(websocket: WebSocket, client_id: str):

    await ws_connection_manager.connect(websocket, client_id)
    try:
        # on_connect

        anounceenter = "person entered :" + " " + client_id

        await ws_connection_manager.broadcast(anounceenter)
        # on_message
        while True:

            msg = await ws_connection_manager.receive_text(client_id)

            on_msgg = "message recived is" + " " + msg + " " + "by" + " " + client_id

            await ws_connection_manager.broadcast(on_msgg)
    except WebSocketDisconnect:
        pass
    finally:
        ws_connection_manager.disconnect(client_id)

    res = {}
    return res
