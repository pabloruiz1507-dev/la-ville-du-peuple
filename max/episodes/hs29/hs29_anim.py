import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from persos import K
from decors import rayons2, _defs

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs29"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def rue_nuit(porte="#2E7D4F", fenetres=1, nom=""):
    """Rue de nuit en hiver : ciel étoilé, façade avec porte (couronne de Noël), guirlande, neige au sol et qui tombe."""
    s = _defs('<linearGradient id="cielN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1440"/><stop offset="1" stop-color="#2B3A7A"/></linearGradient>'
              '<radialGradient id="halo" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".75"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></radialGradient>')
    s += '<rect width="1080" height="1920" fill="url(#cielN)"/>'
    for i in range(30):
        s += f'<circle cx="{(i*173)%1080}" cy="{40+(i*97)%420}" r="{3+(i%3)}" fill="#fff" opacity=".8"/>'
    s += '<circle cx="860" cy="170" r="70" fill="#FFF4D0" stroke="#1b1b1f" stroke-width="6"/>'
    # façade
    s += '<path d="M120,560 L540,330 L960,560 Z" fill="#7A2E2E" stroke="#1b1b1f" stroke-width="9"/>'
    s += '<path d="M110,560 Q540,500 970,560 L970,585 L110,585 Z" fill="#fff" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<rect x="150" y="575" width="780" height="560" fill="#E9D2A8" stroke="#1b1b1f" stroke-width="9"/>'
    for j in range(6):
        s += f'<path d="M150,{640+j*85} L930,{640+j*85}" stroke="#CDB07E" stroke-width="4" opacity=".6"/>'
    # fenêtres
    for k, x in enumerate((200, 730)):
        lit = k < fenetres
        s += f'<circle cx="{x+75}" cy="760" r="170" fill="url(#halo)" opacity="{1 if lit else 0}"/>'
        s += f'<rect x="{x}" y="660" width="150" height="190" rx="10" fill="{"#FFD86B" if lit else "#33406E"}" stroke="#1b1b1f" stroke-width="8"/>'
        s += f'<path d="M{x+75},660 L{x+75},850 M{x},755 L{x+150},755" stroke="#1b1b1f" stroke-width="7"/>'
    # porte + couronne
    s += f'<rect x="440" y="760" width="200" height="375" rx="16" fill="{porte}" stroke="#1b1b1f" stroke-width="9"/>'
    s += '<circle cx="610" cy="960" r="12" fill="#F7C52B" stroke="#1b1b1f" stroke-width="4"/>'
    s += '<circle cx="540" cy="850" r="52" fill="none" stroke="#2F8A3E" stroke-width="26"/><circle cx="540" cy="850" r="52" fill="none" stroke="#1b1b1f" stroke-width="4"/>'
    s += '<path d="M520,898 l20,-14 l20,14 l-10,20 l-10,-8 l-10,8 Z" fill="#E8343A" stroke="#1b1b1f" stroke-width="4"/>'
    if nom:
        s += f'<rect x="455" y="700" width="170" height="46" rx="10" fill="#fff" stroke="#1b1b1f" stroke-width="5"/><text x="540" y="736" text-anchor="middle" font-family="Anton" font-size="34" fill="#1b1b1f">{nom}</text>'
    # guirlande
    cols = ["#E8343A", "#F7C52B", "#3FD27A", "#5FA8FF"]
    s += '<path d="M150,600 Q345,660 540,600 T930,600" fill="none" stroke="#1b1b1f" stroke-width="4"/>'
    for i in range(13):
        x = 150 + i * 65
        y = 600 + 34 * __import__("math").sin(3.1416 * ((x - 150) % 390) / 390)
        s += f'<circle cx="{x}" cy="{y+10:.0f}" r="12" fill="{cols[i%4]}" stroke="#1b1b1f" stroke-width="3"/>'
    # sol enneigé + trottoir
    s += '<rect x="0" y="1130" width="1080" height="790" fill="#EEF4FF"/><path d="M0,1130 L1080,1130" stroke="#1b1b1f" stroke-width="7"/>'
    s += '<path d="M440,1135 L640,1135 L700,1200 L380,1200 Z" fill="#C9D6EE" stroke="#1b1b1f" stroke-width="6"/>'
    for i in range(14):
        s += f'<ellipse cx="{(i*151)%1080}" cy="{1250+(i*113)%640}" rx="60" ry="14" fill="#D6E2F7"/>'
    for i in range(45):
        s += f'<circle cx="{(i*211+37)%1080}" cy="{(i*131)%1700}" r="{5+(i%4)*2}" fill="#fff" opacity=".85"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


