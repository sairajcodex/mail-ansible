terraform {
  required_version = ">= 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  
  # Store state locally (simple for showcase)
  backend "local" {
    path = "terraform.tfstate"
  }
}

provider "aws" {
  region = var.aws_region
  
  # Credentials will be provided via:
  # 1. AWS CLI configuration (aws configure)
  # 2. Environment variables (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY)
  # 3. IAM role (if running on EC2)
  
  default_tags {
    tags = {
      Project     = "bru-mail-devops"
      Environment = "showcase"
      ManagedBy   = "Terraform"
    }
  }
}

