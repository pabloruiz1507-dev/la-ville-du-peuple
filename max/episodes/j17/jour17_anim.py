import sys, os, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "outils"))
import anim
from decors import rayons2, salon2, _defs

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j17"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def boutique():
    """Boutique de vêtements du centre commercial : mur rose, enseigne, portant de chemises, une seule chemise bleue."""
    s = _defs('<linearGradient id="murB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7D9E3"/><stop offset="1" stop-color="#EBB9CB"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#murB)"/>'
    for x in range(0, 1080, 90):
        s += f'<rect x="{x}" y="0" width="45" height="1250" fill="#fff" opacity=".18"/>'
    s += '<rect x="230" y="170" width="620" height="130" rx="22" fill="#1b1b1f" stroke="#F7C52B" stroke-width="9"/>'
    s += '<text x="540" y="262" font-family="Anton" font-size="76" fill="#F7C52B" text-anchor="middle">MODE &amp; CO 👔</text>'
    # guirlande de Noël
    s += '<path d="M0,120 Q270,190 540,120 T1080,120" fill="none" stroke="#2E7D32" stroke-width="16"/>'
    for i, x in enumerate(range(40, 1080, 80)):
        y = 120 + 35 * abs(((x % 540) - 270) / 270 - 0) * 0 + (25 if i % 2 else 40)
        s += f'<circle cx="{x}" cy="{y}" r="13" fill="{["#E8343A", "#F7C52B", "#2F6FD6"][i % 3]}" stroke="#1b1b1f" stroke-width="4"/>'
    # étagères de pulls pliés à gauche et à droite
    for x0 in (40, 860):
        s += f'<rect x="{x0}" y="380" width="180" height="560" fill="#C98B5E" stroke="#1b1b1f" stroke-width="7"/>'
        for k, y in enumerate((470, 630, 790)):
            s += f'<rect x="{x0}" y="{y+70}" width="180" height="16" fill="#8A5A36" stroke="#1b1b1f" stroke-width="4"/>'
            for j in range(2):
                c = ["#E85D7A", "#4C7CC4", "#F2C230", "#2E7D64", "#8E5CC2", "#E07A1F"][(k * 2 + j) % 6]
                s += f'<rect x="{x0+12+j*82}" y="{y}" width="74" height="70" rx="8" fill="{c}" stroke="#1b1b1f" stroke-width="5"/>'
    # portant de chemises
    s += '<path d="M280,470 L800,470" stroke="#9AA0A8" stroke-width="16" stroke-linecap="round"/><path d="M290,470 L290,1250 M790,470 L790,1250" stroke="#9AA0A8" stroke-width="14"/>'
    cols = ["#BFC5CC", "#BFC5CC", "#2F6FD6", "#BFC5CC", "#BFC5CC"]
    for i, c in enumerate(cols):
        x = 340 + i * 100
        s += f'<path d="M{x},470 q0,-25 15,-25" fill="none" stroke="#1b1b1f" stroke-width="5"/>'
        if c == "#BFC5CC":
            s += f'<path d="M{x-35},500 L{x+35},500" stroke="#1b1b1f" stroke-width="5"/>'   # cintre vide
        else:
            s += (f'<path d="M{x-70},520 L{x-20},490 L{x+20},490 L{x+70},520 L{x+60},580 L{x+45},575 L{x+45},760 L{x-45},760 L{x-45},575 L{x-60},580 Z" '
                  f'fill="{c}" stroke="#1b1b1f" stroke-width="6" stroke-linejoin="round"/>')
            s += f'<path d="M{x-20},490 L{x},530 L{x+20},490" fill="#fff" stroke="#1b1b1f" stroke-width="4"/><path d="M{x},530 L{x},760" stroke="#1b1b1f" stroke-width="3"/>'
            s += f'<g transform="rotate(10 {x+60} 600)"><rect x="{x+40}" y="590" width="120" height="66" rx="8" fill="#F7C52B" stroke="#1b1b1f" stroke-width="5"/><text x="{x+100}" y="640" font-family="Anton" font-size="40" fill="#E8343A" text-anchor="middle">15 €</text></g>'
    s += '<g transform="rotate(-5 540 400)"><rect x="380" y="350" width="320" height="70" rx="14" fill="#E8343A" stroke="#1b1b1f" stroke-width="6"/><text x="540" y="400" font-family="Anton" font-size="44" fill="#fff" text-anchor="middle">LA DERNIÈRE !</text></g>'
    s += '<rect x="0" y="1238" width="1080" height="16" fill="#1b1b1f"/>'
    # sol carrelé en perspective
    y0 = 1250
    s += f'<rect x="0" y="{y0}" width="1080" height="{1920-y0}" fill="#E9E4DA"/>'
    for i in range(-12, 13):
        x = 540 + i * 110
        s += f'<path d="M{540+(x-540)*0.6:.0f},{y0} L{540+(x-540)*3:.0f},1920" stroke="#C9C1B2" stroke-width="5"/>'
    for y in (y0 + 50, y0 + 130, y0 + 250, y0 + 420, y0 + 650):
        s += f'<path d="M0,{y} L1080,{y}" stroke="#C9C1B2" stroke-width="5"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')
CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:60px;color:#F7C52B">A 👔 LA CHEMISE + B 🎁 LE CADEAU</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">merci @anais__gthr<br>et @inss_21395_ !</div></div>')
ABO = tampon("👥 0 NOUVEL ABONNÉ = 0 €", "#555", 640, 3, 70)
DERNIERE = tampon("😱 UNE SEULE CHEMISE", "#E8343A", 300, -3, 80)
BATAILLE = tampon("🤜 BATAILLE DE CHEMISE 🤛", "#1b1b1f", 300, 3, 72)
GLOBE = ('<div style="position:absolute;left:0;right:0;top:330px;text-align:center">'
         '<svg width="420" height="460" viewBox="0 0 420 460"><ellipse cx="210" cy="420" rx="170" ry="34" fill="#000" opacity=".25"/>'
         '<path d="M70,360 L350,360 L380,430 L40,430 Z" fill="#8A5A36" stroke="#1b1b1f" stroke-width="8"/>'
         '<circle cx="210" cy="200" r="175" fill="#BFE6F5" stroke="#1b1b1f" stroke-width="9"/>'
         '<ellipse cx="210" cy="330" rx="140" ry="30" fill="#fff" stroke="#1b1b1f" stroke-width="5"/>'
         '<circle cx="175" cy="210" r="22" fill="#F6CFA8" stroke="#1b1b1f" stroke-width="5"/><path d="M160,235 L150,320 L200,320 L192,235 Z" fill="#2F6FD6" stroke="#1b1b1f" stroke-width="5"/>'
         '<circle cx="245" cy="210" r="22" fill="#F6CFA8" stroke="#1b1b1f" stroke-width="5"/><path d="M228,235 L210,320 L285,320 L262,235 Z" fill="#E85D7A" stroke="#1b1b1f" stroke-width="5"/>'
         '<path d="M192,250 L228,250" stroke="#1b1b1f" stroke-width="6"/><path d="M90,120 l6,0 M300,90 l6,0 M130,260 l6,0 M320,230 l6,0 M240,110 l6,0 M110,190 l6,0" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
         '<path d="M90,110 Q120,50 190,38" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".7"/></svg>'
         '<div><span style="background:#F7C52B;color:#1b1b1f;border:6px solid #1b1b1f;border-radius:16px;font-family:Anton;font-size:56px;padding:2px 26px">🎁 BOULE À NEIGE · 5 €</span></div></div>')
