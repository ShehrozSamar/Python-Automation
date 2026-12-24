import paramiko






hostname = "192.168.138.132"
username = "kali"
password = "shahroz"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=hostname, username=username, password=password)

mystfp = client.open_sftp()

mystfp.put(r'C:\Users\Shahroz\Desktop\test.txt', r'/home/kali/test')
mystfp.close()
client.close()
print("done")