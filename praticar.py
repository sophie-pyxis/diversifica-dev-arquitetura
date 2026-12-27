"""Practise a lesson on your own machine, with nothing to install and no account.

python praticar.py contar          creates practice/contar/01.py to 15.py
python praticar.py contar          run it again after you edit: it checks every file
python praticar.py contar 4        checks one exercise and shows what is missing
python praticar.py contar --pt     em português, na pasta pratica/contar
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "ferramentas"))
import pratica

if __name__ == "__main__":
    sys.exit(pratica.linha_de_comando(sys.argv[1:]))
