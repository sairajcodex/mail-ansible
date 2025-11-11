variable "aws_region" {
  description = "AWS region for resources"
  type        = string
  default     = "us-east-1"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.small"
}

variable "key_pair_name" {
  description = "Name of existing AWS key pair for SSH access"
  type        = string
}

variable "allowed_cidr_blocks" {
  description = "CIDR blocks allowed for SSH access"
  type        = list(string)
  default     = ["0.0.0.0/0"]  # Open for showcase - restrict in production
}

variable "app_instance_name" {
  description = "Name tag for app server instance"
  type        = string
  default     = "bru-mail-app-server"
}


variable "project_name" {
  description = "Project name for resource naming"
  type        = string
  default     = "bru-mail"
}

