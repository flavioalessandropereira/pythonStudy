arquivo = open("C:/Users/tamar/Desktop/3DZeroDoze/DioMe/pythonStudy/python/05-Maninupação de Arquivos/teste.txt", "w")

arquivo.write('Escrevendo dados em Python num novo arquivo.')

arquivo.writelines(["\n","escrevendo","\n", 'novo',"texto"]) #lista interável



arquivo.close()