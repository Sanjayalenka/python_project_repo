import boto3


def define_rds_instance(region: str):
    try:
        client = boto3.client('rds', region_name = region)
        response = client.describe_db_instances()
        dbinstance = []
        for instance in response['DBInstances']:
            name  = instance['DBInstanceIdentifier']
            engine = instance['Engine']
            status = instance['DBInstanceStatus']
            dbinstance.append({
                'name' : name,
                'engine': engine,
                'status' : status
            })
        return dbinstance
    except Exception as e:
        print(f"error fetching db instance, {e}")
        return []


    