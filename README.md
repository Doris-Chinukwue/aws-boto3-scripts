# AWS Boto3 Scripts

A collection of Python scripts that automate AWS tasks using boto3, the official AWS SDK for Python.

## Scripts

### aws_inventory.py
Connects to your AWS account and prints a real-time inventory of:
- All S3 buckets and their creation dates
- All running EC2 instances, their instance type, and name tag

## Why this exists
In cloud engineering, automating AWS tasks with Python is a core job skill. 
These scripts prove you can interact with AWS programmatically and  not just through the console.

## Prerequisites
- Python 3.12.9
- boto3 (`pip install boto3`)
- AWS CLI configured (`aws configure`)
- IAM permissions: `s3:ListAllMyBuckets`, `ec2:DescribeInstances`

## Usage
```bash
python aws_inventory.py
```

## Example Output
```
=== S3 BUCKETS ===
  - my-bucket (created: 2026-05-26)

=== RUNNING EC2 INSTANCES ===
  - i-0abc123def456 | t3.micro | web-server
```