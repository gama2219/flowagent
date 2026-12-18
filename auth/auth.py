from langgraph_sdk import Auth
from supabase import create_client, Client
import asyncio
import os


auth=Auth()


@auth.authenticate
async def authenticate_request(authorization:str,headers:dict[bytes, bytes])->Auth.types.MinimalUserDict:

    pass


