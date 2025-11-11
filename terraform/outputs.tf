output "app_server_public_ip" {
  description = "Public IP address of the app server"
  value       = aws_instance.app_server.public_ip
}

output "app_server_private_ip" {
  description = "Private IP address of the app server"
  value       = aws_instance.app_server.private_ip
}

output "app_server_instance_id" {
  description = "Instance ID of the app server"
  value       = aws_instance.app_server.id
}

# Outputs for Ansible inventory
output "ansible_inventory" {
  description = "Ansible inventory in YAML format"
  value = <<-EOT
    app_servers:
      hosts:
        app-server:
          ansible_host: ${aws_instance.app_server.public_ip}
          ansible_user: ubuntu
          private_ip: ${aws_instance.app_server.private_ip}
  EOT
}

