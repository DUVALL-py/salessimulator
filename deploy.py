import subprocess
import time
import sys

def deploy():
    print("Starting surge deployment...")
    # use npx surge directly
    p = subprocess.Popen('npx.cmd surge ./ nos-securitas-2026-demo.surge.sh', shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='ignore')
    
    time.sleep(3)
    # Give email
    p.stdin.write('nos-securitas-demo-1234@gmail.com\n')
    p.stdin.flush()
    print("Sent email")
    
    time.sleep(3)
    # Give password
    p.stdin.write('Demo!1234\n')
    p.stdin.flush()
    print("Sent password")
    
    # Read output
    while True:
        line = p.stdout.readline()
        if not line and p.poll() is not None:
            break
        if line:
            print(line.encode('ascii', errors='ignore').decode('ascii').strip())

if __name__ == "__main__":
    deploy()
