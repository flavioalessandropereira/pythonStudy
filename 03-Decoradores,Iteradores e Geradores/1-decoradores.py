def dizer_oi(nome):
    return f"Oi {nome}"

def incentivar_aprender(nome):
    return f"Oi {nome}, vamos aprender Python juntos!"

def mensagem_para_flavio(funcao_mensagem):
    return funcao_mensagem ("Flavio")

resultado1 = mensagem_para_flavio(dizer_oi)
resultado2 = mensagem_para_flavio(incentivar_aprender)

print(f'{resultado1}\n{resultado2}')
