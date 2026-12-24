import paramiko

hostname = "192.168.100.114"
username = "aadmin"
password = "shahroz"
sudo_password = "shahroz"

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
