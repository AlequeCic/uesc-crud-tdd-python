import unittest
from crud import GerenciadorClientes

class TestGerenciadorClientes(unittest.TestCase):

    def setUp(self):
        """Este método roda antes de CADA teste, garantindo um ambiente limpo (banco zerado)."""
        self.db = GerenciadorClientes()

    def test_adicionar_cliente(self):
        # Red-Green-Refactor: Testando o Create
        id_cliente = self.db.adicionar_cliente("Alecsander", "alec@email.com")
        self.assertEqual(id_cliente, 1)
        self.assertEqual(len(self.db.clientes), 1)

    def test_buscar_cliente(self):
        # Red-Green-Refactor: Testando o Read
        id_cliente = self.db.adicionar_cliente("Maria", "maria@email.com")
        cliente = self.db.buscar_cliente(id_cliente)
        self.assertEqual(cliente["nome"], "Maria")

    def test_atualizar_cliente(self):
        # Red-Green-Refactor: Testando o Update
        id_cliente = self.db.adicionar_cliente("Pedro", "pedro@email.com")
        sucesso = self.db.atualizar_cliente(id_cliente, "Pedro Augusto", "novo@email.com")
        
        self.assertTrue(sucesso)
        cliente_atualizado = self.db.buscar_cliente(id_cliente)
        self.assertEqual(cliente_atualizado["nome"], "Pedro Augusto")

    def test_deletar_cliente(self):
        # Red-Green-Refactor: Testando o Delete
        id_cliente = self.db.adicionar_cliente("Ana", "ana@email.com")
        sucesso = self.db.deletar_cliente(id_cliente)
        
        self.assertTrue(sucesso)
        self.assertIsNone(self.db.buscar_cliente(id_cliente))

if __name__ == '__main__':
    unittest.main()