# terraform.tfvars
# Replace these values with your own

aws_region   = "us-east-1"
project_name = "event-announcement"
environment  = "dev"

# Must be globally unique - add your initials or random string
s3_bucket_name = "event-announcement-website-bucket"

# Your email for testing notifications
notification_email = "theawais170@gmail.com"