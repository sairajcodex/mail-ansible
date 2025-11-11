# Bru-Mail: Intelligent Email Management System

An automated email processing system that fetches, categorizes, summarizes, and provides insights about your emails using AI/LLM technology. The system includes a web dashboard for viewing reports and an AI-powered chat interface.

## 🎯 Project Overview

**Bru-Mail** is a complete email management solution that:

- **Fetches emails** from Gmail (IMAP) automatically
- **Categorizes emails** using AI (Groq LLM)
- **Summarizes content** for quick understanding
- **Extracts unsubscribe links** for easy management
- **Generates reports** in JSON/CSV format
- **Web Dashboard** with visualizations and AI chat
- **Automated processing** via cron jobs

## 🏗️ Architecture

The project uses Infrastructure as Code (IaC) and Configuration Management:

- **Terraform**: Provisions AWS EC2 instance for the application
- **Ansible**: Configures the server, deploys application, sets up services
- **Python/Flask**: Web dashboard and email processing engine
- **Groq API**: LLM for email categorization and summarization

## 📋 Prerequisites

Before starting, ensure you have:

1. **AWS Account** with credentials configured
   - AWS CLI installed and configured (`aws configure`)
   - Or set `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` environment variables

2. **Terraform** (v1.3+)
   ```bash
   # Download from https://www.terraform.io/downloads
   # Or use package manager:
   # Windows: choco install terraform
   # macOS: brew install terraform
   # Linux: sudo apt-get install terraform
   ```

3. **Ansible** (v2.12+)
   ```bash
   # Windows (WSL): sudo apt-get install ansible
   # macOS: brew install ansible
   # Linux: sudo apt-get install ansible
   ```

4. **SSH Key Pair** in AWS
   - Create in AWS Console: EC2 > Key Pairs > Create key pair
   - Download the private key (`.pem` file)
   - Note the key pair name

5. **Email Credentials**
   - Gmail account with App Password enabled
   - Generate App Password: Google Account > Security > 2-Step Verification > App passwords

6. **Groq API Key**
   - Sign up at https://console.groq.com
   - Create API key from dashboard
   - Note the API key

## 🚀 Quick Start Guide

### Step 1: Configure Terraform

1. Navigate to terraform directory:
   ```bash
   cd terraform
   ```

2. Copy example variables file:
   ```bash
   # Linux/macOS/WSL
   cp terraform.tfvars.example terraform.tfvars
   
   # Windows PowerShell
   Copy-Item terraform.tfvars.example terraform.tfvars
   ```

3. Edit `terraform.tfvars` and set:
   ```hcl
   aws_region = "us-east-1"              # Your preferred AWS region
   key_pair_name = "your-key-pair-name"   # Your AWS key pair name
   instance_type = "t3.small"             # EC2 instance type
   ```

### Step 2: Provision Infrastructure

From the `terraform/` directory:

```bash
terraform init
terraform apply
```

This will:
- Create an EC2 instance (Ubuntu 22.04)
- Configure security groups (SSH, HTTP, HTTPS, Flask port 5000)
- Output the public IP address

**Note**: Type `yes` when prompted, or use `terraform apply -auto-approve`

### Step 3: Generate Ansible Inventory

From the project root:

**Linux/macOS/WSL:**
```bash
chmod +x scripts/generate_inventory.sh
./scripts/generate_inventory.sh
```

**Windows PowerShell:**
```powershell
.\scripts\generate_inventory.ps1
```

This generates `ansible/inventory/hosts.yml` from Terraform outputs.

### Step 4: Configure Ansible

1. **Update SSH Key Path** in `ansible/ansible.cfg`:
   ```ini
   private_key_file = /path/to/your/key.pem
   ```

2. **Update Email & API Credentials** in `ansible/playbook.yml`:
   ```yaml
   env_vars:
     EMAIL_USERNAME: "your-email@gmail.com"
     EMAIL_PASSWORD: "your-app-password"
     GROQ_API_KEY: "your-groq-api-key"
     GROQ_MODEL: "llama-3.3-70b-versatile"
   ```

   Or edit `ansible/inventory/group_vars/app_server.yml` for centralized configuration.

