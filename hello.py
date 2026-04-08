# This is my first Python script
print("Hello, Analyst!")
print("Welcome to Python for Cybersecurity!")

# Week 1 - Python Basics
# Author: <Your Name>
# Purpose: Print some basic info about the system

analyst_name = "Jordan"
organization = "EvilCorp Cyber Defense"
print("Analyst:", analyst_name)
print("Organization:", organization)

import platform
import os

print("\n--- System Information ---")
print("Hostname:", platform.node())
print("Operating System:", platform.system(), platform.release())
print("Current User:", os.getlogin())

analyst_name = input("Enter your name: ")
system_role = input("Enter this system's role (e.g., web server, workstation): ")

print(f"\nSecurity Report for {analyst_name}")
print("-------------------------------")
print("System Role:", system_role)
print("Hostname:", platform.node())
print("Operating System:", platform.system(), platform.release())
print("Current User:", os.getlogin())