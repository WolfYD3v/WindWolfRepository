#!/bin/bash

cd "$(dirname "$0")"


if [ -d ".venv" ]; then
    source .venv/bin/activate
    echo "Environnement virtuel activé."
else
    echo "Pas d'environnement virtuel 'venv' trouvé. Lancement direct du script Python."
fi

python3 brower.py
