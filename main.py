import subprocess
import sys
import time

def mengetik(text, speed=0.1):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

list(map(lambda o: mengetik(o), ["Yogi Ario", "WiFI Password Viewer v1.0\n"]))

data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('utf-8', errors="backslashreplace").split('\n')

profiles = [i.split(":")[1][1:-1] for i in data if "All User Profile" in i]

for i in profiles:
    try:
        results = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', i, 'key=clear']).decode('utf-8', errors="backslashreplace").split('\n')
        results = [b.split(":")[1][1:-1] for b in results if "Key Content" in b]
        try:
            mengetik ("{:<30}|  {:<}".format(i, results[0]))
        except IndexError:
            mengetik ("{:<30}|  {:<}".format(i, ""))
    except subprocess.CalledProcessError:
        mengetik ("{:<30}|  {:<}".format(i, "ENCODING ERROR"))

input("")
