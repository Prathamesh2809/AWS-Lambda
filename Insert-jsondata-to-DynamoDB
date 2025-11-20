import json
import boto3

s3_client = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('YourDynamoDBTable')

def lambda_handler(event, context):
    # Get bucket and object key from the event
    bucket = event['Records'][0]['s3']['bucket']['name']
    file_name = event['Records'][0]['s3']['object']['key']

    # Fetch the JSON file from S3
    response = s3_client.get_object(Bucket=bucket, Key=file_name)
    content = response['Body'].read().decode('utf-8')
    data = json.loads(content)

    # Insert records into DynamoDB
    
    for item in data:
        table.put_item(Item=item)

    return {
        'statusCode': 200,
        'body': f'Successfully inserted data from {key} into DynamoDB'
    }