### Step 5: Deploy Application

From the project root:

```bash
cd ansible
ansible-playbook -i inventory/hosts.yml playbook.yml --private-key=/path/to/your/key.pem
```

**For WSL users:**
```bash
ansible-playbook -i inventory/hosts.yml playbook.yml --private-key=/mnt/wslg/distro/root/.ssh/mars.pem
```

This will:
- Install Python and dependencies
- Deploy the bru-mail application
- Configure systemd service for Flask
- Set up cron job for email processing
- Start the web dashboard

### Step 6: Access the Application

1. **Get the server IP** from Terraform outputs:
   ```bash
   cd terraform
   terraform output app_server_public_ip
   ```

2. **Open in browser**:
   ```
   http://<APP_SERVER_IP>:5000
   ```

3. **Run email processor** (first time):
   ```bash
   ssh -i /path/to/key.pem ubuntu@<APP_SERVER_IP>
   sudo -u bru-mail bash -c 'cd /opt/bru-mail && source venv/bin/activate && python3 main.py'
   ```

## 📁 Project Structure

```
ansible-project/
├── terraform/              # Infrastructure as Code
│   ├── ec2.tf             # EC2 instance definition
│   ├── security_groups.tf # Security group rules
│   ├── variables.tf       # Variable definitions
│   ├── outputs.tf         # Terraform outputs
│   └── terraform.tfvars   # Your configuration (create from .example)
│
├── ansible/                # Configuration Management
│   ├── playbook.yml       # Main deployment playbook
│   ├── ansible.cfg        # Ansible configuration
│   ├── inventory/         # Server inventory
│   │   ├── hosts.yml      # Auto-generated from Terraform
│   │   └── group_vars/    # Variable files
│   └── roles/            # Ansible roles
│       ├── common/       # Base system setup
│       └── app_server/   # Application deployment
│
├── bru-mail/              # Application code
│   ├── main.py           # Email processor entry point
│   ├── web_dashboard.py  # Flask web server
│   ├── email_fetcher.py  # IMAP email fetching
│   ├── email_categorizer.py # AI categorization
│   ├── email_summarizer.py  # AI summarization
│   ├── unsubscribe_extractor.py # Link extraction
│   ├── report_generator.py    # Report creation
│   ├── llm_client.py     # LLM API client
│   └── requirements.txt  # Python dependencies
│
├── scripts/              # Helper scripts
│   ├── generate_inventory.sh    # Linux/macOS inventory generator
│   └── generate_inventory.ps1   # Windows inventory generator
│
└── README.md             # This file
```

## 🔧 Configuration

### Email Settings

Configure in `ansible/playbook.yml` or `ansible/inventory/group_vars/app_server.yml`:

```yaml
env_vars:
  EMAIL_USERNAME: "your-email@gmail.com"
  EMAIL_PASSWORD: "your-gmail-app-password"
  IMAP_SERVER: "imap.gmail.com"
  IMAP_PORT: "993"
  MAX_EMAILS_TO_PROCESS: "10"  # Number of emails to process per run
```

### LLM Settings

```yaml
env_vars:
  LLM_PROVIDER: "groq"
  GROQ_API_KEY: "your-groq-api-key"
  GROQ_MODEL: "llama-3.3-70b-versatile"  # Or: llama-3.1-8b-instant
```

**Available Groq Models:**
- `llama-3.3-70b-versatile` (recommended, high quality)
- `llama-3.1-8b-instant` (faster, cheaper)
- `mixtral-8x7b-32768` (alternative)

### Processing Schedule

Email processor runs automatically via cron. Configure in `ansible/playbook.yml`:

```yaml
cron_schedule: "0 */6 * * *"  # Every 6 hours
```

Or disable cron and run manually:
```yaml
cron_schedule: ""  # Empty = no cron job
```

## 🌐 Web Dashboard Features

