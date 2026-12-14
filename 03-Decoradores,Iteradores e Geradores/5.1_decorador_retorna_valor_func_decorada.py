def meu_decorador(funcao):

    def envelope(*args, **kwargs):
        print('Faz algo antes de executar.')
        resultado = funcao(*args, **kwargs)
        print('Faz algo depois de executar.')
        return resultado

    return envelope

# AÇÚCAR SINTÁTICO = USA DECORADORES DE MANEIRA MAIS SIMPLES COM O SIMBOLO @
@meu_decorador
def ola_mundo(nome, deve, idade):
    print (f'Olá mundo, {nome}, deve R$ {deve}, {idade} anos!')
    return nome.upper()

resultado = ola_mundo("Felipe",1000,"22 anos")
print(resultado)