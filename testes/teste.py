'''arquivo = "tarefas.txt"
while True:

    texto = input("Digite algo para salvar ")
    with open (arquivo, "a", encoding= "utf-8") as f:
        input(texto + ''\n')'''
import json

arquivo = "teste.json"

def carregartarefas():
    try:
        with open(arquivo, "r", encoding = "UTF-8") as f:
            dados = json.load(f)
            return dados
    except FileNotFoundError:
         return []

def salvar(tarefas):
    with open(arquivo, "w", encoding = "UTF-8") as f:
        json.dump(tarefas, f, indent= 4)
         
def AdicionarTarefas(tarefas): 
    tarefas = carregartarefas()
    nova = '1'
    while nova != '0':
        nova = input("Digite a tarefa: ")
        if nova == '0':
            print()
            break
        else:
            tarefas.append([nova, "pendente"])
            salvar(tarefas)  #salva as tarefas atualizadas

tarefas = carregartarefas()
print (tarefas)