- **Email Reports**: View categorized and summarized emails
- **Statistics**: Total emails, categories, unsubscribe links
- **AI Chat**: Ask questions about your emails using Groq LLM
- **Report Download**: Export reports in JSON/CSV format
- **Real-time Updates**: Refresh to see latest processed emails

## 🔍 Monitoring & Logs

**Check Flask service:**
```bash
ssh -i /path/to/key.pem ubuntu@<APP_SERVER_IP>
sudo systemctl status bru-mail-flask
```

**View logs:**
```bash
sudo tail -f /var/log/bru-mail/flask/flask.log
sudo tail -f /var/log/bru-mail/email_processor/email_processor.log
```

**Check email processor:**
```bash
sudo -u bru-mail bash -c 'cd /opt/bru-mail && source venv/bin/activate && python3 main.py'
```

## 🧹 Cleanup

To destroy all infrastructure:

```bash
cd terraform
terraform destroy
```

**Warning**: This will delete the EC2 instance and all data. Make sure to backup any important reports first.

## 🐛 Troubleshooting

### SSH Connection Issues

1. **Verify security group** allows SSH (port 22) from your IP
2. **Check key permissions**: `chmod 600 /path/to/key.pem`
3. **Test SSH manually**: `ssh -i /path/to/key.pem ubuntu@<IP>`

### Ansible Connection Issues

1. **Update SSH key path** in `ansible/ansible.cfg`
2. **Check inventory** has correct IP addresses
3. **Test with ping**: `ansible all -i ansible/inventory/hosts.yml -m ping`

### Application Not Starting

1. **Check service status**: `sudo systemctl status bru-mail-flask`
2. **View error logs**: `sudo tail -f /var/log/bru-mail/flask/flask.error.log`
3. **Verify credentials** in `/opt/bru-mail/.env`
4. **Check Python dependencies**: `sudo -u bru-mail /opt/bru-mail/venv/bin/pip3 list`

### Email Processing Fails

1. **Verify email credentials** in `.env` file
2. **Check IMAP access**: Ensure Gmail App Password is correct
3. **Test Groq API**: Verify API key is valid
4. **Check logs**: `/var/log/bru-mail/email_processor/email_processor.log`

### Dashboard Not Accessible

1. **Check security group** allows port 5000
2. **Verify Flask is running**: `sudo systemctl status bru-mail-flask`
3. **Check firewall**: `sudo ufw status`
4. **Test locally on server**: `curl http://localhost:5000`

## 📝 What We Built

This project demonstrates:

1. **Infrastructure Automation**: Terraform for cloud provisioning
2. **Configuration Management**: Ansible for server setup
3. **Email Processing**: IMAP integration with Gmail
4. **AI Integration**: Groq LLM for intelligent email analysis
5. **Web Application**: Flask dashboard with real-time data
6. **Automation**: Cron jobs for scheduled processing
7. **Service Management**: Systemd for reliable service deployment

## 🔐 Security Notes

**IMPORTANT:** This repository uses placeholders for sensitive data. Before deploying:

1. **Update credentials** in `ansible/playbook.yml` or `ansible/inventory/group_vars/app_server.yml`
2. **Set your SSH key path** in `ansible/ansible.cfg`
3. **Configure Terraform variables** in `terraform/terraform.tfvars` (copy from `.example`)

**Security Best Practices:**
- ✅ Use Ansible Vault for encrypting sensitive data (see `SECURITY.md`)
- ✅ Never commit `.tfvars` files with real values
- ✅ Never commit SSH private keys (`.pem` files)
- ✅ Never commit API keys or passwords
- ✅ Rotate credentials regularly
- ✅ Use least privilege principles
- ✅ Restrict security groups in production

See `SECURITY.md` for detailed security guidelines.

## 📚 Additional Resources

- [Terraform AWS Provider Docs](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [Ansible Documentation](https://docs.ansible.com/)
- [Groq API Documentation](https://console.groq.com/docs)
- [Gmail App Passwords](https://support.google.com/accounts/answer/185833)

## 📄 License

This project is for educational/demonstration purposes.

---

**Ready to deploy?** Start with Step 1 above and follow the guide. For issues, check the Troubleshooting section.
