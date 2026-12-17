import random
from pathlib import Path


# Raccourcit les répétitions consécutives avec "!" (ex: "~ ~ ~" -> "~!3")
def compacter(elements):
    resultat = []
    i = 0
    while i < len(elements):
        courant = elements[i]
        nb = 1
        while (
            i + nb < len(elements)
            and elements[i + nb] == courant
            and "[" not in courant
            and "@" not in courant
        ):
            nb += 1
        resultat.append(f"{courant}!{nb}" if nb > 1 else courant)
        i += nb
    return " ".join(resultat)


# 1. Tempo aléatoire (entre 95 et 136 BPM)
tempo = random.randint(95, 136)

# 2. Choix aléatoire des instruments (à partir des banques Strudel)
kit_batterie = random.choice([
    ("bd", "sd", "hh", "cp"),
    ("tr808_bd", "tr808_sd", "tr808_hh", "tr808_cp"),
    ("tr909_bd", "tr909_sd", "tr909_hh", "tr909_cp"),
    ("linndrum_bd", "linndrum_sd", "linndrum_hh", "linndrum_cp"),
])
son_bd, son_sd, son_hh, son_cp = kit_batterie

son_basse = random.choice([
    "gm_synth_bass_2",
    "gm_electric_bass_finger",
    "gm_slap_bass_1",
    "gm_tuba",
])

son_piano = random.choice([
    "gm_epiano2",
    "gm_epiano1",
    "gm_piano",
])

son_melodie = random.choice([
    "gm_banjo",
    "gm_whistle",
    "gm_marimba",
    "gm_accordion",
    "gm_steel_drums",
    "gm_kalimba",
])

son_fx, note_fx = random.choice([
    ("gm_telephone", "[c5!2 ~ ~]"),
    ("gm_bird_tweet", "[~ c5 ~ eb5]"),
    ("gm_applause", "[~ c4@3]"),
    ("gm_orchestra_hit", "[c4,g4] ~!3"),
    ("gm_fx_goblins", "[c3@2 ~ ~]"),
])

# 3. Choix aléatoire d'une tonalité (notes basse + accords piano + notes mélodie)
gammes = {
    "Do majeur": {
        "basse": ["c2", "d2", "e2", "f2", "g2", "a2"],
        "melodie": ["c5", "d5", "e5", "g5", "a5", "c6"],
        "accords": [
            ("c2", "g2", "[c4,e4,g4]"),
            ("f2", "c2", "[f3,a3,c4]"),
            ("g2", "d2", "[g3,b3,d4]"),
            ("a2", "e2", "[a3,c4,e4]"),
        ],
    },
    "La mineur": {
        "basse": ["a1", "c2", "d2", "e2", "f2", "g2"],
        "melodie": ["a4", "c5", "d5", "e5", "g5", "a5"],
        "accords": [
            ("a1", "e2", "[a3,c4,e4]"),
            ("f2", "c2", "[f3,a3,c4]"),
            ("c2", "g2", "[c4,e4,g4]"),
            ("g2", "d2", "[g3,b3,d4]"),
        ],
    },
    "Fa majeur": {
        "basse": ["f1", "g1", "a1", "bb1", "c2", "d2"],
        "melodie": ["f4", "g4", "a4", "c5", "d5", "f5"],
        "accords": [
            ("f1", "c2", "[f3,a3,c4]"),
            ("bb1", "f2", "[bb3,d4,f4]"),
            ("c2", "g2", "[c4,e4,g4]"),
            ("d2", "a2", "[d4,f4,a4]"),
        ],
    },
    "Ré mineur": {
        "basse": ["d2", "f2", "g2", "a2", "bb1", "c2"],
        "melodie": ["d5", "f5", "g5", "a5", "c6", "d6"],
        "accords": [
            ("d2", "a2", "[d4,f4,a4]"),
            ("bb1", "f2", "[bb3,d4,f4]"),
            ("f2", "c2", "[f3,a3,c4]"),
            ("c2", "g2", "[c4,e4,g4]"),
        ],
    },
}

nom_gamme = random.choice(list(gammes.keys()))
gamme = gammes[nom_gamme]

# Ordre aléatoire de la progression de 4 accords
ordre_accords = random.choice([
    [0, 1, 2, 3],
    [0, 2, 3, 1],
    [0, 3, 1, 2],
    [1, 2, 0, 3],
])
progression = [gamme["accords"][i] for i in ordre_accords]


# 4. Génération des percussions : motif A (base) + motif B (variation)
def generer_kick_paire(bd):
    motif_a = [bd]
    for i in range(1, 4):
        if i == 2:
            motif_a.append(bd if random.random() < 0.75 else "~")
        else:
            motif_a.append(bd if random.random() < 0.35 else "~")

    motif_b = motif_a.copy()
    motif_b[3] = random.choice([f"[{bd}!2]", f"[~ {bd}]", bd])
    return compacter(motif_a), compacter(motif_b)


def generer_snare_paire(sd, cp):
    frappe = random.choice([sd, cp])
    motif_a = [
        "~",
        frappe,
        "~" if random.random() < 0.75 else sd,
        frappe,
    ]
    motif_b = motif_a.copy()
    motif_b[2] = random.choice(["~", sd])
    motif_b[3] = random.choice([f"[{sd}!2 ~!2]", f"[{cp}!2 ~ {sd}]", f"[~ {sd} {cp} ~]"])
    return compacter(motif_a), compacter(motif_b)


