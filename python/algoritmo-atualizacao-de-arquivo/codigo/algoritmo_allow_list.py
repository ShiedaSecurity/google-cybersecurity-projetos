remove_list = ["192.168.97.225", "192.168.158.170", "192.168.201.40", "192.168.58.57"]

import_file = "allow_list.txt"

with open(import_file, "r") as file:
    ip_addresses = file.read()

print("Conteúdo do arquivo:")
print(ip_addresses)

ip_addresses = ip_addresses.split()
print("Lista:", ip_addresses)

for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

print("Lista depois de remover:", ip_addresses)

ip_addresses = "\n".join(ip_addresses)

with open(import_file, "w") as file:
    file.write(ip_addresses)

with open(import_file, "r") as file:
    text = file.read()

print("Arquivo atualizado:")
print(text)
