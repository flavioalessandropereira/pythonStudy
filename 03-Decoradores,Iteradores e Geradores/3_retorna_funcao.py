def calculadora_fap():

    def somar(a,b):
        soma = a + b
        return print(f'{a} + {b} = ',soma)
    somar(2,3)

#explicacao do dioMe
def calculadora(operacao):

    def soma(a,b):
        return a + b
    
    def sub (a,b):
        return a - b

    def mult (a,b):
        return a * b
    
    def div (a,b):
        return a / b

    match operacao:
        case "+":
            return soma
        
        case "-":
            return sub
        
        case "*":
            return mult
        
        case "/":
            return div

print("\n+++++++++++++++++++++++++++")

print(calculadora("+")(7,9))

print("+++++++++++++++++++++++++++")

#criar uma variavel op
op = calculadora("+")
print(op(4,3))
print("+++++++++++++++++++++++++++")

op = calculadora("-")
print(op(4,3))
print("+++++++++++++++++++++++++++")

op = calculadora("*")
print(op(4,3))
print("+++++++++++++++++++++++++++")

op = calculadora("/")
print(op(4,3))
print("+++++++++++++++++++++++++++")

calculadora_fap()