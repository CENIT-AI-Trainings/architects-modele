# CENIT AI ARCHITECTS - Diagnostic (formateur)
# Copie ce fichier DANS LE MEME DOSSIER que le programme de l'eleve, puis lance :
#   Windows : py diagnostic.py        Mac : python3 diagnostic.py
# Ou donne le fichier a verifier :  py diagnostic.py first_call.py
# La cle n'est jamais affichee. Un seul appel tres court est envoye.
import ast
import glob
import os
import sys

URL_OK = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"
MODEL_OK = "openai/gpt-4o-mini"
problemes = []


def ok(msg):
    print("  [OK]", msg)


def ko(msg, solution):
    print("  [PROBLEME]", msg)
    print("     ->", solution)
    problemes.append(msg)


def lire_cle():
    cle = os.environ.get("AI_API_KEY", "")
    if cle and cle != cle.strip():
        ko("La cle contient un espace ou un retour a la ligne en trop (le programme de l'eleve sera refuse : code 401)",
           "Reenregistrer la cle en collant uniquement le code personnel (sk-or-cenit-...), sans espace avant ni apres.")
    if not cle and sys.platform == "win32":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                cle = winreg.QueryValueEx(k, "AI_API_KEY")[0]
                print("  [ATTENTION] La cle est enregistree, mais ce terminal ne la voit pas.")
                print("     -> Fermer COMPLETEMENT VS Code (et ce terminal), puis le rouvrir.")
        except OSError:
            pass
    return cle.strip()


def trouver_fichiers():
    if len(sys.argv) > 1:
        return sys.argv[1:]
    moi = os.path.basename(__file__)
    fichiers = []
    for f in sorted(glob.glob("*.py")):
        if f == moi or f == "verifier_api.py":
            continue
        try:
            if "API_URL" in open(f, encoding="utf-8", errors="replace").read():
                fichiers.append(f)
        except OSError:
            pass
    return fichiers


def valeurs(chemin):
    """Lit les valeurs de API_URL et MODEL dans le fichier, sans l'executer."""
    texte = open(chemin, encoding="utf-8", errors="replace").read()
    trouve = {}
    try:
        arbre = ast.parse(texte)
    except SyntaxError as e:
        ko(f"Erreur de syntaxe ligne {e.lineno} : {e.msg}",
           "Regarder cette ligne (guillemet, parenthese ou deux-points oublie).")
        return trouve, texte
    for noeud in arbre.body:
        if isinstance(noeud, ast.Assign) and isinstance(noeud.value, ast.Constant):
            for cible in noeud.targets:
                if isinstance(cible, ast.Name) and cible.id in ("API_URL", "MODEL"):
                    trouve[cible.id] = noeud.value.value
    return trouve, texte


def verifier_texte(nom, valeur, attendu):
    if valeur is None:
        ko(f"{nom} introuvable dans le fichier", f'Ajouter la ligne : {nom} = "{attendu}"')
        return False
    if valeur == attendu:
        ok(f"{nom} est correct")
        return True
    if valeur.strip() in ("", "..."):
        ko(f'{nom} vaut encore "{valeur}"', f'Remplacer par : {nom} = "{attendu}"')
    elif valeur.strip() == attendu:
        ko(f"{nom} contient un espace en trop", "Enlever les espaces entre les guillemets.")
    else:
        ko(f"{nom} ne correspond pas : {valeur!r}", f'Remplacer par : {nom} = "{attendu}"')
    return False


