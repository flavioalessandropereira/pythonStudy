from pathlib import Path

# try:
#     arqvuivo = open("meu_arquivo.py")

# except FileNotFoundError as exc:
#     print('Arquivo não encontrado!')
#     print (exc)


# ROOT_PATH = Path(__file__).parent

# try:
#     arquivo = open (ROOT_PATH / "novo-diretorio")

# except (PermissionError, PermissionError) as exc:
#     print(f"Não foi possível abrir o arquivo: {exc}")


ROOT_PATH = Path(__file__).parent
try:
    arquivo = open (ROOT_PATH / "novo-diretorio" / "novo-arquivo.txt")

except FileNotFoundError as exc:
    print('Arquivo não encontrado!')
    print (exc)

except (PermissionError, PermissionError) as exc:
    print(f"Não foi possível abrir o arquivo: {exc}")

except IOError as exc:
    print(f"Erro ao abrir o arquivo. {exc}")

except Exception as exc:
    print(f'Algum problema ocorreu ao tentar abrir o arquivo. {exc}')