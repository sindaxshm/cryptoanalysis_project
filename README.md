# Cryptanalyse Automatique de Communications Interceptées

**Projet Python – Cryptographie Classique & Cryptanalyse**

Ce projet simule l’interception d’un message chiffré sur un réseau, détecte automatiquement le chiffrement utilisé parmi quatre algorithmes classiques, le casse sans connaître la clé, et récupère le texte clair original.

## 🎯 Objectif
- Simuler une communication chiffrée (client/serveur avec sockets)
- Intercepter un message chiffré
- Identifier automatiquement le chiffrement utilisé
- Appliquer l’attaque adaptée pour récupérer la clé et le texte clair
- Présenter les résultats dans une interface web moderne (Streamlit)

## 🔐 Chiffrements Implémentés

1. **César** – Substitution monoalphabétique par décalage
2. **Affine** – Substitution monoalphabétique avec transformation linéaire (a×x + b mod 26)
3. **Transposition colonnaire** – Réarrangement des lettres selon une clé
4. **Playfair** – Chiffrement par digrammes avec grille 5×5 (le plus avancé)

## 🛠 Techniques de Cryptanalyse

- **César & Affine** : Force brute + analyse fréquentielle (chi-carré)
- **Transposition** : Recherche exhaustive des permutations de colonnes (longueur clé 4–8)
- **Playfair** : Recuit simulé (simulated annealing) avec plusieurs types de mutations (échange de lettres/lignes/colonnes, flips) + scoring par **quadgrammes anglais** (fichier `data/english_quadgrams.txt`)

## 🗂 Structure du Projet
cryptoanalysis_project/
├── app.py                      # Interface web Streamlit
├── main.py                     # Point d'entrée alternatif (optionnel)
├── ciphers/                    # Modules de chiffrement/déchiffrement
│   ├── caesar.py
│   ├── affine.py
│   ├── transposition.py
│   └── playfair.py
├── cryptanalysis/              # Modules de cassage
│   ├── crack_caesar.py
│   ├── crack_affine.py
│   ├── crack_transposition.py
│   ├── crack_playfair.py
│   └── detect_and_crack.py     # Détection automatique + comparaison scores
├── network/                    # Simulation réseau
│   ├── server.py               # Envoie un message chiffré aléatoire
│   └── client.py               # Intercepte le message
├── utils/                      # Outils communs
│   ├── common.py               # Nettoyage texte, conversions lettre ↔ nombre
│   ├── scoring.py              # Chi-carré + gestion scoring unifié
│   └── ngram_score.py          # Classe pour scoring quadgrammes (Playfair)
├── data/
│   ├── sample.txt              # Exemple de texte clair
│   └── english_quadgrams.txt   # Fichier de quadgrammes anglais (obligatoire)
├── tests/                      # Tests unitaires
│   ├── test_playfair.py
│   └── test_playfair_crack.py
└── README.md
text## 🚀 Installation & Lancement

1. **Cloner le projet**
   ```bash
   git clone <url-du-repo>
   cd cryptoanalysis_project

Créer et activer un environnement virtuelBashpython -m venv crypto_env
crypto_env\Scripts\activate    # Windows
# source crypto_env/bin/activate   # Linux/macOS
Installer les dépendancesBashpip install streamlit numpy
Placer le fichier de quadgrammes
Télécharger : http://practicalcryptography.com/media/cryptanalysis/files/english_quadgrams.txt.zip
Décompresser et placer english_quadgrams.txt dans le dossier data/

Lancer la démo complèteTerminal 1 – Serveur :Bashpython -m network.serverTerminal 2 – Interface web :Bashstreamlit run app.py→ Dans le navigateur :
Cliquez sur Intercept New Message
Puis sur Run Full Cryptanalysis
Le système détecte et casse automatiquement le message !


🧪 Tests Unitaires
Bashpython -m tests.test_playfair
python -m tests.test_playfair_crack
📊 Fonctionnalités Clés

Simulation réaliste d’interception réseau
Détection aveugle du chiffrement par comparaison de scores
Attaques adaptées et optimisées (notamment recuit simulé pour Playfair)
Interface Streamlit claire et interactive
Code modulaire, commenté et testable

🙏 Remerciements

Fichier quadgrammes : practicalcryptography.com
Inspiration cryptanalyse : diverses ressources académiques et projets open-source

Projet réalisé en Python 3.14 – Janvier 2026
Enjoy la cryptanalyse ! 🔓