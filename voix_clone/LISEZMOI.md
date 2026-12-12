# Voix clonées gratuites (choisies par l'utilisateur le 12/12/2026)

Remplacent Edge et Gemini sur TOUS les comptes. Gratuit, illimité, aucun compte ni clé :
Qwen3-TTS (Apache 2.0) et Chatterbox (MIT) tournent sur le processeur du cloud et copient une voix de référence.
Il faut que huggingface.co et us.aws.cdn.hf.co soient autorisés dans le réseau (fait le 12/12).

## Récupérer l'outil (dans chaque session)
    cd /tmp && git clone -q --depth 1 -b claude/project-thread-ypb2hq https://github.com/pabloruiz1507-dev/la-ville-du-peuple vc && cp -r vc/voix_clone /tmp/voix_clone
    bash /tmp/voix_clone/INSTALL.sh

## Générer la voix d'un épisode (remplace make_voice_edge.py / make_voice.py)
    /tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py DOSSIER qwen charon        # Ville (voix 12)
    /tmp/cbv/bin/python /tmp/voix_clone/voix_clone.py DOSSIER chatterbox iapetus # France (voix 2)
    /tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py DOSSIER qwen-petit charon  # voix 17, plus rapide
Lit DOSSIER/script.txt, écrit DOSSIER/voix.mp3 + DOSSIER/voix_raw.json (même format que Edge : t, d, w).
4e argument optionnel = vitesse (ex. 1.06). Chaque phrase est relue par Whisper et régénérée si elle s'écarte du texte.
Durée : ~25 s de calcul par phrase (≈ 10 min pour 25 phrases). Ne JAMAIS lancer deux générations en même temps (10× plus lent).
Construire dans /tmp (stockage du projet plein), jamais de mp3/mp4 dans /mnt/project-files.

## Voix par compte
- Ville du Peuple : qwen + charon. France à repeupler : chatterbox + iapetus.
- Ski et clubs de foot : qwen + refs/<compte>.wav (copie de leur ancienne voix Gemini).
- Max : géré directement par max/outils/anim.py (moteur par défaut MOTEUR_VOIX=clone, voir anim.CLONE) :
  narrateur qwen-petit + charon ; Max/Inès/Mamie/Momo = qwen + refs/max_max|max_ines|max_mamie|max_momo.wav
  (8-11 s copiés de leurs anciennes voix Gemini Fenrir/Leda/Gacrux/Algenib) ; Kylian et nouveaux persos = Edge.
  anim.py appelle /tmp/qwv/bin/python /tmp/voix_clone/clone_lignes.py (toutes les répliques en un lot, modèles chargés une fois,
  chaque réplique relue par Whisper, cache c_*.wav/json dans max/cache_voix). Secours : MOTEUR_VOIX=edge.
Nouvelle référence : 7-10 s de voix propre (phrases entières), texte exact dans refs/textes.json.
