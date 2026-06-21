import boto3

def s3_bucket_details():
    try:
        client = boto3.client('s3')
        response = client.list_buckets()
        buckets = []
        for bucket in response['Buckets']:
            name   = bucket['Name']
            creation_date = bucket['CreationDate']

            buckets.append({
                    'name'         : name,
                    'creation_date': creation_date
            })
        return buckets
    except Exception as e:
        print(f"error fetching s3 buckets, {e}")
        return []
    

# A script that:

# Connects to AWS using boto3
# Lists EC2 instances (name, state, type, region)
# Lists S3 buckets (name, creation date)
# Lists RDS instances (name, engine, status)
# Saves the inventory to a .csv or .json report file
# Supports a --region command-line argument using argparse