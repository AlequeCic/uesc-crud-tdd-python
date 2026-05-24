"""
Módulo de gerenciamento de clientes.
Contém a classe GerenciadorClientes para realizar operações CRUD em memória.
"""

class GerenciadorClientes:
    """
    Classe responsável por gerenciar operações de Create, Read, Update e Delete de clientes.
    """

    def __init__(self):
        """Inicializa o gerenciador com um dicionário vazio e um contador de IDs."""
        self.clientes = {}
        self.proximo_id = 1

    def adicionar_cliente(self, nome, email):
        """
        Adiciona um novo cliente ao sistema (Create).
        
        Args:
            nome (str): O nome do cliente.
            email (str): O e-mail do cliente.
            
        Returns:
            int: O ID gerado para o cliente cadastrado.
        """
        id_cliente = self.proximo_id
        self.clientes[id_cliente] = {"nome": nome, "email": email}
        self.proximo_id += 1
        return id_cliente

    def buscar_cliente(self, id_cliente):
        """
        Busca um cliente específico pelo seu ID (Read).
        """
        return self.clientes.get(id_cliente)

    def atualizar_cliente(self, id_cliente, novo_nome, novo_email):
        """
        Atualiza as informações de um cliente existente (Update).
        """
        if id_cliente in self.clientes:
            self.clientes[id_cliente] = {"nome": novo_nome, "email": novo_email}
            return True
        return False

    def deletar_cliente(self, id_cliente):
        """
        Remove um cliente do sistema (Delete).
        """
        if id_cliente in self.clientes:
            del self.clientes[id_cliente]
            return True
        return False