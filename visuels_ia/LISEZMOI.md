# Visuels illustrés gratuits (FLUX.2 klein 4B, Apache-2.0, CPU)
Installation (~5 min) :
  python3 -m venv /tmp/fx && /tmp/fx/bin/pip install torch transformers accelerate safetensors sentencepiece pillow huggingface_hub git+https://github.com/huggingface/diffusers
  python3 -c "from huggingface_hub import snapshot_download as s; s('black-forest-labs/FLUX.2-klein-4B', local_dir='/tmp/klein', allow_patterns=['model_index.json','scheduler/*','text_encoder/*','tokenizer/*','transformer/*','vae/*'])"   # 15 Go
Génération : /tmp/fx/bin/python klein.py jobs.json  (576x1024 : ~1 min/image, ~2.5 min avec image de référence)
- "ref": [image] = même personnage / même décor (cohérence des persos).
- Toujours ajouter "Unbranded, no logos, no letters." (sinon logos McDo).
- Ne jamais lancer en même temps qu'une génération de voix (RAM 15 Go).
montage.py = exemple de montage (zoom lent, flash, sous-titres) sur l'extrait Tribunal 1.

## Personnages qui parlent (13/12)
puppet.py : pour chaque perso, générer avec "ref" des variantes alignées ("Exact same image, same pose, same lighting: the only change is that ... mouth wide open / mouth round O / eyes closed").
Le masque = zone qui change entre base et variante ; la bouche suit le volume de la voix (fermée / O / ouverte), clignement toutes les ~3,4 s.
montage2.py = exemple complet (caméra qui respire, sursaut sur les mots forts).
