# AWS Serverless Event Announcement System

A serverless event announcement system built with AWS services and managed through Terraform Infrastructure as Code (IaC).

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Deployment](#deployment)
- [Cleanup](#cleanup)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This project demonstrates a serverless event announcement system using AWS cloud services. The infrastructure is provisioned and managed using Terraform, showcasing Infrastructure as Code best practices.

## 🏗️ Architecture

The system uses the following AWS services:

- **AWS Lambda** - Serverless compute for event processing
- **Amazon API Gateway** - RESTful API endpoints
- **Amazon DynamoDB** - NoSQL database for event storage
- **Amazon S3** - Static website hosting and file storage
- **Amazon SNS** - Push notifications
- **Amazon SES** - Email notifications
- **AWS CloudWatch** - Monitoring and logging

## ✨ Features

- 📅 Create and manage events
- 📧 Email notifications for event announcements
- 📱 SMS/Push notifications
- 🌐 Static web interface
- 🔒 Secure API endpoints
- 📊 Real-time monitoring and logging
- 🚀 Fully serverless architecture
- 💰 Cost-effective pay-per-use model

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- [Terraform](https://www.terraform.io/downloads.html) (>= 1.0)
- [AWS CLI](https://aws.amazon.com/cli/) (>= 2.0)
- AWS Account with appropriate permissions
- [Git](https://git-scm.com/)

### AWS Permissions Required

Your AWS user/role needs permissions for:
- Lambda functions
- API Gateway
- DynamoDB
- S3 buckets
- SNS topics
- SES (if using email notifications)
- CloudWatch logs
- IAM roles and policies

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/awaisabdulsalam/aws-serverless-event-announcement.git
   cd aws-serverless-event-announcement
   ```

2. **Configure AWS credentials**
   ```bash
   aws configure
   # Enter your AWS Access Key ID, Secret Access Key, and region
   ```

3. **Initialize Terraform**
   ```bash
   terraform init
   ```

4. **Create terraform.tfvars file**
   ```bash
   cp terraform.tfvars.example terraform.tfvars
   # Edit terraform.tfvars with your specific values
   ```

## 💻 Usage

### Plan the deployment
```bash
terraform plan
```

### Deploy the infrastructure
```bash
terraform apply
```

### Access the application
After deployment, Terraform will output the API Gateway URL and S3 website URL.

## 📸 Screenshots

### 🚀 Deployment Steps

#### 1. Terraform Apply
![Terraform Apply](screenshots/apply.png)

#### 2. Apply Success
![Apply Success](screenshots/apply_success.png)

#### 3. Create DynamoDB Table
![DynamoDB Table Created](screenshots/dynamoDB_table.png)

#### 4. Create SNS Topic
![SNS Topic Creation](screenshots/event_creation.png)

#### 5. Deploy Lambda Functions
Lambda functions deployed: CreateEvent, GetEvents, Subscribe
![Lambda Functions](screenshots/functions.png)

#### 6. Deploy Static Website on S3
![Files Uploaded to S3](screenshots/file_uploaded_s3.png)
![S3 Website Link](screenshots/s3_web_link.png)

#### 7. Website Live
![Website Successfully Deployed](screenshots/web_live.png)

### 🎯 Application Usage

#### Subscribe for Upcoming Events
![User Subscription](screenshots/subscribed.png)
![Subscription Success](screenshots/sub_success.png)
![Subscription Requests](screenshots/sub_requests.png)

#### Event Creation
![Event Creation Form](screenshots/event_creation.png)
![Event Creation Success](screenshots/events_success.png)
![Events Stored in DynamoDB](screenshots/events_item_in_table.png)

## 📁 Project Structure

```
aws-serverless-event-announcement/
├── README.md                    # Project documentation
├── main.tf                      # Main Terraform configuration
├── variables.tf                 # Input variables
├── outputs.tf                   # Output values
├── lambda_functions.tf          # Lambda function definitions
├── terraform.tfvars.example     # Example variables file
├── .gitignore                   # Git ignore rules
├── .terraform.lock.hcl          # Terraform provider locks
├── lambda_code/                 # Lambda function source code
│   ├── create_event.py
│   ├── get_events.py
│   └── send_notification.py
├── screenshots/                 # Project screenshots
│   ├── architecture.png
│   ├── web-interface.png
│   ├── lambda-functions.png
│   ├── dynamodb-tables.png
│   ├── api-gateway.png
│   └── cloudwatch-monitoring.png
└── index.html                   # Static web interface
```

## ⚙️ Configuration

### Key Configuration Files

#### terraform.tfvars
```hcl
# AWS Configuration
aws_region = "us-east-1"
environment = "dev"

# Project Configuration
project_name = "event-announcement"

# Notification Configuration
notification_email = "your-email@example.com"
sns_phone_number = "+1234567890"

# DynamoDB Configuration
dynamodb_table_name = "events"
```

#### Environment Variables
The Lambda functions use the following environment variables:
- `DYNAMODB_TABLE_NAME` - DynamoDB table name
- `SNS_TOPIC_ARN` - SNS topic for notifications
- `SES_EMAIL_ADDRESS` - Verified email address for SES

## 🚀 Deployment

### Development Environment
```bash
# Plan and apply with dev environment
terraform workspace new dev
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"
```

### Production Environment
```bash
# Create and switch to production workspace
terraform workspace new prod
terraform plan -var-file="terraform.prod.tfvars"
terraform apply -var-file="terraform.prod.tfvars"
```

## 🧹 Cleanup

To destroy all resources and avoid AWS charges:

```bash
terraform destroy
```

**Warning:** This will permanently delete all resources created by this project.

## 📝 API Endpoints

After deployment, you can interact with the following endpoints:

- `GET /events` - List all events
- `POST /events` - Create a new event
- `GET /events/{id}` - Get specific event details
- `PUT /events/{id}` - Update an event
- `DELETE /events/{id}` - Delete an event

## 🔧 Local Development

For local development and testing:

1. **Test Lambda functions locally**
   ```bash
   cd lambda_code
   python create_event.py
   ```

2. **Validate Terraform configuration**
   ```bash
   terraform validate
   terraform fmt
   ```

## 📊 Monitoring

The system includes comprehensive monitoring through:
- CloudWatch Logs for all Lambda functions
- CloudWatch Metrics for performance monitoring
- X-Ray tracing for request tracking
- DynamoDB metrics for database performance

## 💡 Cost Optimization

This serverless architecture is designed for cost efficiency:
- Pay-per-request pricing model
- No idle server costs
- Automatic scaling based on demand
- Efficient resource utilization

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Awais Abdul Salam**
- GitHub: [@awaisabdulsalam](https://github.com/awaisabdulsalam)
- LinkedIn: [https://www.linkedin.com/in/awais-abdul-salam-9354b0221/]

## 🙏 Acknowledgments

- AWS Documentation
- Terraform Documentation
- Open source community
