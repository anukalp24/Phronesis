from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from agents.graph import graph
from database.database import chats
from langchain_core.messages import message_to_dict
async def getchats(request , chat_id):

    try:
        config = {"configurable" : {"thread_id" : chat_id}}
        result = graph.get_state(config)

        if not result or not result.values:
            return JSONResponse(
                status_code=404,
                content={"message": "Chat not found"}
            )

        chats = result.values.get("messages" , [])

        formatted_chats = [
            {
                "type": msg.type,
                "content": msg.content
            }
            for msg in chats
        ]
        

  
        return JSONResponse(
            status_code=200,
            content={
                "data": formatted_chats
            }
        )

    except Exception as error:
        print("ERROR:", repr(error))
        return JSONResponse(
            status_code=500,
            content={
                "message": "Internal server error"
            }
        )