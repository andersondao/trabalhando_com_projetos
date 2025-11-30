tarefas = []

while True:
    
    print("\n1. Adicionar tarefa\n2. Visualizar tarefas\n3. Remover tarefa\n4.Sair")
    opcao = input("Escolha uma opção: ")
            
    if opcao == "1":
        tarefa = input("Digite a tarefa: ").strip()
        if tarefa: #verifica se a string não está vazia
            tarefas.append(tarefa)
            print("Tarefa adicionada!")
        else:
            print("Erro: A tarefa não pode estar vazia.")

    elif opcao == "2":
        print("Tarefas:")
        if tarefas:
            for indice, valor in enumerate(tarefas, start=1):
                print(f"{indice}. {valor}")
        else:
            print("Nenhuma tarefa cadastrada.")

    elif opcao == "3":
        if not tarefas:
            print("Erro: Nenhuma tarefa para remover.")
            continue
        try:
            remover = int(input("Digite o número da tarefa a ser removida: ")) -1
            if 0 <= remover < len(tarefas):
                removida = tarefas.pop(remover)
                print(f"Tarefa '{removida}' removida")
            else:
                print("Erro: Índice inválido! Digite um número válido.")                
        except ValueError:
            print("Erro: Entrada inválida! Digite um número.")
    
    elif opcao == "4":
        print("Saindo do gerenciador de tarefas. Até mais!")
        break
    else:
        print("Erro: Opção inválida! Escolha uma opção entre 1 e 4.")
