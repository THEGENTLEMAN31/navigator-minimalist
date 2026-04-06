import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, quote
import os

class NavigateurTerminal:
    def __init__(self):
        self.historique = []
        self.memoire_liens = {}
        self.url_actuelle = ""

    def effacer_ecran(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def aller_a(self, url):
        if not url.startswith("http"):
            url = "https://" + url

        try:
            entetes = {'User-Agent': 'Mozilla/5.0'}
            reponse = requests.get(url, headers=entetes)
            reponse.raise_for_status() 
            
            self.url_actuelle = url
            self.historique.append(url)
            self.traiter_page(reponse.text, url)
        except Exception as e:
            print(f"\nErreur réseau : {e}")

    def traiter_page(self, code_html, url_actuelle):
        soup = BeautifulSoup(code_html, 'html.parser')
        
        # Nettoyage des éléments inutiles
        for balise in soup(["script", "style", "nav", "footer", "header", "form", "svg", "aside"]):
            balise.extract()

        # Indexation des liens avec numéros [1], [2]...
        self.memoire_liens.clear()
        numero_lien = 1
        for lien in soup.find_all('a'):
            adresse_cachee = lien.get('href')
            texte_visible = lien.get_text(strip=True)
            if adresse_cachee and texte_visible:
                self.memoire_liens[str(numero_lien)] = urljoin(url_actuelle, adresse_cachee)
                lien.string = f"[{numero_lien}] {texte_visible}"
                numero_lien += 1

        # Extraction et nettoyage du texte
        texte_final = soup.get_text(separator='\n')
        lignes = [l.strip() for l in texte_final.split('\n') if l.strip()]
        
        self.effacer_ecran()
        print(f"=== PAGE : {url_actuelle} ===\n")
        print("\n".join(lignes))
        print("\n" + "="*40)

    def demarrer(self):
        self.effacer_ecran()
        print("Navigateur Minimaliste")
        print("Commandes : URL, Numéro, 's [recherche]', 'd [mot]', 'r' (retour), 'q' (quitter)")
        
        while True:
            commande = input("\n> ").strip()
            if not commande: continue
            
            # Gestion de la recherche 's '
            if commande.lower().startswith('s '):
                requete = quote(commande[2:].strip())
                self.aller_a(f"https://html.duckduckgo.com/html/?q={requete}")
            
            # Gestion de la définition 'd '
            elif commande.lower().startswith('d '):
                self.aller_a(f"https://fr.wiktionary.org/wiki/{commande[2:].strip()}")

            elif commande.lower() == 'q':
                break
                
            elif commande.lower() == 'r':
                if len(self.historique) > 1:
                    self.historique.pop() # Enlever page actuelle
                    self.aller_a(self.historique.pop()) # Aller à la précédente
                else:
                    print("Pas d'historique.")
            
            elif commande.isdigit() and commande in self.memoire_liens:
                self.aller_a(self.memoire_liens[commande])
                
            else:
                self.aller_a(commande)

if __name__ == "__main__":
    mon_navigateur = NavigateurTerminal()
    mon_navigateur.demarrer()
