"""Supervision de disponibilité (étape 4 du TP 5) : /health toutes les 10 s, alerte si le code n'est pas 200."""
import os
import time
import urllib.error
import urllib.request

URL = os.getenv("API_URL", "http://localhost:8000") + "/health"
INTERVALLE = 10          # secondes
echecs = 0

while True:
    try:
        with urllib.request.urlopen(URL, timeout=3) as reponse:
            code = reponse.status
    except urllib.error.HTTPError as erreur:
        code = erreur.code   # l'API répond, mais avec une erreur (ex. 500)
    except OSError:
        code = None      # API injoignable (conteneur arrêté, réseau, délai dépassé...)

    heure = time.strftime("%H:%M:%S")
    if code == 200:
        if echecs:
            print(heure, f"RÉTABLI après {echecs} échec(s)", flush=True)
        echecs = 0
        print(heure, "OK", flush=True)
    else:
        echecs += 1
        print(heure, f"ALERTE : /health a répondu {code} (échec n° {echecs})", flush=True)
    time.sleep(INTERVALLE)
