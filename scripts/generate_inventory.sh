#!/bin/bash
# Generate Ansible inventory from Terraform outputs

TERRAFORM_DIR="../terraform"
ANSIBLE_INVENTORY="../ansible/inventory/hosts.yml"

echo "Generating Ansible inventory from Terraform outputs..."

# Change to terraform directory
cd "$TERRAFORM_DIR" || exit

# Get Terraform outputs
APP_SERVER_IP=$(terraform output -raw app_server_public_ip 2>/dev/null)
APP_SERVER_PRIVATE_IP=$(terraform output -raw app_server_private_ip 2>/dev/null)

if [ -z "$APP_SERVER_IP" ]; then
    echo "Error: Terraform outputs not found. Run 'terraform apply' first."
    exit 1
fi

# Generate inventory file
cat > "$ANSIBLE_INVENTORY" <<EOF
# Ansible Inventory - Auto-generated from Terraform outputs
# Generated: $(date)

app_servers:
  hosts:
    app-server:
      ansible_host: $APP_SERVER_IP
      ansible_user: ubuntu
      private_ip: $APP_SERVER_PRIVATE_IP

# Variables for all hosts
all:
  vars:
    ansible_python_interpreter: /usr/bin/python3
    ansible_ssh_common_args: '-o StrictHostKeyChecking=no'
EOF

echo "Inventory generated successfully at: $ANSIBLE_INVENTORY"
echo ""
echo "App Server IP: $APP_SERVER_IP"

