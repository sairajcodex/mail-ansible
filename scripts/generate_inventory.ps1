# PowerShell script to generate Ansible inventory from Terraform outputs

$TERRAFORM_DIR = "..\terraform"
$ANSIBLE_INVENTORY = "..\ansible\inventory\hosts.yml"

Write-Host "Generating Ansible inventory from Terraform outputs..." -ForegroundColor Green

# Change to terraform directory
Push-Location $TERRAFORM_DIR

try {
    # Get Terraform outputs
    $APP_SERVER_IP = terraform output -raw app_server_public_ip 2>$null
    $APP_SERVER_PRIVATE_IP = terraform output -raw app_server_private_ip 2>$null

    if ([string]::IsNullOrEmpty($APP_SERVER_IP)) {
        Write-Host "Error: Terraform outputs not found. Run 'terraform apply' first." -ForegroundColor Red
        exit 1
    }

    # Generate inventory file
    $inventoryContent = @"
# Ansible Inventory - Auto-generated from Terraform outputs
# Generated: $(Get-Date)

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
"@

    Set-Content -Path $ANSIBLE_INVENTORY -Value $inventoryContent

    Write-Host "Inventory generated successfully at: $ANSIBLE_INVENTORY" -ForegroundColor Green
    Write-Host ""
    Write-Host "App Server IP: $APP_SERVER_IP" -ForegroundColor Cyan
}
finally {
    Pop-Location
}

