import os
import shutil
from pathlib import Path


ROOT_PATH = Path(__file__).parent

print(ROOT_PATH.parent)

#criar um novo diretório
#os.mkdir (ROOT_PATH / 'novo-diretorio')

# criar novo arquivo
#arquivo = open(ROOT_PATH / "novo-arquivo1.txt", "w")

#fechar arquivo
#arquivo.close()


# renomear arquivo
#os.rename( ROOT_PATH / "novo-arquivo1.txt", ROOT_PATH / "alterado_novo1.txt")

# excluir/deletar arquivo
#os.remove(ROOT_PATH / "alterado_novo1.txt")

# mover arquivo de diretório
shutil.move(ROOT_PATH / "novo-arquivo1.txt", ROOT_PATH / "novo-diretorio" / "novo-arquivo1.txt")