def generer_hat_paire(hh):
    motif_a = [random.choice([hh, f"[{hh}!2]"])]
    for _ in range(3):
        r = random.random()
        if r < 0.45:
            motif_a.append(hh)
        elif r < 0.75:
            motif_a.append(f"[{hh}!2]")
        else:
            motif_a.append("~")

    motif_b = motif_a.copy()
    index = random.choice([1, 2, 3])
    motif_b[index] = random.choice([f"[{hh}!2]", f"[{hh}!3]", hh])
    return compacter(motif_a), compacter(motif_b)



def generer_basse(fondamentale, quinte, notes_gamme):
    pas = []
    for i in range(16):
        if i == 0:
            
            pas.append(fondamentale)
        elif i % 4 == 0:
            
            pas.append(random.choice([fondamentale, quinte]) if random.random() < 0.75 else "~")
        else:
            
            pas.append(random.choice(notes_gamme) if random.random() < 0.28 else "~")
    return compacter(pas)



def generer_piano(accord1, accord2):
    if random.random() < 0.55:
       
        d1 = random.choice([4, 5, 6, 7])
        s1 = random.choice([1, 2])
        s2 = random.choice([1, 2])
        d2 = 16 - d1 - s1 - s2
        sil1 = "~" if s1 == 1 else f"~@{s1}"
        sil2 = "~" if s2 == 1 else f"~@{s2}"
        return f"{accord1}@{d1} {sil1} {accord2}@{d2} {sil2}"
    else:
        
        moitie1 = random.choice([
            f"{accord1}@3 ~ {accord1}@3 ~",
            f"~@2 {accord1}@2 ~@2 {accord1}@2",
            f"{accord1}@5 ~@3",
        ])
        moitie2 = random.choice([
            f"{accord2}@3 ~ {accord2}@3 ~",
            f"~@2 {accord2}@2 ~@2 {accord2}@2",
            f"{accord2}@5 ~@3",
        ])
        return f"{moitie1} {moitie2}"



def generer_melodie(notes_melodie):
    pas = []
    for i in range(8):
        if i == 0 or random.random() < 0.48:
            pas.append(random.choice(notes_melodie))
        else:
            pas.append("~")
    return compacter(pas)



kick_a, kick_b = generer_kick_paire(son_bd)
snare_a, snare_b = generer_snare_paire(son_sd, son_cp)
hat_a, hat_b = generer_hat_paire(son_hh)

basse_motifs = [generer_basse(f, q, gamme["basse"]) for f, q, _ in progression]
piano_motifs = [
    generer_piano(progression[i][2], progression[(i + 1) % 4][2])
    for i in range(4)
]
melodie_motifs = [generer_melodie(gamme["melodie"]) for _ in range(4)]


ordre_kick = random.choice(["A B", "A A A B"])
ordre_snare = random.choice(["A B", "A A A B"])
ordre_hat = random.choice(["A B", "A A B B"])


code_strudel = f"""// Morceau généré automatiquement par generateur.py
// Tempo : {tempo} BPM | Tonalité : {nom_gamme}
// Instruments : {son_basse}, {son_piano}, {son_melodie} (+ effet {son_fx})
setcpm({tempo}/4)

const kickMotifs = {{
  A: "{kick_a}",
  B: "{kick_b}"
}}

const snareMotifs = {{
  A: "{snare_a}",
  B: "{snare_b}"
}}

const hatMotifs = {{
  A: "{hat_a}",
  B: "{hat_b}"
}}

const bassMotifs = {{
  A: "{basse_motifs[0]}",
  B: "{basse_motifs[1]}",
  C: "{basse_motifs[2]}",
  D: "{basse_motifs[3]}"
}}

const pianoMotifs = {{
  A: "{piano_motifs[0]}",
  B: "{piano_motifs[1]}",
  C: "{piano_motifs[2]}",
  D: "{piano_motifs[3]}"
}}

const melodieMotifs = {{
  A: "{melodie_motifs[0]}",
  B: "{melodie_motifs[1]}",
  C: "{melodie_motifs[2]}",
  D: "{melodie_motifs[3]}"
}}

stack(
  s("<{ordre_kick}>".pickRestart(kickMotifs)).gain(0.55),
  s("<{ordre_snare}>".pickRestart(snareMotifs)).gain(0.45),
  s("<{ordre_hat}>".pickRestart(hatMotifs)).gain(0.24),
  note("<A B C D>".pickRestart(bassMotifs)).s("{son_basse}").gain(0.38),
  note("<A B C D>".pickRestart(pianoMotifs)).s("{son_piano}").gain(0.30),
  note("<A B C D>".pickRestart(melodieMotifs)).s("{son_melodie}").gain(0.22),
  note("<~ ~ ~ {note_fx}>").s("{son_fx}").gain(0.25)
)
"""


fichier_sortie = Path(__file__).parent / "morceau-genere.js"
fichier_sortie.write_text(code_strudel, encoding="utf-8")

print(f"Morceau généré avec succès : {fichier_sortie}")
print(f"Tempo : {tempo} BPM | Gamme : {nom_gamme}")
print(f"Sons : {son_bd}, {son_basse}, {son_piano}, {son_melodie}, {son_fx}")