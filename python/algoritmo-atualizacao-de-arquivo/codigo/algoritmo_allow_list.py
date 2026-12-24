# Laboratório: Criar outro algoritmo
# Objetivo: tirar da allow list os IPs que não podem mais acessar

# lista de IPs que têm que ser removidos
remove_list = ["192.168.97.225", "192.168.158.170", "192.168.201.40", "192.168.58.57"]

# Tarefa 2 - abrir o arquivo
import_file = "allow_list.txt"

with open(import_file, "r") as file:
    # Tarefa 3 - ler o conteúdo
    ip_addresses = file.read()

print("Conteúdo do arquivo:")
print(ip_addresses)

# Tarefa 4 - transformar a string em lista
ip_addresses = ip_addresses.split()
print("Lista:", ip_addresses)

# Tarefas 5 e 6 - percorrer a remove_list e tirar os IPs
for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

print("Lista depois de remover:", ip_addresses)

# Tarefa 7 - voltar para string e gravar no arquivo
ip_addresses = "\n".join(ip_addresses)

with open(import_file, "w") as file:
    file.write(ip_addresses)

# conferindo se o arquivo mudou
with open(import_file, "r") as file:
    text = file.read()

print("Arquivo atualizado:")
print(text)
