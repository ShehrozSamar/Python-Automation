import paramiko

hostname = "192.168.100.212"
username = "new"
password = "shahroz"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

try:
  client.connect(hostname=hostname, username=username, password=password)
  # Successful connection

  cmd = "ls"  # Use 'ls' for listing directories on Linux
  stdin, stdout, stderr = client.exec_command(cmd)

  data = stdout.readlines()

  for line in data:  # Use a more descriptive variable name
    print(line.rstrip())  # Remove trailing newline characters
finally:
  client.close()  # Ensure the SSH connection is closed even on errors

cl