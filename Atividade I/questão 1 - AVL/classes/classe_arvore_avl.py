from classes.classe_no import No
class arvore_avl:
    def __init__(self):
        self.raiz = None
        self.tamanho = 0
    def exibir_valores(self, no):
        if no:
            print(no.valor)
            self.exibir_valores(no.esquerda)
            self.exibir_valores(no.direita)
    def altura_no(self, no):
        if not no:
            return 0
        return no.altura
    def buscar_valor(self, valor, no):
        if not no:
            print("Valor não encontrado na árvore AVL.")
            return None
        if no.valor == valor:
            print("Valor encontrado na árvore AVL.")
            no.valor_guardado()
            return no
        if valor < no.valor:
            return self.buscar_valor(valor, no.esquerda)
        return self.buscar_valor(valor, no.direita)
    #balaneamentos para as operaçoes de remoção e inserção ou alteração
    def atualizar_altura_dos_pais(self, no):
        if no is self.raiz:
            self.raiz.altura = 1 + max(self.altura_no(self.raiz.esquerda), self.altura_no(self.raiz.direita))
            return 
        else:
            no.altura = 1 + max(self.altura_no(no.esquerda), self.altura_no(no.direita))
            self.atualizar_altura_dos_pais(no.pai)
   
    def rotacao_direita(self, pivot, asistente):
        old_parent = pivot.pai
        pivot.esquerda = asistente.direita
        if asistente.direita:
            asistente.direita.pai = pivot
        asistente.direita = pivot
        pivot.pai = asistente
        asistente.pai = old_parent
        if old_parent:
            if old_parent.esquerda is pivot:
                old_parent.esquerda = asistente
            else:
                old_parent.direita = asistente
        else:
            self.raiz = asistente
            
        pivot.altura = 1 + max(self.altura_no(pivot.esquerda), self.altura_no(pivot.direita))
        asistente.altura = 1 + max(self.altura_no(asistente.esquerda), self.altura_no(asistente.direita))
        return asistente
    def rotacao_esquerda(self, pivot, asistente):
        old_parent = pivot.pai
        pivot.direita = asistente.esquerda
        if asistente.esquerda:
            asistente.esquerda.pai = pivot
        asistente.esquerda = pivot
        pivot.pai = asistente
        asistente.pai = old_parent
        if old_parent:
            if old_parent.esquerda is pivot:
                old_parent.esquerda = asistente
            else:
                old_parent.direita = asistente
        else:
            self.raiz = asistente
            
        pivot.altura = 1 + max(self.altura_no(pivot.esquerda), self.altura_no(pivot.direita))
        asistente.altura = 1 + max(self.altura_no(asistente.esquerda), self.altura_no(asistente.direita))
        return asistente
    def dupla_rotacao_direita(self, pivot, asistente):
        pivot.esquerda = self.rotacao_esquerda(asistente, asistente.direita)
        return self.rotacao_direita(pivot, pivot.esquerda)
    def dupla_rotacao_esquerda(self, pivot, asistente):
        pivot.direita = self.rotacao_direita(asistente, asistente.esquerda)
        return self.rotacao_esquerda(pivot, pivot.direita)
    def verificar_balanceamento(self, no):
        if not no:
            return None
        altura_no_esquerda = self.altura_no(no.esquerda)
        altura_no_direita = self.altura_no(no.direita)
        if altura_no_esquerda - altura_no_direita > 1:
            if self.altura_no(no.esquerda.esquerda) >= self.altura_no(no.esquerda.direita):
                return self.rotacao_direita(no, no.esquerda)
            else:
                return self.dupla_rotacao_direita(no, no.esquerda)
        if altura_no_direita - altura_no_esquerda > 1:
            if self.altura_no(no.direita.direita) >= self.altura_no(no.direita.esquerda):
                return self.rotacao_esquerda(no, no.direita)
            else:
                return self.dupla_rotacao_esquerda(no, no.direita)
        # já balanceada: retornar o próprio nó para permitir reconexão pelo chamador
        return no

    def minimo(self, no):
        if not no:
            return None
        atual = no
        while atual.esquerda:
            atual = atual.esquerda
        return atual
    

    def procurar_folha(self, valor, no):
        if not no:
            return None
        if valor == no.valor:
            print("valor já existe na árvore AVL.")
            print(no.valor_guardado())
            return no
        if valor < no.valor:
            if not no.esquerda:
                print(no.valor_guardado())
                return no
            else:
             return self.procurar_folha(valor, no.esquerda)
        elif valor > no.valor:
            if not no.direita:
                print(no.valor_guardado())
                return no
            else:
                return self.procurar_folha(valor, no.direita)
        elif not no.esquerda and not no.direita:
            print(no.valor_guardado())
            return no


    def novo_no(self, valor):
        if not self.raiz:
            self.raiz = No(valor)
            self.tamanho += 1
            return self.raiz
        elif valor < self.raiz.valor and self.raiz.esquerda is None:
            self.raiz.esquerda = No(valor)
            self.raiz.esquerda.pai = self.raiz
            self.tamanho += 1
            self.atualizar_altura_dos_pais(self.raiz.esquerda)
            return self.raiz.esquerda
        elif valor > self.raiz.valor and self.raiz.direita is None:
            self.raiz.direita = No(valor)
            self.raiz.direita.pai = self.raiz
            self.tamanho += 1
            self.atualizar_altura_dos_pais(self.raiz.direita)
            return self.raiz.direita
        else:
            no_livre = self.procurar_folha(valor, self.raiz)
            if no_livre:
                if valor < no_livre.valor and no_livre.esquerda is None:
                    no_livre.esquerda = No(valor)
                    no_livre.esquerda.pai = no_livre
                    self.tamanho += 1
                    self.atualizar_altura_dos_pais(no_livre.esquerda)
                    self.verificar_balanceamento(no_livre)
                    return no_livre.esquerda
                elif valor > no_livre.valor and no_livre.direita is None:
                    no_livre.direita = No(valor)
                    no_livre.direita.pai = no_livre
                    self.tamanho += 1
                    self.atualizar_altura_dos_pais(no_livre.direita)
                    self.verificar_balanceamento(no_livre)

                    return no_livre.direita
                
                
    def atualizar_alturas_a_partir_da_base(self, no):
        if not no:
            return
        no.altura = 1 + max(self.altura_no(no.esquerda), self.altura_no(no.direita))
        self.atualizar_alturas_a_partir_da_base(no.pai)
    
    def remover_no(self, valor):
            no_a_remover = self.buscar_valor(valor, self.raiz)
            if not no_a_remover:
                print("Valor não encontrado na árvore AVL.")
                return

           
            if no_a_remover.esquerda and no_a_remover.direita:
                sucessor = self.minimo(no_a_remover.direita)
                
                no_a_remover.valor = sucessor.valor
          
                no_a_remover = sucessor

         
            pai_do_no = no_a_remover.pai
            filho_substituto = no_a_remover.esquerda if no_a_remover.esquerda else no_a_remover.direita

            if filho_substituto:
                filho_substituto.pai = pai_do_no

            if not pai_do_no:
              
                self.raiz = filho_substituto
                if self.raiz:
                    self.raiz.pai = None
            else:
                if pai_do_no.esquerda is no_a_remover:
                    pai_do_no.esquerda = filho_substituto
                else:
                    pai_do_no.direita = filho_substituto

        
            if self.tamanho > 0:
                self.tamanho -= 1

            p = pai_do_no
            while p:
                p.altura = 1 + max(self.altura_no(p.esquerda), self.altura_no(p.direita))
                novo_root = self.verificar_balanceamento(p)
         
                if novo_root:
                    if not novo_root.pai:
                        self.raiz = novo_root
                    else:
                        gp = novo_root.pai
              
                        pass
                p = novo_root.pai if novo_root else None
    def pos_ordem(self, no):

        if no:
         
            self.pos_ordem(no.esquerda)
            
 
            self.pos_ordem(no.direita)
            
  
            print(no.valor, end=' ')

