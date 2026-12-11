from fastapi import APIRouter, HTTPException
from services.aws_services import s3_services, ec2_services

router = APIRouter()

@router.get("/s3",status_code=200)
def aws_s3_services():
  try:
    s3_bucket = s3_services()
    return s3_bucket 

  except:
    raise HTTPException(
      status_code=500,
      detail="Internal server error"
    )

@router.get("/ec2",status_code=200)
def aws_ec2_services():  
  try:
    ec2_instances = ec2_services()
    return ec2_instances 

  except:
    raise HTTPException(
      status_code=500,
      detail="Internal server error"
    )