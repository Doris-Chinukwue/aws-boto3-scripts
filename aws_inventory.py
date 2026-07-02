import boto3
print("\n=== S3 BUCKETS ===")
s3 = boto3.client('s3')
buckets = s3.list_buckets()['Buckets']
if buckets:
    for bucket in buckets:
        print (f"   - {bucket['Name']} (created: {bucket['CreationDate'].strftime('%Y-%m-%d')})")
else:
    print("  No buckets found.")
print("\n=== RUNNING EC2 INSTANCES ===")
ec2 = boto3.client('ec2', region_name='eu-north-1')
reservations = ec2.describe_instances(
    Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]
)['Reservations']
if reservations:
    for r in reservations:
        for instance in r['instances']:
            name = next((t['Value'] for t in instance.get('Tags', []) if t['Key'] == 'Name'), 'Unanamed')
            print(f"  - {instance['InstanceId']} | {instance['InstanceType']} | {name}")
else:
    print("  No running instances found.")