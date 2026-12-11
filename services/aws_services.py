import boto3
from datetime import datetime, timezone, timedelta

def s3_services():

  s3 = boto3.client('s3')   #creating a client for s3 so that it can call api
  buckets = s3.list_buckets()["Buckets"]

  current_datetime = datetime.now(timezone.utc).astimezone()
  print(current_datetime)
  old_buckets = []
  new_buckets = []

  for bucket in buckets:
    bucket_name = bucket["Name"]
    creation_date = bucket["CreationDate"]

    days_ago_10 = current_datetime - timedelta(days=10)
    if creation_date < days_ago_10:
      old_buckets.append(bucket_name)
    else:  
      new_buckets.append(bucket_name)
  # print(new_buckets)
  return {
    "Total_buckets":len(buckets),
    "new_buckets":len(new_buckets),
    "old_buckets":len(old_buckets),
    "new_buckets_name":new_buckets,
    "old_buckets_name":old_buckets
    }

def ec2_services():

  ec2 = boto3.client("ec2", region_name="us-west-2")
  instances = ec2.describe_instances()

  for reservation in instances["Reservations"]:
    for instance in reservation["Instances"]:
      print(instance["InstanceId"], instance["InstanceType"], instance["State"]["Name"])
      for tag in instance.get("Tags", []):
        if tag["Key"] == "Name":
          return tag["Value"]
  
# ec2_services()
# s3_services()
    # if buckets["Creation_Date"] > current_datetime:
    #   old_buckets.append()

  # for bucket in response["Buckets"]:
  #   print(f'  {bucket["Name"]}')
