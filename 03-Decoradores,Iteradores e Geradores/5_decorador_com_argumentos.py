def meu_decorador(funcao):

    def envelope(*args, **kwargs):
        print('Faz algo antes de executar.')
        funcao(*args, **kwargs)
        print('Faz algo depois de executar.')

    return envelope

# AÇÚCAR SINTÁTICO = USA DECORADORES DE MANEIRA MAIS SIMPLES COM O SIMBOLO @
@meu_decorador
def ola_mundo(nome):
    print (f'Olá mundo, {nome}!')


print("---------------------------")

ola_mundo("Felipe")

print("---------------------------")
