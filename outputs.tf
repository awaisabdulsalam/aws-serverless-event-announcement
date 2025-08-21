# outputs.tf
output "website_url" {
  description = "URL of the static website"
  value       = "http://${aws_s3_bucket.website_bucket.bucket}.s3-website-${var.aws_region}.amazonaws.com"
}

output "api_gateway_url" {
  description = "URL of the API Gateway"
  value       = "https://${aws_api_gateway_rest_api.event_api.id}.execute-api.${var.aws_region}.amazonaws.com/prod"
}

output "sns_topic_arn" {
  description = "ARN of the SNS topic"
  value       = aws_sns_topic.event_notifications.arn
}

output "dynamodb_table_name" {
  description = "Name of the DynamoDB table"
  value       = aws_dynamodb_table.events_table.name
}

output "s3_bucket_name" {
  description = "Name of the S3 bucket"
  value       = aws_s3_bucket.website_bucket.bucket
}

output "lambda_function_names" {
  description = "Names of the Lambda functions"
  value = {
    create_event = aws_lambda_function.create_event.function_name
    get_events   = aws_lambda_function.get_events.function_name
    subscribe    = aws_lambda_function.subscribe.function_name
  }
}