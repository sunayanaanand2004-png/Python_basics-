# WAP to iimplement tthe concept of oops of a class system which contains a child class chips.If the system are in the range of 70k to 100k dollar then dont be affordable if it is bellow 70k and above 50k it is perfect but rest are not up to the mark.To store all the affordable,perfect and not up to the mark system in different new list sothat a user easily identify which system he wants to choose .

class System:
    def __init__(self):
        self.system = []
        self.affordable = []
        self.perfect = []
        self.not_up_to_the_mark = []

    def add_system(self, name, price):
        self.system.append((name, price))
        
        if 70000 <= price <= 100000:
            self.not_up_to_the_mark.append(name)
        elif 50000 < price < 70000:
            self.perfect.append(name)
        else:
            self.affordable.append(name)
    def display_system(self):
        print("Affordable systems:", self.affordable)
        print("Perfect systems:", self.perfect)
        print("Not up to the mark systems:", self.not_up_to_the_mark)
        
obj = System()
system= int(input("Enter the number of systems: "))
for i in range(system):
    name = input("Enter system name: ")
    price = int(input("Enter system price: "))
    obj.add_system(name, price)

obj.display_system()

# WAP to implement inheritance of the class netflix that contains a child class netflix lite with the entities like user id,name,device configuration,no of screens,show types.If the user is now signing in with the cureent device and watching premier show or live broadcasting no other devices can login in that account and no screen share is possible at that time ,but after wheather user not watching anything upto 5 screen share is possible but when more than 5 devices are trying to login in that account than user id will be breaked for the next 48 hours .Wap in a way that watching a premier watch and after 5 minuit gap 3 of his friend can watch any other content other than the restricted content other than the restriicted  coontent thatt restrictedd tthe other user warning .

# class Netflix:
#     def __init__(self):
#         self.id=int(input("Enter user id: "))
#         self.name=input("Enter user name: ")
#         self.device=input("Enter device configuration: ")
#         self.screens=int(input("Enter number of screens: "))
#         self.show=input("Enter show type: ")
#         self.count=0
#         self.warning=0
#         self.breaked=False
#     def watch_show(self):
#         if self.count>=5:
#             print("Screen share is possible.")
#         else:
#             print("Screen share is not possible.")
#         if self.show=="premier" or self.show=="live broadcasting":
#             print("No other devices can login in this account.")
#         else:
#             print("Other devices can login in this account.")
#     def screen_share(self):
#         if self.count>=5:
#             print("Screen share is possible.")
#         else:
#             print("Screen share is not possible.")
#     def login(self):
#         if self.count>=5:
#             print("User id will be breaked for next 48 hours.")
#             self.breaked=True
#         else:
#             print("User id will not be breaked.")
#     def warning(self):
#         if self.show=="restricted":
#             print("Warning.")
#         else:
#             print("No warning.")
#     def display(self):
#         print("User id: ",self.id)
#         print("User name: ",self.name)
#         print("Device configuration: ",self.device)
#         print("Number of screens: ",self.screens)
#         print("Show type: ",self.show)
#         print("User id breaked: ",self.breaked)
# obj=Netflix()
# obj.watch_show()
# obj.screen_share()
# obj.login()
# obj.warning()
# obj.display()

import time

class Netflix:
    def __init__(self):
        self.id = int(input("Enter user ID: "))
        self.name = input("Enter user name: ")
        self.device = input("Enter device configuration: ")
        self.screens = int(input("Enter number of screens: "))
        self.show = input("Enter show type: ").lower()
        self.active_devices = 0
        self.locked_until = None  # To track if the account is locked
        self.restricted_warning = False

    def check_lock_status(self):
        """Check if the account is locked for 48 hours."""
        if self.locked_until:
            current_time = time.time()
            if current_time < self.locked_until:
                print("User ID is locked for 48 hours. Try later.")
                return True
            else:
                self.locked_until = None  # Unlock the account after 48 hours
        return False

    def watch_show(self):
        """Manages show-watching logic."""
        if self.check_lock_status():
            return
        
        if self.show in ["premier", "live broadcasting"]:
            print(f"{self.name} is watching '{self.show}'. No other devices can log in.")
            self.active_devices = 1  # Only 1 device can use it
        else:
            print(f"{self.name} is watching '{self.show}'. Other devices can log in.")
            self.active_devices = 1  # Start watching

    def allow_screen_share(self):
        """Checks if screen sharing is allowed."""
        if self.check_lock_status():
            return
        
        if self.show == "restricted":
            print("Warning: This content is restricted, no screen sharing allowed!")
            self.restricted_warning = True
        elif self.active_devices < 5:
            print(f"Screen sharing is possible. {5 - self.active_devices} screens remaining.")
        else:
            print("No more screen sharing available.")

    def login_new_device(self):
        """Handles new device login logic."""
        if self.check_lock_status():
            return
        
        if self.show in ["premier", "live broadcasting"]:
            print("Cannot log in from another device while watching premier or live content.")
        else:
            if self.active_devices < 5:
                self.active_devices += 1
                print(f"Device logged in. {5 - self.active_devices} screen(s) left.")
            else:
                print("More than 5 devices attempted login. Account will be locked for 48 hours!")
                self.locked_until = time.time() + 48 * 3600  # Lock for 48 hours

    def display(self):
        """Displays user information."""
        print("\n--- User Details ---")
        print(f"User ID: {self.id}")
        print(f"User Name: {self.name}")
        print(f"Device Configuration: {self.device}")
        print(f"Number of Screens: {self.screens}")
        print(f"Show Type: {self.show}")
        print(f"Active Devices: {self.active_devices}")
        print(f"User ID Locked: {'Yes' if self.locked_until else 'No'}")

# Child class inheriting from Netflix
class NetflixLite(Netflix):
    def __init__(self):
        super().__init__()

    def delayed_access(self):
        """Allows friends to access after 5 minutes of watching premier content."""
        if self.show in ["premier", "live broadcasting"]:
            print("Waiting for 5 minutes before allowing others to watch non-restricted content...")
            time.sleep(5)  # Simulating 5-minute wait (replace with 300 seconds in real-world use)
            print("Now, 3 more friends can log in (except for restricted content).")
            self.active_devices = 3  # Allow 3 additional users after 5 minutes

user = NetflixLite()
user.watch_show()
user.allow_screen_share()

user.delayed_access()

# Friends login
for _ in range(3):
    user.login_new_device()

user.display()










