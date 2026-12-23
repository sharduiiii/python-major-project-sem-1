"""
Project: METERSLIP
Purpose: Smart Meter Reading Receipt Printer
"""

# Welcome message
print("=" * 40)
print("       WELCOME TO METERSLIP")
print("   SMART METER READING RECEIPT")
print("=" * 40)

# Collect resident details
flat_number = input("Enter Flat Number: ")
resident_name = input("Enter Resident Name: ")

# Collect previous and current meter readings
previous_reading = int(input("Enter Previous Meter Reading: "))
current_reading = int(input("Enter Current Meter Reading: "))

# Calculate electricity units consumed
units_consumed = current_reading - previous_reading

# Display the electricity receipt
print("\n", "=" * 40, sep="")
print("          ELECTRICITY RECEIPT")
print("=" * 40)

print("Flat Number      :", flat_number)
print("Resident Name    :", resident_name)
print("Previous Reading :", previous_reading)
print("Current Reading  :", current_reading)
print("Units Consumed   :", units_consumed)

print("=" * 40)
print("          THANK YOU!")
print("=" * 40, end="\n")
