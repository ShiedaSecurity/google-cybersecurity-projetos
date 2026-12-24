# Algoritmo para atualizar a lista de permissões (allow list)
# Google Cybersecurity Professional Certificate

# Nome do arquivo com a lista de permissões
import_file = "allow_list.txt"

# Lista de IPs que devem perder o acesso
# (no laboratório, essa lista já vinha pronta; aqui uso valores de exemplo)
remove_list = ["192.168.97.225", "192.168.158.170", "192.168.201.40", "192.168.58.57"]

# Abre o arquivo para leitura e lê o conteúdo como uma string
with open(import_file, "r") as file:
    ip_addresses = file.read()

# Converte a string em uma lista de IPs
ip_addresses = ip_addresses.split()

# Remove da lista os IPs que estão na remove_list
for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

# Converte a lista de volta em string, um IP por linha
ip_addresses = "\n".join(ip_addresses)

# Grava a lista atualizada no arquivo
with open(import_file, "w") as file:
    file.write(ip_addresses)
