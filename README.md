# Python-Automation

Python practice and automation scripts - core Python concepts and small automation examples.

## What's inside

- `boto3_aws_automation.py` - AWS automation with boto3
- `ssh_paramiko_connect.py`, `sftp_upload_file.py`, `module_paramiko.py`, `sudo_remote_paramiko.py` - SSH/SFTP and remote commands with Paramiko
- `facial_recognition_compare.py` - comparing faces with face_recognition
- `check_module.py`, `regular_Expression.py`, `remote_module_.py` - standard library module and regex practice
- `database_working.py` - database practice
- `exception_handling.py` - try/except practice
- `sample_text.txt` - sample data used by the file-handling examples
- `python_functions.py`, `qr_Code.py` - functions and QR code practice
- `list_filter_example.py` - list filtering practice

## Usage

```bash
pip install -r requirements.txt
python3 <script_name>.py
```

Some scripts need AWS credentials configured. Never hard-code passwords or keys in scripts - use environment variables. Copy `.env.example` to `.env` and fill in your own values for scripts that read configuration from the environment.

## Tech

- Python 3
- boto3 (AWS)
- requests
- paramiko
