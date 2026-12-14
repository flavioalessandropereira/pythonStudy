def principal():
    print("executando a função principal.")

    def funcao_interna():
        print("excecutando a funçao interna.")

    def funcao_2():
        print("executando a funcao 2.")

    # executando as funções
    funcao_interna()
    funcao_2()

principal()