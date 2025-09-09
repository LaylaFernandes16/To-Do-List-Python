import json

def TituloPrograma():
    print("-"*30)
    print("TO DO LIST".center(30))
    print("-"*30)

arquivo = "tarefas.json"

def Carregar():  # função que servirá para não perder tudo que já foi adicionado.
    try:
        with open(arquivo, "r", encoding= "UTF-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def Salvar(tarefas):
    with open(arquivo, "w") as f:
        json.dump(tarefas, f, indent = 4)

def AdicionarTarefas(tarefas): 
    tarefas = Carregar()
    nova = '1'
    while nova != '0':
        nova = input('Digite a tarefa (ou digite 0 para sair): ')
        if nova == '0':
            print()
            break
        else:
            tarefas.append({"tarefa": nova, "status": "pendente"})
            Salvar(tarefas)
        
'''def ListarTarefas():
    try:
        with open(arquivo, "r") as f:
            tarefas = json.load(f)  # transforma o conteúdo JSON em lista de dicionários.
            if not tarefas:
                print("Nenhuma tarefa encontrada.")
                return
            print("Lista de Tarefas:")
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa['tarefa']} - {tarefa['status']}")
    except FileNotFoundError:
        print("Arquivo de tarefas não encontrado.")'''

# programa principal
TituloPrograma()

tarefas = Carregar()
"""ListarTarefas()"""
print("\n 1 - Adicionar tarefa\n 2 - Listar tarefas\n 3 - Concluir tarefa\n 4 - Remover tarefa\n 0 - Sair")

while True:
    funcao = int(input(f'Você deseja executar qual função: ')) # adicionar um erro caso o usuario coloque uma letra.

    if funcao == 1:
        AdicionarTarefas(tarefas)

    elif funcao == 2:
        if not tarefas:
            print('Nenhuma tarefa pendente')
        else:
            for i in tarefas:
                print(f'{i}', end = ' ')
            print()

    elif funcao == 3: 
        print('função conluir tarefa') #  será colocada

    elif funcao == 4: 
        print('função remover tarefa') #  será colocada

    elif funcao == 0: 
        break

    else: 
        print("ERRO!! Leia as alternativas novamente: ")
        print(" 1 - Adicionar tarefa\n 2 - Listar tarefas\n 3 - Concluir tarefa\n 4 - Remover tarefa\n 0 - Sair")