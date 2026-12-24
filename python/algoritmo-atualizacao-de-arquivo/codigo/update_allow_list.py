# Algorithm to update the allow list
# Google Cybersecurity Professional Certificate

# Name of the file with the allow list
import_file = "allow_list.txt"

# IP addresses that should lose access
# (in the lab this list was given; here I use example values)
remove_list = ["192.168.97.225", "192.168.158.170", "192.168.201.40", "192.168.58.57"]

# Open the file for reading and read its content as a string
with open(import_file, "r") as file:
    ip_addresses = file.read()

# Convert the string into a list of IP addresses
ip_addresses = ip_addresses.split()

# Remove the IP addresses that are in remove_list
for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

# Convert the list back into a string, one IP address per line
ip_addresses = "\n".join(ip_addresses)

# Write the updated list to the file
with open(import_file, "w") as file:
    file.write(ip_addresses)