def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:52px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:50px;color:#F7C52B;margin-bottom:6px">POUR BATTRE KYLIAN, MAX…</div>'
        + opt("A", "👞 CHAUSSURES DE SOIRÉE", "12 €") + opt("B", "🤸 ROCK ACROBATIQUE AVEC MAMIE", "0 €") + opt("C", "🕵️ ESPIONNE LE PLAN DE KYLIAN", "0 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MC = dict(MS, tenue="chemise")
KY = dict(type="kylian")
MA = dict(type="mamie")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 17", intro=0.2,
         titre=('MAX ET KYLIAN<br>VEULENT LA<br><span class="r">MÊME</span> CHEMISE', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.15, expr="determine")},
         lignes=[("narr", "Une seule chemise bleue, deux garçons, et une mamie de soixante-dix-huit ans.", {"nosub": True}),
                 ("max", "Trente-cinq euros en poche, chemise bleue, j'arrive !", {"geste": {"max": "pouce"}, "expr": {"max": "joie"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Vous avez voté A et B, la chemise et le cadeau pour Inès, merci Anaïs et merci Inss !", {"ov": [CHOIX]}),
                 ("narr", "Zéro nouvel abonné, donc zéro euro de Mamie, il reste trente-cinq euros.", {"ov": [ABO], "float": "+0 € (ABONNÉS)", "expr": {"max": "gene"}})]),
    # 3. la boutique : la dernière chemise
    dict(bg=boutique, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=250, y=1000, s=0.9, expr="joie", regard=12),
                 "kylian": dict(KY, x=1450, y=990, s=0.9, expr="frime", regard=-12)},
         lignes=[("narr", "Au centre commercial, il reste une seule chemise bleue, pile la taille de Max.", {"ov": [DERNIERE]}),
                 ("kylian", "Lâche ça, le garçon qui brille, cette chemise est à moi !", {"move": {"kylian": (830, 990, 1.0)}, "expr": {"max": "choc"}}),
                 ("max", "Je l'ai touchée en premier, c'est la loi du magasin !", {"ov": [BATAILLE], "expr": {"max": "colere", "kylian": "colere"}})]),
    # 4. Mamie arrive
    dict(bg=boutique, cam=(1.03, 1.1, 540, 1000),
         persos={"max": dict(MS, x=200, y=1000, s=0.85, expr="colere", regard=12),
                 "kylian": dict(KY, x=880, y=990, s=0.85, expr="colere", regard=-12),
                 "mamie": dict(MA, x=-400, y=980, s=0.85, expr="joie", regard=0)},
         lignes=[("mamie", "Les garçons, en mille neuf cent soixante-quatre, j'ai gagné les soldes contre cinquante mamies !", {"move": {"mamie": (540, 980, 1.0)}, "expr": {"max": "choc", "kylian": "choc"}}),
                 ("narr", "Mamie attrape la chemise, file à la caisse, et paie avec l'argent de Max, moins quinze euros.", {"float": "−15 € (CHEMISE)", "hud": (20, 85)}),
                 ("kylian", "Pas grave, je prendrai la chemise rose avec des rennes qui clignotent.", {"expr": {"kylian": "triste", "max": "joie"}}),
                 ("mamie", "Excellent choix, mon petit, c'était ma préférée.", {"expr": {"kylian": "choc"}})]),
    # 5. essayage
    dict(bg=lambda: rayons2("#2BA84A", "#1A6E30"), cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MC, x=540, y=1000, s=1.1, expr="joie")},
         lignes=[("narr", "Max essaie la chemise, et là, tout le magasin se retourne, beauté plus cinq !", {"float": "✨ +5 BEAUTÉ", "hud": (20, 90), "geste": {"max": "pouce"}}),
                 ("max", "Je ressemble à un vrai acteur de film, avec une banane !", {"geste": {"max": "danse"}})]),
    # 6. le cadeau d'Inès
    dict(bg=salon2, cam=(1.0, 1.07, 540, 1000),
         persos={"max": dict(MC, x=280, y=1040, s=0.85, expr="joie", regard=12),
                 "mamie": dict(MA, x=800, y=1000, s=0.85, expr="joie", regard=-12)},
         lignes=[("narr", "Il reste vingt euros, et Max a trouvé le cadeau parfait pour Inès.", {}),
                 ("max", "Une boule à neige avec deux danseurs dedans, comme nous à la soirée !", {"ov": [GLOBE], "float": "−5 € (CADEAU)", "hud": (15, 90)}),
                 ("mamie", "Mon petit-fils est un romantique, je vais pleurer dans mon gilet.", {"expr": {"max": "gene"}})]),
    # 7. vote
    dict(bg=lambda: rayons2("#7A2E2E", "#5C2020"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MC, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Quinze euros, la soirée approche, Kylian prépare sa revanche, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Aidez-moi à battre Kylian à la soirée de Noël !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour17.mp4"), hud0=(17, 35, 85), pill="JOUR 17 · VOUS AVEZ CHOISI A + B", travail=TRAVAIL)
