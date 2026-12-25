import boto3

def get_public_ip_instances():
    ec2 = boto3.resource('ec2')

    instances = ec2.instances.filter(
        Filters=[
            {'Name': 'instance-state-name', 'Values': ['running']}
        ]
    )

    public_ip_instances = []
    for instance in instances:
        if instance.public_ip_address:
            public_ip_instances.append({
                'ID': instance.id,
                'Public IP': instance.public_ip_address,
                'State': instance.state['Name'],
                'Name': next((tag['Value'] for tag in instance.tags if tag['Key'] == 'Name'), None)
            })

    return public_ip_instances

if __name__ == '__main__':
    instances_with_public_ip = get_public_ip_instances()

    if instances_with_public_ip:
        print("EC2 Instances with Public IPs:")
        for instance in instances_with_public_ip:
            print(f"  ID: {instance['ID']}, Public IP: {instance['Public IP']}, State: {instance['State']}, Name: {instance.get('Name', 'N/A')}")
    else:
        print("No running EC2 instances with public IPs found.")
