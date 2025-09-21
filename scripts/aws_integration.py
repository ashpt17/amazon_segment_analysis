import boto3
import json

def upload_to_s3(file_name, bucket_name, object_name=None):
    """Upload a file to S3 bucket."""
    s3 = boto3.client('s3')
    if object_name is None:
        object_name = file_name
    try:
        s3.upload_file(file_name, bucket_name, object_name)
        print(f"✅ File {file_name} uploaded to {bucket_name}/{object_name}")
    except Exception as e:
        print(f"❌ Error uploading to S3: {e}")

def lambda_handler(event, context):
    """Example AWS Lambda entry point."""
    print("📩 Event received:", json.dumps(event))
    # Placeholder: Load data from S3, run sentiment analysis pipeline
    return {
        'statusCode': 200,
        'body': json.dumps('Sentiment analysis pipeline executed!')
    }
