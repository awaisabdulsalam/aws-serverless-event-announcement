import json
import boto3
import uuid
import os
from datetime import datetime

# Initialize AWS clients
dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

# Get environment variables
TABLE_NAME = os.environ['DYNAMODB_TABLE']
SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']

table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    try:
        # Parse request body
        body = json.loads(event['body'])
        
        # Create event item
        event_item = {
            'eventId': str(uuid.uuid4()),
            'title': body['title'],
            'description': body['description'],
            'date': body['date'],
            'location': body['location'],
            'category': body.get('category', 'other'),
            'createdAt': datetime.utcnow().isoformat()
        }
        
        # Store in DynamoDB
        table.put_item(Item=event_item)
        
        # Create notification message
        message = f"""New Event Created: {event_item['title']}

Date & Time: {event_item['date']}
Location: {event_item['location']}
Category: {event_item['category']}

Description:
{event_item['description']}

Don't miss out on this exciting event!
"""
        
        # Send notification via SNS
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Message=message,
            Subject=f"🎉 New Event: {event_item['title']}"
        )
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'message': 'Event created successfully and notifications sent!',
                'eventId': event_item['eventId']
            })
        }
        
    except KeyError as e:
        return {
            'statusCode': 400,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'error': f'Missing required field: {str(e)}'
            })
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'error': 'Internal server error'
            })
        }