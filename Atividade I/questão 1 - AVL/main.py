from classes.classe_arvore_avl import arvore_avl


if __name__ == "__main__":
    arv = arvore_avl()
    valores = [30,20,40,10,25,35,50,5,15,15]
    for v in valores:
            arv.novo_no(v)
    print("árvore em pós-ordem:")
    arv.pos_ordem(arv.raiz)
    print("\n\n procurando folha 50 ou proximo")
    arv.procurar_folha(50, arv.raiz)
    print("\n \n removendo 20")
    arv.remover_no(20)
    print("\n arvore após remoção:")
    arv.pos_ordem(arv.raiz)

