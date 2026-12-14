def mensagem(nome):
    print("executando mensagem")
    return f"OI {nome}"

def mensagem_longa(nome):
    print("executando mensagem longa")
    return f"Olá tudo bem com vc {nome}?"

def executar(funcao, nome):
    print ("executando executar")
    return funcao(nome)

print("========================================")
executar(mensagem,"Felipe")
print("========================================")

print(executar(mensagem,"Felipe"))
print("========================================")

print(executar(mensagem_longa,"Felipe"))
print("========================================")