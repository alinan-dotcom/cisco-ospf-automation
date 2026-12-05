import paramiko
import time
import getpass

ssh_client = paramiko.SSHClient()

ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

password = getpass.getpass('Enter password: ')
router1 = {'hostname': '192.168.184.130', 'port': '22', 'username': 'admin',
          'password': password}
router2 = {'hostname': '192.168.184.131', 'port': '22', 'username': 'admin',
           'password': password}
routers = [router1, router2]
for router in routers:
    ssh_client.connect(**router, look_for_keys=False, allow_agent=False)
    print(f'Connecting to {router["hostname"]}')

    shell = ssh_client.invoke_shell()
    shell.send('terminal length 0\n')
    shell.send('enable\n')
    shell.send('config t\n')
    shell.send('router ospf 1\n')
    shell.send('network 0.0.0.0 0.0.0.0 area 0\n')
    shell.send('end\n')
    shell.send('show ip protocols\n')
    time.sleep(2)

    output = shell.recv(10000).decode()
    print(output)

    if ssh_client.get_transport().is_active() == True:
        print(f'Closing connection to {router["hostname"]}')
        ssh_client.close()