def tester_appel(url, model, cle):
    import requests
    print("\n3. Appel de test avec les valeurs du fichier")
    try:
        r = requests.post(
            url,
            headers={"Authorization": "Bearer " + cle},
            json={"model": model, "max_tokens": 10,
                  "messages": [{"role": "user", "content": "Say OK."}]},
            timeout=30,
        )
    except requests.exceptions.SSLError:
        ko("Connexion securisee bloquee (SSL)",
           "Le reseau filtre la passerelle CENIT : essayer le partage de connexion d'un telephone.")
        return
    except requests.exceptions.ProxyError:
        ko("Un proxy bloque la connexion", "Essayer le partage de connexion d'un telephone.")
        return
    except requests.exceptions.ConnectionError as e:
        if "getaddrinfo" in str(e) or "NameResolution" in str(e) or "resolve" in str(e):
            ko("Adresse introuvable (DNS)", "Faute dans l'adresse, ou pas d'Internet sur ce PC.")
        else:
            ko("Connexion impossible", "Verifier le Wi-Fi, puis essayer le partage de connexion.")
        return
    except requests.exceptions.Timeout:
        ko("Pas de reponse en 30 s", "Reseau trop lent : relancer ou changer de reseau.")
        return
    except requests.exceptions.RequestException as e:
        ko(f"Erreur reseau : {type(e).__name__}", "Envoyer ce nom au formateur.")
        return
    codes = {400: "Nom du modele faux (MODEL) ou requete mal ecrite.", 401: "Cle refusee : la reenregistrer.", 402: "Limite du jour, budget de l'eleve ou credit CENIT : voir le formateur.",
             404: "Adresse ou modele faux.", 429: "Trop d'appels : attendre."}
    if r.status_code == 200:
        ok("L'IA a repondu : " + r.json()["choices"][0]["message"]["content"].strip())
    else:
        ko(f"La passerelle repond le code {r.status_code}", codes.get(r.status_code, "Erreur inattendue."))


def main():
    print("DIAGNOSTIC CENIT · dossier :", os.getcwd())
    print("\n1. La cle")
    cle = lire_cle()
    if cle:
        ok("Cle trouvee" + (" (code personnel CENIT)" if cle.startswith("sk-or-cenit-") else ""))
        if not cle.startswith("sk-or-cenit-"):
            ko("La cle ne commence pas par sk-or-cenit-", "Mettre le code personnel de l'eleve dans le secret AI_API_KEY.")
    else:
        if os.environ.get("CODESPACES"):
            ko("Aucune cle AI_API_KEY dans ce codespace",
               "github.com > Settings > Codespaces > secret AI_API_KEY, cocher ce depot, "
               "puis F1 > Codespaces: Rebuild Container (ou arreter et rouvrir le codespace).")
        else:
            ko("Aucune cle AI_API_KEY", "Enregistrer la cle, puis rouvrir VS Code.")
    try:
        import requests  # noqa: F401
        ok("requests est installe")
    except ImportError:
        ko("requests n'est pas installe", "Lancer : py -m pip install requests (Mac : python3 -m pip install requests)")
        return

    fichiers = trouver_fichiers()
    print("\n2. Le fichier de l'eleve")
    if not fichiers:
        ko("Aucun fichier .py avec API_URL dans ce dossier",
           "Mettre diagnostic.py dans le dossier du programme, ou : py diagnostic.py chemin\\du\\fichier.py")
        return
    for f in fichiers:
        print(f"  Fichier : {os.path.abspath(f)}")
        brut = open(f, encoding="utf-8", errors="replace").read()
        if "\u201c" in brut or "\u201d" in brut:
            ko("Guillemets typographiques \u201c \u201d dans le fichier (souvent colles depuis Word ou WhatsApp)",
               'Les remplacer par des guillemets droits " tapes au clavier.')
        trouve, texte = valeurs(f)
        if not trouve and "API_URL" in texte:
            continue
        url_ok = verifier_texte("API_URL", trouve.get("API_URL"), URL_OK)
        model_ok = verifier_texte("MODEL", trouve.get("MODEL"), MODEL_OK)
        if "max_tokens" not in texte:
            print('  [CONSEIL] Ajouter "max_tokens": 200 dans data (cout limite).')
        # La cle n'est envoyee qu'a l'adresse de la passerelle CENIT, jamais a une adresse mal ecrite.
        if cle and url_ok and trouve.get("MODEL"):
            tester_appel(URL_OK, trouve["MODEL"], cle)
        elif cle and (not url_ok or not model_ok):
            print("\n3. Appel de test : saute, corriger d'abord les lignes ci-dessus.")
    print()
    if problemes:
        print(f"RESULTAT : {len(problemes)} probleme(s). Corriger, ENREGISTRER (Ctrl+S), puis relancer.")
    else:
        print("RESULTAT : tout est bon. Si le programme echoue encore, verifier qu'il est ENREGISTRE (Ctrl+S).")


if __name__ == "__main__":
    main()
