import boto3


def get_ec2_instances(region: str):
    try:
        client= boto3.client('ec2', region_name= region)
        response = client.describe_instances()
        instances = []
        for reservation in response['Reservations']:
            for instance in reservation['Instances']:
               tags = instance.get('Tags', [])
               name = next((t['Value'] for t in tags if t['Key'] == 'Name'), 'No Name')
               instance_dict = {
                      'name'          : name,
                      'instance_id'   : instance['InstanceId'],
                      'state'         : instance['State']['Name'],
                      'instance_type' : instance['InstanceType']
            }

            instances.append(instance_dict)

        return instances
    except Exception as e:
       print(f"Error fetching EC2 instances: {e}")
       return []
       