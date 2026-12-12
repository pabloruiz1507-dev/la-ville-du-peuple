# Voix off sans Gemini (depuis le 04/12/2026)

Gemini TTS n'a plus de crédit depuis le 24/11. Toutes les voix passent par **Edge TTS** (gratuit, sans clé, `pip install edge-tts`,
utilise HTTPS_PROXY dans le cloud). Edge lit exactement le texte et donne le minutage de chaque mot : `verifier_voix.py`,
`align_words.py` et `make_voice.py` (qui appellent Gemini) ne sont plus utilisés.
Voix Edge françaises qui existent encore : fr-FR-Yves, fr-FR-Yvette, fr-BE-Gerard, fr-BE-Charline, fr-CH-Fabrice, fr-CH-Ariane,
fr-CA-Antoine, fr-CA-Jean, fr-CA-Thierry, fr-CA-Sylvie (Henri, Remy, Denise, Vivienne renvoient Yves ou n'existent plus).

## La France à repeupler
Voix **fr-CH-FabriceNeural** (choisie par l'utilisateur le 04/12). Étape voix :
`pip install edge-tts && cp /mnt/project-files/make_voice_edge.py /mnt/project-files/outils/ && python3 ../outils/make_voice_edge.py epNN fr-CH-FabriceNeural +8%`
Ne plus lancer verifier_voix.py. Garder la relecture de 4-6 images.

## La Ville du Peuple (dossier episodes/, ancienne voix Gemini Charon)
Voix **fr-BE-GerardNeural** (homme, posé, différent de Fabrice pour ne pas confondre les comptes). Remplace l'étape voix :
`python3 /mnt/project-files/outils/make_voice_edge.py episodes/epNN fr-BE-GerardNeural +8%`
(produit voix.mp3 + voix_raw.json comme avant ; ne plus lancer verifier_voix.py ni align_words.py).
**Premier épisode avec la nouvelle voix** : ajouter en 2e ligne du script une excuse drôle, par exemple :
« Oui, ma voix a changé : l'ancien narrateur voulait une maison dans la ville, mais il n'y avait plus de place. »

## 30 jours pour Max (max/)
`max/outils/anim.py` est remplacé par `/mnt/project-files/anim_max_edge.py` : il utilise Edge par défaut (MOTEUR_VOIX=gemini
pour revenir à Gemini) et saute la vérification Gemini. Casting :
narrateur fr-BE-GerardNeural +4 % ; Max fr-FR-YvesNeural +6 % +22 Hz ; Inès fr-FR-YvetteNeural +4 % +6 Hz ;
Mamie Jo fr-CH-ArianeNeural -12 % -14 Hz ; Momo fr-CA-AntoineNeural -8 Hz.
Vider `max/cache_voix` n'est pas nécessaire (le cache est indexé par voix + texte).
La règle « pas de voix Microsoft (trop robotique) » de max/PROCEDURE.md est levée tant que Gemini n'a pas de crédit.
**Premier épisode avec les nouvelles voix** : réplique du narrateur au début, par exemple :
« Oui, nos voix ont changé. Max a mué. Inès a mué. Même Mamie a mué. »
