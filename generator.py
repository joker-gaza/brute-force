import random
import os
import time

home = os.path.expanduser("~")

desktop = None
for p in (
    os.path.join(home, "Desktop"),
    os.path.join(home, "OneDrive", "Desktop"),
):
    if os.path.isdir(p):
        desktop = p
        break

if desktop is None:
    desktop = home

file_path = os.path.join(desktop, "password_list.txt")

def gen_phone():
    return "059" + "".join(str(random.randint(0, 9)) for _ in range(7))

def gen_number(length):
    return "".join(str(random.randint(0, 9)) for _ in range(length))

try:
    with open(file_path, "a", encoding="utf-8") as f:
        while True:
            t = random.choice([10, 12, 8])
            if t == 10:
                value = gen_phone()
            else:
                value = gen_number(t)
            f.write(value + "\n")
            f.flush()
            print(value)
            time.sleep(0.1)
except KeyboardInterrupt:
    pass
