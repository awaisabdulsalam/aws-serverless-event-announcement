# lambda_functions.tf

# Create ZIP files for Lambda functions
data "archive_file" "create_event_zip" {
  type        = "zip"
  source_file = "${path.module}/lambda_code/create_event.py"
  output_path = "${path.module}/lambda_code/create_event.zip"
}

data "archive_file" "get_events_zip" {
  type        = "zip"
  source_file = "${path.module}/lambda_code/get_events.py"
  output_path = "${path.module}/lambda_code/get_events.zip"
}

data "archive_file" "subscribe_zip" {
  type        = "zip"
  source_file = "${path.module}/lambda_code/subscribe.py"
  output_path = "${path.module}/lambda_code/subscribe.zip"
}

# Create Event Lambda Function
resource "aws_lambda_function" "create_event" {
  filename         = data.archive_file.create_event_zip.output_path
  function_name    = "${local.name_prefix}-create-event"
  role            = aws_iam_role.lambda_execution_role.arn
  handler         = "create_event.lambda_handler"
  runtime         = "python3.9"
  timeout         = 30

  source_code_hash = data.archive_file.create_event_zip.output_base64sha256

  environment {
    variables = {
      DYNAMODB_TABLE = aws_dynamodb_table.events_table.name
      SNS_TOPIC_ARN  = aws_sns_topic.event_notifications.arn
    }
  }

  tags = {
    Name = "${local.name_prefix}-create-event-function"
  }
}

# Get Events Lambda Function
resource "aws_lambda_function" "get_events" {
  filename         = data.archive_file.get_events_zip.output_path
  function_name    = "${local.name_prefix}-get-events"
  role            = aws_iam_role.lambda_execution_role.arn
  handler         = "get_events.lambda_handler"
  runtime         = "python3.9"
  timeout         = 30

  source_code_hash = data.archive_file.get_events_zip.output_base64sha256

  environment {
    variables = {
      DYNAMODB_TABLE = aws_dynamodb_table.events_table.name
    }
  }

  tags = {
    Name = "${local.name_prefix}-get-events-function"
  }
}

# Subscribe Lambda Function
resource "aws_lambda_function" "subscribe" {
  filename         = data.archive_file.subscribe_zip.output_path
  function_name    = "${local.name_prefix}-subscribe"
  role            = aws_iam_role.lambda_execution_role.arn
  handler         = "subscribe.lambda_handler"
  runtime         = "python3.9"
  timeout         = 30

  source_code_hash = data.archive_file.subscribe_zip.output_base64sha256

  environment {
    variables = {
      SNS_TOPIC_ARN = aws_sns_topic.event_notifications.arn
    }
  }

  tags = {
    Name = "${local.name_prefix}-subscribe-function"
  }
}

# CloudWatch Log Groups for Lambda Functions
resource "aws_cloudwatch_log_group" "create_event_logs" {
  name              = "/aws/lambda/${aws_lambda_function.create_event.function_name}"
  retention_in_days = 7

  tags = {
    Name = "${local.name_prefix}-create-event-logs"
  }
}

resource "aws_cloudwatch_log_group" "get_events_logs" {
  name              = "/aws/lambda/${aws_lambda_function.get_events.function_name}"
  retention_in_days = 7

  tags = {
    Name = "${local.name_prefix}-get-events-logs"
  }
}

resource "aws_cloudwatch_log_group" "subscribe_logs" {
  name              = "/aws/lambda/${aws_lambda_function.subscribe.function_name}"
  retention_in_days = 7

  tags = {
    Name = "${local.name_prefix}-subscribe-logs"
  }
}