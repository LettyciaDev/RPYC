import time
import rpyc
from rpyc.utils.server import ThreadedServer


class CalculadoraService(rpyc.Service):
    lista_compartilhada = []

    def on_connect(self, conn):
        print(f"[servidor] cliente conectado")

    def on_disconnect(self, conn):
        print(f"[servidor] cliente desconectado")

    # --- Experimento 1: chamada remota basica ---
    def exposed_somar(self, a, b):
        print(f"[servidor] executando somar({a}, {b}) AQUI no servidor")
        return a + b

    def exposed_maiusculas(self, texto):
        print(f"[servidor] executando maiusculas('{texto}') AQUI no servidor")
        return str(texto).upper()

    # --- Novos metodos do desafio ---
    def exposed_multiplicar(self, a, b):
        print(f"[servidor] executando multiplicar({a}, {b}) AQUI no servidor")
        return a * b

    def exposed_contar_caracteres(self, texto):
        texto = str(texto)
        print(f"[servidor] executando contar_caracteres('{texto}') AQUI no servidor")
        return len(texto)

    # --- Experimento 2: estado remoto (lista fica no servidor) ---
    def exposed_adicionar_item(self, item):
        self.__class__.lista_compartilhada.append(item)
        print(f"[servidor] lista agora: {self.__class__.lista_compartilhada}")
        return self.__class__.lista_compartilhada

    def exposed_remover_item(self, item):
        if item in self.__class__.lista_compartilhada:
            self.__class__.lista_compartilhada.remove(item)
        print(f"[servidor] lista agora: {self.__class__.lista_compartilhada}")
        return self.__class__.lista_compartilhada

    def exposed_listar_itens(self):
        return self.__class__.lista_compartilhada

    # --- Experimento 3: RPC sincrono / bloqueio ---
    def exposed_demorar(self, segundos):
        print(f"[servidor] recebi pedido para demorar {segundos}s, dormindo...")
        time.sleep(int(segundos))
        print("[servidor] acordei, respondendo 'ok'")
        return "ok"


if __name__ == "__main__":
    server = ThreadedServer(
        CalculadoraService,
        port=18861,
        protocol_config={"allow_public_attrs": True},
    )
    print("[servidor] escutando em localhost:18861")
    server.start()