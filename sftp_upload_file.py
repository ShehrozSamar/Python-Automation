import paramiko






hostname = "192.168.138.132"
import os
username = os.environ.get("SSH_USERNAME")  # set via environment variable, never commit
import os
password = os.environ.get("SSH_PASSWORD")  # set via environment variable, never commit

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=hostname, username=username, password=password)

mystfp = client.open_sftp()

mystfp.put(r'C:\Users\Shahroz\Desktop\test.txt', r'/home/kali/test')
mystfp.close()
client.close()
print("done")