import boto3

def lambda_handler(event, context):
    ec2 = boto3.resource('ec2')

    # Filter instances by tag and state
    instances = ec2.instances.filter(
        Filters=[
            {'Name': 'tag:Name', 'Values': ['DevServer']},
            {'Name': 'instance-state-name', 'Values': ['stopped']}
        ]
    )

    started_instances = []

    for instance in instances:
        instance.start()
        started_instances.append(instance.id)

    return {
        'statusCode': 200,
        'body': f'Started instances: {started_instances}' if started_instances else 'No instances to start'
    }
