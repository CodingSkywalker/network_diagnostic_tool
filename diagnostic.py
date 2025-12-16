# network diagnostic tool
# this program helps you check if your internet is working
# it can also check if a target ip or website is reachable
# it can measure ping time to the target and save the results to a file
# each step is explained so you can understand what is happening in the code

# ---------------------------
# imports needed for the program
# ---------------------------
import subprocess  # this allows python to run commands you would normally type in cmd or terminal
import datetime    # this allows us to get the current time for logging purposes
import re          # this helps to search for numbers in text like ping time

# ---------------------------
# ask the user for the target ip or website
# ---------------------------
def get_target():
    print("welcome to the network diagnostic tool")
    print("you can check your internet and test any ip or website")
    # input waits for the user to type something
    # the text inside the quotes shows a message to the user
    target_address = input("please enter the target ip address or website: ")
    # return the value the user typed so it can be used later
    return target_address

# ---------------------------
# check if the internet is working
# ---------------------------
def check_internet():
    # prepare the ping command to google
    ping_command = ["ping", "google.com", "-n", "1"]
    # run the ping command
    # capture_output true prevents automatic printing
    # text true makes the output readable as normal text
    result = subprocess.run(ping_command, capture_output=True, text=True)
    # if the return code is zero the ping worked
    if result.returncode == 0:
        return True  # internet is working
    else:
        return False  # internet is down

# ---------------------------
# check if the target is reachable and get ping time
# ---------------------------
def check_target(target):
    # prepare the ping command for the target
    ping_command = ["ping", target, "-n", "1"]
    # run the ping command
    result = subprocess.run(ping_command, capture_output=True, text=True)
    # assume the target is not reachable by default
    is_reachable = False
    ping_duration = None
    # if the ping worked
    if result.returncode == 0:
        is_reachable = True
        # search the output text for the ping time
        match = re.search(r'time=(\d+)ms', result.stdout)
        if match:
            ping_duration = match.group(1)  # get only the number in milliseconds
    return is_reachable, ping_duration

# ---------------------------
# save the results to a log file
# ---------------------------
def save_log(target, internet_working, target_reachable, ping_time):
    # get the current time as a readable string
    now = datetime.datetime.now()
    time_string = now.strftime("%Y-%m-%d %H:%M:%S")
    # open the log file in append mode so it does not erase old logs
    log_file = "network_log.txt"
    with open(log_file, "a") as file:
        file.write(f"time {time_string}\n")
        file.write(f"target {target}\n")
        file.write(f"internet working {internet_working}\n")
        file.write(f"target reachable {target_reachable}\n")
        if ping_time:
            file.write(f"ping time {ping_time} ms\n")
        file.write("-" * 40 + "\n")

# ---------------------------
# main program
# ---------------------------
# step 1 ask for the target
user_target = get_target()
print("you entered", user_target)

# step 2 check if internet is working
internet_ok = check_internet()
print("internet working", internet_ok)

# step 3 check if the target is reachable and get ping time
reachable, ping_time = check_target(user_target)
print("target reachable", reachable)
if ping_time:
    print("ping time in ms", ping_time)

# step 4 save results to log file
save_log(user_target, internet_ok, reachable, ping_time)
print("all results saved to network_log.txt")
