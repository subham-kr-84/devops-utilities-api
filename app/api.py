from fastapi import FastAPI     # importing FastAPI class
from routers import metrics, aws

app = FastAPI(
  title="Internal Devops Utilities API",
  description="This is an internal API utilities app for monitoring metrics, AWS usage, log analysis, etc.",
  version="1.0.0"
)

@app.get("/")
def hello():

  """
  This is a hello API, just for testing.
  
  """
  return {"message":"Hello Dosto, kaise ho!"}

app.include_router(metrics.router)
app.include_router(aws.router, prefix="/aws")