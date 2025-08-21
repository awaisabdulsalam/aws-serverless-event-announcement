import json
import boto3
import os
from decimal import Decimal
from datetime import datetime

# Initialize AWS clients
dynamodb = boto3.resource('dynamodb')

# Get environment variables
TABLE_NAME = os.environ['DYNAMODB_TABLE']
table = dynamodb.Table(TABLE_NAME)

def decimal_to_float(obj):
    """Convert Decimal objects to float for JSON serialization"""
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError

def lambda_handler(event, context):
    try:
        # Query parameters for filtering and sorting
        query_params = event.get('queryStringParameters') or {}
        category_filter = query_params.get('category')
        sort_by = query_params.get('sort', 'date')
        
        # Scan all events from DynamoDB
        if category_filter:
            response = table.scan(
                FilterExpression='category = :category',
                ExpressionAttributeValues={':category': category_filter}
            )
        else:
            response = table.scan()
        
        events = response['Items']
        
        # Sort events based on the sort parameter
        if sort_by == 'date':
            # Sort by event date
            events.sort(key=lambda x: x.get('date', ''), reverse=False)
        elif sort_by == 'created':
            # Sort by creation date (newest first)
            events.sort(key=lambda x: x.get('createdAt', ''), reverse=True)
        elif sort_by == 'title':
            # Sort by title alphabetically
            events.sort(key=lambda x: x.get('title', '').lower())
        
        # Filter out past events (optional)
        current_time = datetime.utcnow().isoformat()
        future_events = []
        past_events = []
        
        for event_item in events:
            event_date = event_item.get('date', '')
            if event_date and event_date > current_time:
                future_events.append(event_item)
            else:
                past_events.append(event_item)
        
        # Return both future and past events, but prioritize future ones
        all_events = future_events + past_events
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'GET, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'events': all_events,
                'totalEvents': len(all_events),
                'upcomingEvents': len(future_events),
                'pastEvents': len(past_events)
            }, default=decimal_to_float)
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
                'error': 'Failed to retrieve events',
                'events': []
            })
        }