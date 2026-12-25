import paramiko

hostname = "54.197.42.70"
import os
username = os.environ.get("SSH_USERNAME")  # set via environment variable, never commit
key_filename = r"C:\Users\Shahroz\Downloads\chef.pem"  # Path to your .pem key file

# Load the SSH key
key = paramiko.RSAKey.from_private_key_file(key_filename)

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=hostname, username=username, pkey=key)  # Use pkey for the key

mystfp = client.open_sftp()

mystfp.put(r'C:\Users\Shahroz\Downloads\Compressed\chef-starter.zip', '/home/ec2-user/chef-starter.zip')
mystfp.close()
client.close()
print("done")
