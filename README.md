# Python-Automation

Python automation scripts for everyday system and DevOps tasks.

## Scripts

- `check_disk.py` — check disk usage
- `check_service.py` — check whether a service is running
- `cpu_check.py` — report CPU usage
- `memory_check.py` — report memory usage
- `backup.py` — back up files/folders
- `log_cleanup.py` — clean up old log files
- `file_organizer.py` — organize files into folders
- `create_user.py` — create a system user
- `email_sender.py` — send an email from Python
- `s3_upload.py` — upload a file to Amazon S3
- `ec2_list.py` — list EC2 instances
- `ping_test.py` — ping a host and report reachability
- `website_check.py` — check whether a website is up

## Usage

```bash
python3 check_disk.py
```

Replace with any script above. AWS scripts (`s3_upload.py`, `ec2_list.py`) need AWS credentials configured, e.g. via `aws configure` — never hard-code keys in the scripts.

## Tech

- Python 3
- AWS (boto3) for the S3/EC2 scripts
