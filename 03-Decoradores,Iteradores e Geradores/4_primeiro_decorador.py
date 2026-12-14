def meu_decorador(funcao):

    def envelope():
        print('Faz algo antes de começar.')
        funcao()
        print('Faz algo depois de começar.')

    return envelope

def ola_mundo():
    print ('Olá mundo!')


def ola_mundo1():
    print('Olá mundo1 !')



print("---------------------------")
ola_mundo()
print("---------------------------")

ola_mundo1()

print("---------------------------")

ola_mundo = meu_decorador(ola_mundo)
ola_mundo()

print("---------------------------")
