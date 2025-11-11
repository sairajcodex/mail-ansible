# Get latest Ubuntu 22.04 LTS (Jammy) AMI
data "aws_ami" "ubuntu_2204" {
  most_recent = true
  owners      = ["099720109477"] # Canonical

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

locals {
  app_server_user_data = <<-EOT
    #!/bin/bash
    set -e
    export DEBIAN_FRONTEND=noninteractive

    apt-get update -y
    apt-get install -y python3 python3-pip python3-venv git wget curl unzip rsync

    echo "App server bootstrap complete"
  EOT
}

# App Server Instance
resource "aws_instance" "app_server" {
  ami                    = data.aws_ami.ubuntu_2204.id
  instance_type          = var.instance_type
  key_name               = var.key_pair_name
  vpc_security_group_ids = [aws_security_group.app_server_sg.id]

  user_data = local.app_server_user_data

  root_block_device {
    volume_type = "gp3"
    volume_size = 20
    encrypted   = true
  }

  tags = {
    Name  = var.app_instance_name
    Role  = "app-server"
    Flask = "true"
    Cron  = "true"
  }
}