NOTES = tampon("🎵 VIIIVE LE VENT… 🎵", "#2F8A3E", 330, -4, 70)
TAIS1 = tampon("+3 € POUR ARRÊTER", "#E8343A", 330, 3, 72)
CHIENS = tampon("🐶 WOUAAAH ! 🐶", "#1b1b1f", 330, -3, 76)
TAIS2 = tampon("+5 € POUR NE JAMAIS REVENIR", "#E8343A", 330, 3, 60)
CHORALE = tampon("🎶 CHORALE 1964 🎶", "#7A3FE0", 330, 4, 70)
BONNET = tampon("BONNET : +6 €", "#F7A400", 330, -3, 76)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#7CF29A">💰 1 € + 3 + 5 + 6 = 15 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Vote SAISON 2 encore ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 💑 Max et Inès<br>B 😎 30 jours pour Kylian<br>C 👵 30 jours pour Mamie Jo</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
plans = [
    dict(bg=lambda: rayons2("#2F8A3E", "#1B5A28"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('ON LE PAIE<br>POUR SE <span class="r">TAIRE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="determine")},
         lignes=[("narr", "Ce soir, il reste un seul euro à Max, alors il fait du porte-à-porte pour chanter des chants de Noël.", {"nosub": True}),
                 ("max", "Mamie dit que ma voix a du charme, ça va rapporter gros !", {"geste": {"max": "explique"}, "expr": {"max": "fier"}})]),
    dict(bg=lambda: rue_nuit("#2E7D4F", 1), cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14)},
         lignes=[("narr", "Première porte, Max chante vive le vent, et le voisin lui tend trois euros pour qu'il arrête tout de suite.", {"ov": [NOTES], "geste": {"max": "hourra"}, "float": "+3 €", "hud": (4, 100)}),
                 ("max", "Il a adoré, il m'a même demandé de partir vite pour garder le souvenir !", {"ov": [TAIS1], "geste": {"max": "pouce"}, "expr": {"max": "fier"}})]),
    dict(bg=lambda: rue_nuit("#1F4E8C", 2, "KYLIAN"), cam=(1.03, 1.13, 540, 1050),
         persos={"max": dict(MS, x=190, y=1080, s=0.8, expr="joie", regard=14),
                 "kylian": dict(KY, x=890, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("kylian", "Toi, devant chez moi, tu chantes faux comme une vieille casserole !", {"geste": {"kylian": "explique"}, "expr": {"kylian": "colere"}}),
                 ("narr", "Max chante encore plus fort, et tous les chiens du quartier se mettent à hurler.", {"ov": [CHIENS], "geste": {"max": "hourra", "kylian": None}, "expr": {"kylian": "choc"}}),
                 ("kylian", "Stop, voilà cinq euros, et tu ne reviens jamais chanter ici !", {"ov": [TAIS2], "geste": {"max": None, "kylian": "explique"}, "expr": {"kylian": "colere", "max": "rire"}, "float": "+5 €", "hud": (9, 100)})]),
    dict(bg=lambda: rue_nuit("#8C2F6B", 2), cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(MS, x=190, y=1080, s=0.8, expr="gene", regard=14),
                 "mamie": dict(MA, x=890, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("mamie", "Pousse-toi mon petit, en mille neuf cent soixante-quatre, j'étais la chorale du quartier à moi toute seule.", {"geste": {"mamie": "explique"}}),
                 ("mamie", "Toi, tu ne chantes plus, tu tiens le bonnet pour les pièces !", {"ov": [CHORALE], "geste": {"mamie": "danse"}, "expr": {"max": "choc"}}),
                 ("narr", "Mamie chante, tout le quartier ouvre ses fenêtres, et le bonnet se remplit de six euros.", {"ov": [BONNET], "geste": {"mamie": None}, "expr": {"max": "joie", "mamie": "fier"}, "float": "+6 €", "hud": (15, 100)}),
                 ("max", "Donc je gagne plus quand je me tais, c'est vexant, mais c'est rentable.", {"expr": {"max": "gene"}, "geste": {"max": "pouce"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, quatorze euros gagnés en une soirée, la tirelire remonte à quinze euros.", {"ov": [BILAN]}),
                 ("narr", "Et la saison deux arrive demain, vote encore, A Max et Inès, B trente jours pour Kylian, C trente jours pour Mamie Jo, commente une lettre, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs29.mp4"), hud0=(30, 1, 100), pill="HORS-SÉRIE · PAYÉ POUR SE TAIRE", travail=TRAVAIL)
