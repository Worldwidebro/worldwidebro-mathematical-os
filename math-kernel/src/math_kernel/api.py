import os,hmac
from fastapi import FastAPI,HTTPException,Header
from pydantic import BaseModel
from .kernel import execute,OPERATIONS
app=FastAPI(title="Mathematical OS")
class Request(BaseModel):
    operation:str
    arguments:dict
@app.get("/health")
def health(): return {"status":"up"}
@app.post("/v1/execute")
def run(req:Request,authorization:str=Header(default="")):
    token=os.environ.get("MATH_OS_API_TOKEN")
    if not token or not hmac.compare_digest(authorization,"Bearer "+token): raise HTTPException(401,"Unauthorized")
    try: return execute(req.operation,req.arguments)
    except (ValueError,TypeError,KeyError): raise HTTPException(422,"Invalid mathematical request")
