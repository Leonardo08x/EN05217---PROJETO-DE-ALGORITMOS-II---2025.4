RED = True
BLACK = False

class Node:
    def __init__(self, key, val=None, color=RED):
        self.key = key
        self.val = val
        self.left = None
        self.right = None
        self.color = color

class RedBlackTree:
    def __init__(self):
        self.root = None

    def is_red(self, node):
        if node is None: return False
        return node.color == RED

    # Rotações e Ajuste de Cores
    def rotate_left(self, h):
        x = h.right
        h.right = x.left
        x.left = h
        x.color = h.color
        h.color = RED
        return x

    def rotate_right(self, h):
        x = h.left
        h.left = x.right
        x.right = h
        x.color = h.color
        h.color = RED
        return x

    def flip_colors(self, h):
        h.color = RED
        h.left.color = BLACK
        h.right.color = BLACK

    # INSERIR
    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)
        self.root.color = BLACK

    def _insert_recursive(self, h, key):
        if h is None:
            return Node(key)

        # Busca o local de inserção
        if key < h.key:
            h.left = self._insert_recursive(h.left, key)
        elif key > h.key:
            h.right = self._insert_recursive(h.right, key)
        
        # Se o filho direito é vermelho e o esquerdo é preto, então Rotação à Esquerda
        if self.is_red(h.right) and not self.is_red(h.left):
            h = self.rotate_left(h)
        # Se filho esquerdo e neto esquerdo são vermelhos, então Rotação à Direita
        if self.is_red(h.left) and self.is_red(h.left.left):
            h = self.rotate_right(h)
        # 3. Se ambos os filhos são vermelhos, então Troca as cores
        if self.is_red(h.left) and self.is_red(h.right):
            self.flip_colors(h)

        return h

    # REMOVER
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, root, key):
        if root is None: return root

        if key < root.key:
            root.left = self._delete_recursive(root.left, key)
        elif key > root.key:
            root.right = self._delete_recursive(root.right, key)
        else:
            # Caso 1: Nó sem filhos ou com 1 filho
            if root.left is None: return root.right
            if root.right is None: return root.left
            
            # Caso 2: Nó com 2 filhos
            temp = self._min_value_node(root.right)
            root.key = temp.key
            root.right = self._delete_recursive(root.right, temp.key)
        return root

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # PESQUISAR
    def search(self, key):
        current = self.root
        while current:
            if key == current.key:
                return True
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return False

    # MOSTRAR
    def print_tree(self):
        print("\n--- Visualização da Árvore ---")
        if self.root is None:
            print("(Árvore vazia)")
        else:
            self._print_pretty(self.root, "", True)
        print("------------------------------")

    def _print_pretty(self, node, prefix, is_last):
        if node is None:
            return

        sys.stdout.write(prefix)
        
        # Define os caracteres de conexão
        if is_last:
            sys.stdout.write("└── ")
            new_prefix = prefix + "    "
        else:
            sys.stdout.write("├── ")
            new_prefix = prefix + "│   "

        # Cor e Valor
        s_color = "\033[91m(V)\033[0m" if node.color else "\033[90m(P)\033[0m" # (V) em Vermelho, (P) em Cinza
        print(f"{node.key} {s_color}")

        # Recursão para os filhos
        children = []
        if node.left: children.append(node.left)
        if node.right: children.append(node.right)

        for i, child in enumerate(children):
            is_last_child = (i == len(children) - 1)
            self._print_pretty(child, new_prefix, is_last_child)

# Teste
import sys
if __name__ == "__main__":
    tree = RedBlackTree()
    
    # Inserção
    print("Inserindo: 10, 20, 30, 15")
    for n in [10, 20, 30, 15]:
        tree.insert(n)
    
    tree.print_tree()
    
    # Pesquisa
    print(f"\nTem o número 15? {tree.search(15)}")
    print(f"Tem o número 99? {tree.search(99)}")

    # Remoção
    print("\nRemovendo 20...")
    tree.delete(20)
    tree.print_tree()