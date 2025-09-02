import os

os.mkdir("Projetos")
print("Pasta criada!")


for i in range(1, 4):
    nome = f"matematica.txt"
    with open(nome, "w") as arq:
        arq.write("Conteúdo gerado por Python\n")
    print(f"{nome} criado")


arquivos = os.listdir()
for item in arquivos:
    print(item)


    os.rename("matematica.txt", "historia.txt")

if os.path.exists("historia.txt"):
    os.remove("historia.txt")
    print("Arquivo apagado")
else:
    print("Arquivo não encontrado")