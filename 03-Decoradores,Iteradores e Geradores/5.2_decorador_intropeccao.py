import functools

def meu_decorador(funcao):
    @functools.wraps(funcao)
    def envelope(*args, **kwargs):
        funcao(*args, **kwargs)

    return envelope

# AÇÚCAR SINTÁTICO = USA DECORADORES DE MANEIRA MAIS SIMPLES COM O SIMBOLO @
@meu_decorador
def ola_mundo(nome, deve, idade):
    print (f'Olá mundo, {nome}, deve R$ {deve}, {idade} anos!')
    
print(ola_mundo.__name__)