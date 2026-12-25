import paramiko

hostname = "192.168.138.132"
import os
username = os.environ.get("SSH_USERNAME")  # set via environment variable, never commit
import os
password = os.environ.get("SSH_PASSWORD")  # set via environment variable, never commit
import os
sudo_password = os.environ.get("SUDO_PASSWORD")  # set via environment variable, never commit

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=hostname, username=username, password=password)

# Command to append to /etc/crontab with sudo
cmd = f'echo "{sudo_password}" | sudo -S bash -c \'echo "* * * * * root chef-client" >> /etc/crontab\''

stdin, stdout, stderr = client.exec_command(cmd, get_pty=True)
stdin.flush()

data = stdout.readlines()
err = stderr.readlines()

if err:
    print("Error:", ''.join(err))
else:
    for line in data:
        print(line, end='')
    print("done")

client.close()
