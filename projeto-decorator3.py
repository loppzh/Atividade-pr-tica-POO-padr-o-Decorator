from abc import ABC, abstractmethod
import os

class Bebida(ABC):
    def __init__(self):
        self.descricao = "Bebida desconhecida"

    @abstractmethod
    def get_descricao(self) -> str:
        pass

    @abstractmethod
    def get_preco(self) -> float:
        pass

class Caipira(Bebida):
    def __init__(self):
        super().__init__()
        self.descricao = "Caipira (base)"

    def get_descricao(self) -> str:
        return self.descricao

    def get_preco(self) -> float:
        return 20.0

class CaipirinhaPronta(Bebida):
    def __init__(self):
        super().__init__()
        self.descricao = "Caipirinha (Cachaça, Limão, Gelo e Açúcar)"
    
    def get_descricao(self) -> str:
        return self.descricao
    
    def get_preco(self) -> float:
        return 25.0

class AcrescimoDecorator(Bebida, ABC):
    def __init__(self, bebida: Bebida):
        super().__init__()
        self._bebida = bebida

    def get_descricao(self) -> str:
        return self._bebida.get_descricao()

    def get_preco(self) -> float:
        return self._bebida.get_preco()

class Saque(AcrescimoDecorator):
    def get_descricao(self) -> str:
        return self._bebida.get_descricao() + " + Saquê"
    def get_preco(self) -> float:
        return self._bebida.get_preco() + 8.0

class Vodka(AcrescimoDecorator):
    def get_descricao(self) -> str:
        return self._bebida.get_descricao() + " + Vodka"
    def get_preco(self) -> float:
        return self._bebida.get_preco() + 10.0

class Abacaxi(AcrescimoDecorator):
    def get_descricao(self) -> str:
        return self._bebida.get_descricao() + " + Abacaxi"
    def get_preco(self) -> float:
        return self._bebida.get_preco() + 4.0

class Kiwi(AcrescimoDecorator):
    def get_descricao(self) -> str:
        return self._bebida.get_descricao() + " + Kiwi"
    def get_preco(self) -> float:
        return self._bebida.get_preco() + 5.0

class Morango(AcrescimoDecorator):
    def get_descricao(self) -> str:
        return self._bebida.get_descricao() + " + Morango"
    def get_preco(self) -> float:
        return self._bebida.get_preco() + 6.0

class Acucar(AcrescimoDecorator):
    def get_descricao(self) -> str:
        return self._bebida.get_descricao() + " + Açúcar"
    def get_preco(self) -> float:
        return self._bebida.get_preco() + 0.50

class Adocante(AcrescimoDecorator):
    def get_descricao(self) -> str:
        return self._bebida.get_descricao() + " + Adoçante"
    def get_preco(self) -> float:
        return self._bebida.get_preco() + 1.0

BEBIDAS_BASE_MENU = {
    '1': {'nome': 'Caipira (para montar)', 'classe': Caipira, 'customizavel': True},
    '2': {'nome': 'Caipirinha (pronta)', 'classe': CaipirinhaPronta, 'customizavel': False},
}

ACRESCIMOS_MENU = {
    '1': {
        'nome_categoria': 'Bases Alcoólicas',
        'itens': {
            '1': {'nome': 'Saquê', 'classe': Saque, 'preco': 8.0},
            '2': {'nome': 'Vodka', 'classe': Vodka, 'preco': 10.0},
        }
    },
    '2': {
        'nome_categoria': 'Frutas',
        'itens': {
            '1': {'nome': 'Abacaxi', 'classe': Abacaxi, 'preco': 4.0},
            '2': {'nome': 'Kiwi', 'classe': Kiwi, 'preco': 5.0},
            '3': {'nome': 'Morango', 'classe': Morango, 'preco': 6.0},
        }
    },
    '3': {
        'nome_categoria': 'Extras',
        'itens': {
            '1': {'nome': 'Açúcar', 'classe': Acucar, 'preco': 0.50},
            '2': {'nome': 'Adoçante', 'classe': Adocante, 'preco': 1.0},
        }
    }
}

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_pedido_atual(bebida: Bebida):
    print("\n--- SEU PEDIDO ATUAL ---")
    print(f"Itens: {bebida.get_descricao()}")
    print(f"Preço: R$ {bebida.get_preco():.2f}")
    print("------------------------\n")

def executar_bar():
    while True:
        limpar_tela()
        print("========== BEM-VINDO AO RESSACA'S BAR ==========")
        print("Escolha sua bebida base:")
        
        for key, value in BEBIDAS_BASE_MENU.items():
            preco_base = value['classe']().get_preco()
            print(f"{key} - {value['nome']} (R$ {preco_base:.2f})")
        
        print("\n0 - Sair do programa")
        
        escolha_base = input(">> Digite sua escolha: ")

        if escolha_base.lower() in ['0', 'sair']:
            print("Obrigado pela visita!")
            break

        if escolha_base not in BEBIDAS_BASE_MENU:
            input("Opção inválida. Pressione Enter para tentar novamente...")
            continue

        item_escolhido = BEBIDAS_BASE_MENU[escolha_base]
        bebida_atual = item_escolhido['classe']()

        if not item_escolhido['customizavel']:
            limpar_tela()
            mostrar_pedido_atual(bebida_atual)
            input("Seu pedido está pronto! Pressione Enter para continuar...")
            continue

        while True:
            limpar_tela()
            mostrar_pedido_atual(bebida_atual)
            print("Escolha uma categoria de acréscimo:")
            
            for key, value in ACRESCIMOS_MENU.items():
                print(f"{key} - {value['nome_categoria']}")
            
            print("\n0 - Finalizar pedido")
            escolha_cat = input(">> Digite a categoria: ")

            if escolha_cat == '0':
                break
            
            if escolha_cat in ACRESCIMOS_MENU:
                while True:
                    limpar_tela()
                    categoria_selecionada = ACRESCIMOS_MENU[escolha_cat]
                    print(f"--- Itens em {categoria_selecionada['nome_categoria']} ---")
                    for key_item, item in categoria_selecionada['itens'].items():
                        print(f"{key_item} - {item['nome']} (+ R$ {item['preco']:.2f})")
                    print("\n0 - Voltar para as categorias")
                    
                    escolha_item = input(">> Escolha o item para adicionar: ")

                    if escolha_item == '0':
                        break

                    if escolha_item in categoria_selecionada['itens']:
                        item_info = categoria_selecionada['itens'][escolha_item]
                        bebida_atual = item_info['classe'](bebida_atual)
                        break 
                    else:
                        input("Item inválido. Pressione Enter para tentar novamente...")
            else:
                input("Categoria inválida. Pressione Enter para tentar novamente...")

        limpar_tela()
        print("\n========== PEDIDO FINALIZADO ==========")
        print(f"Descrição: {bebida_atual.get_descricao()}")
        print(f"Preço Total: R${bebida_atual.get_preco():.2f}")
        print("=======================================")
        input("\nSeu pedido está pronto! Pressione Enter para fazer um novo pedido...")

if __name__ == "__main__":
    executar_bar()