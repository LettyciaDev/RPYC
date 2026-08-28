import rpyc

MENU = """
1 - Somar dois numeros
2 - Transformar texto em maiusculas
3 - Adicionar item na lista remota
4 - Remover item da lista remota
5 - Listar itens da lista remota
6 - Demorar N segundos (RPC sincrono)
7 - Multiplicar dois numeros
8 - Contar caracteres de um texto
0 - Sair
Escolha uma opcao: """


def conectar():
    try:
        return rpyc.connect("localhost", 18861)
    except ConnectionRefusedError:
        print("[cliente] ERRO: nao foi possivel conectar ao servidor "
              "(ele esta rodando? porta 18861 esta aberta?)")
        return None


def main():
    conn = conectar()
    if conn is None:
        return

    while True:
        try:
            opcao = input(MENU).strip()

            if opcao == "0":
                break

            elif opcao == "1":
                a = float(input("a: "))
                b = float(input("b: "))
                print("[cliente] chamando conn.root.somar(...) - vou esperar a resposta do servidor")
                resultado = conn.root.somar(a, b)
                print(f"[cliente] resultado recebido do servidor: {resultado}")

            elif opcao == "2":
                texto = input("texto: ")
                resultado = conn.root.maiusculas(texto)
                print(f"[cliente] resultado recebido do servidor: {resultado}")

            elif opcao == "3":
                item = input("item a adicionar: ")
                lista = conn.root.adicionar_item(item)
                print(f"[cliente] lista retornada pelo servidor: {list(lista)}")

            elif opcao == "4":
                item = input("item a remover: ")
                lista = conn.root.remover_item(item)
                print(f"[cliente] lista retornada pelo servidor: {list(lista)}")

            elif opcao == "5":
                lista = conn.root.listar_itens()
                print(f"[cliente] lista retornada pelo servidor: {list(lista)}")

            elif opcao == "6":
                segundos = input("quantos segundos? ")
                print("[cliente] chamando conn.root.demorar(...) - bloqueando ate a resposta...")
                import time
                inicio = time.time()
                resultado = conn.root.demorar(segundos)
                fim = time.time()
                print(f"[cliente] resposta: {resultado} (esperei {fim - inicio:.2f}s parado, "
                      f"sem fazer mais nada)")

            elif opcao == "7":
                try:
                    a = float(input("a: "))
                    b = float(input("b: "))
                except ValueError:
                    print("[cliente] ERRO: digite numeros validos (ex: 3 ou 3.5)")
                    continue
                resultado = conn.root.multiplicar(a, b)
                print(f"[cliente] resultado recebido do servidor: {resultado}")

            elif opcao == "8":
                texto = input("texto: ")
                resultado = conn.root.contar_caracteres(texto)
                print(f"[cliente] resultado recebido do servidor: {resultado}")

            else:
                print("[cliente] opcao invalida")

        except EOFError:
            break
        except Exception as e:
            # Experimento 4: trata falha do servidor (conexao caiu, etc.)
            print(f"[cliente] ERRO ao chamar o servidor: {type(e).__name__}: {e}")
            print("[cliente] a conexao com o servidor parece ter caido. Tente reconectar.")
            conn = conectar()
            if conn is None:
                break

    print("[cliente] encerrando")


if __name__ == "__main__":
    main()