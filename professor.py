import random

# Lê os nomes dos quatro alunos (Quadro)
alunos = []
for i in range(4):
    nome = input(f"Digite o nome do aluno {i+1}: ")
    alunos.append(nome)

# Escolhe aleatoriamente um dos alunos
escolhido = random.choice(alunos)

# Mostra o resultado
print(f"O aluno escolhido para apagar o quadro foi: {escolhido}")



# Lê os nomes dos quatro alunos (Trabalho)
import random

alunos = []
for i in range(4):
    nome = input(f"Digite o nome do aluno {i+1}: ")
    alunos.append(nome)

# Embaralha a lista para definir a ordem de apresentação
random.shuffle(alunos)

# Mostra a ordem sorteada
print("Ordem de apresentação dos trabalhos:")
for posicao, aluno in enumerate(alunos, start=1):
    print(f"{posicao}º - {aluno}")
