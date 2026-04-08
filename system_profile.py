# ============================================
# Mini System Profiler
# Author: Your Name Here
# Date: 04/08/2026
# Purpose: Collect and display system info
# for incident documentation and reporting
# ============================================

# Import modules needed to gather system information
import os
import platform
from datetime import datetime

# ---- Step 1: Ask the user for their information ----

# input() pauses the script and waits for the user to type something
analyst_name = input("Enter your name: ")
department = input("Enter your department: ")

# ---- Step 2: Gather system information automatically ----

# platform.node() returns the computer's network hostname
hostname = platform.node()

# platform.system() returns the OS name (Windows, Linux, Mac)
os_name = platform.system()

# os.getlogin() returns the currently logged-in username
current_user = os.getlogin()

# datetime.now() returns the current date and time
report_time = datetime.now()

# ---- Step 3: Print the System Profile Report ----

# "=" * 40 prints 40 equal signs in a row as a divider
print("=" * 40)
print("       System Profile Report")
print("=" * 40)

# Print the date and time the report was generated
print(f"Report Generated: {report_time}")

# Print the analyst's information they entered
print(f"Analyst Name:     {analyst_name}")
print(f"Department:       {department}")

# Print a divider to separate sections
print("-" * 40)

# Print the system information gathered automatically
print(f"Hostname:         {hostname}")
print(f"Operating System: {os_name}")
print(f"Current User:     {current_user}")

# ---- Step 4: Print completion message ----

print("=" * 40)
print("Report generated successfully!")
print("=" * 40)

# ---use datetime to print the current date ---
from datetime import datetime
print("Report Generated:", datetime.now())