import json
import boto3
import os
import re

# Initialize AWS clients
sns = boto3.client('sns')

# Get environment variables
SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def lambda_handler(event, context):
    try:
        # Parse request body
        body = json.loads(event['body'])
        email = body.get('email', '').strip()
        
        # Validate email
        if not email:
            return {
                'statusCode': 400,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({
                    'error': 'Email address is required'
                })
            }
        
        if not validate_email(email):
            return {
                'statusCode': 400,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({
                    'error': 'Invalid email address format'
                })
            }
        
        # Check if email is already subscribed
        try:
            existing_subscriptions = sns.list_subscriptions_by_topic(
                TopicArn=SNS_TOPIC_ARN
            )
            
            for subscription in existing_subscriptions['Subscriptions']:
                if subscription['Endpoint'] == email and subscription['SubscriptionArn'] != 'PendingConfirmation':
                    return {
                        'statusCode': 200,
                        'headers': {
                            'Access-Control-Allow-Origin': '*',
                            'Content-Type': 'application/json'
                        },
                        'body': json.dumps({
                            'message': 'This email is already subscribed to notifications.',
                            'alreadySubscribed': True
                        })
                    }
        except Exception as e:
            print(f"Error checking existing subscriptions: {str(e)}")
        
        # Subscribe email to SNS topic
        response = sns.subscribe(
            TopicArn=SNS_TOPIC_ARN,
            Protocol='email',
            Endpoint=email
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
                'message': 'Subscription successful! Please check your email and confirm the subscription.',
                'subscriptionArn': response['SubscriptionArn'],
                'email': email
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
                'error': 'Failed to subscribe to notifications'
            })
        }