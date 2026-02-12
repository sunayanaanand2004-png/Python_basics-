# import re

# st="Subhankar is a batlander"
# a=re.findall("a",st)
# print(a)

# b=re.search("\s",st)
# print("The first white-space character is located in position:",b.start())

# c=re.split("\s",st,1) #splitting the string at the first white-space character
# print(c)

# d=re.sub("\s","attaul",st) #replacing the white-space character with 9
# print(d)

# WAP using regular expression yto validate a email adress .
# import re
# email=input("Enter email address: ")
# pattern="^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9]+\.[a-zA-Z0-9]+$"
# if re.match(pattern,email):
#     print("Valid email address.")
# else:
#     print("Invalid email address.")

import time

class Netflix:
    def __init__(self, userid, name, device_config):
        self.userid = userid
        self.name = name
        self.device_config = device_config
        self.active_device = None  # Track the current active device
        self.shared_devices = set()  # Track shared devices
        self.blocked_until = None  # Track blocking time

    def is_blocked(self):
        if self.blocked_until and time.time() < self.blocked_until:
            return True
        return False

    def block_account(self):
        self.blocked_until = time.time() + (48 * 60 * 60)  # 48 hours in seconds
        print(f"Account {self.userid} is blocked for 48 hours.")

    def login(self, device, watching_live=False, watching_premium=False):
        if self.is_blocked():
            print(f"User {self.userid} is blocked! Try again later.")
            return False

        if watching_live or watching_premium:
            if self.active_device:
                print(f"Cannot login on {device}. User already watching on {self.active_device}.")
                return False
            self.active_device = device
            self.shared_devices.clear()  # No shared devices allowed
            print(f"User {self.userid} started watching {'Live Match' if watching_live else 'Premium Show'} on {device}.")
            return True

        if len(self.shared_devices) < 5:
            self.shared_devices.add(device)
            print(f"Device {device} logged in. Active shared devices: {len(self.shared_devices)}")
            return True
        else:
            self.block_account()
            return False

    def logout(self, device):
        if self.active_device == device:
            print(f"User stopped watching on {device}.")
            self.active_device = None
        elif device in self.shared_devices:
            self.shared_devices.remove(device)
            print(f"Device {device} logged out.")
        else:
            print(f"Device {device} not found.")

class NetflixLite(Netflix):
    def __init__(self, userid, name, device_config):
        super().__init__(userid, name, device_config)

    def delayed_access(self):
        print("Waiting for 5 minutes before allowing others to watch non-restricted content...")
        time.sleep(300)  # Simulate 5-minute wait
        print("Now, 3 more friends can log in (except for restricted content).")

# Example Usage
netflix_user = NetflixLite("user123", "John Doe", "Smart TV")

netflix_user.login("TV", watching_premium=True)

netflix_user.login("Laptop")
netflix_user.login("Tablet")

netflix_user.logout("TV")

time.sleep(1)

netflix_user.delayed_access()

netflix_user.login("Laptop")
netflix_user.login("Tablet")
netflix_user.login("Phone")

netflix_user.login("Desktop")
netflix_user.login("Smart TV")




# re.compile() — Compiles the given regex pattern into a Regex object for faster matching.

# ✅ r'...' — The raw string prefix (r) ensures backslashes (\) are treated as literals, not escape characters. This is crucial in regex patterns.

# ✅ ^ — The caret symbol indicates start of the string.
# ✅ This is our demo lesson — The exact text we are matching.
# ✅ \. — Escaped dot (.) matches a literal dot (period). In regex, a plain . would match any character, so we escape it to match the actual period.
# ✅ $ — The dollar sign ensures the pattern matches end of the string.

# Overall Meaning:
# ✅ The pattern must exactly match "This is our demo lesson." from start (^) to end ($).

# python
# Copy code
# match = pattern.match(str)
# ✅ pattern.match() — Attempts to match the pattern starting from the beginning of the string.

# If the string matches the pattern exactly, it returns a match object.
