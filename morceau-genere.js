// Morceau généré automatiquement par generateur.py
// Tempo : 127 BPM | Tonalité : Do majeur
// Instruments : gm_electric_bass_finger, gm_epiano2, gm_steel_drums (+ effet gm_applause)
setcpm(127/4)

const kickMotifs = {
  A: "tr808_bd ~!2 tr808_bd",
  B: "tr808_bd ~!2 [~ tr808_bd]"
}

const snareMotifs = {
  A: "~ tr808_cp ~ tr808_cp",
  B: "~ tr808_cp tr808_sd [tr808_cp!2 ~ tr808_sd]"
}

const hatMotifs = {
  A: "[tr808_hh!2] tr808_hh ~ tr808_hh",
  B: "[tr808_hh!2] tr808_hh ~ tr808_hh"
}

const bassMotifs = {
  A: "c2 ~!2 a2 c2 ~!3 g2 ~!3 c2 ~!3",
  B: "g2 e2 c2 ~!2 e2 ~ d2 ~!2 d2 f2 d2 ~!3",
  C: "a2 ~ f2 e2!2 ~ a2 ~ e2 ~ g2 ~!5",
  D: "f2 ~!3 f2 ~!2 g2 c2 ~ a2 ~ f2 ~!3"
}

const pianoMotifs = {
  A: "[c4,e4,g4]@7 ~ [g3,b3,d4]@6 ~@2",
  B: "[g3,b3,d4]@6 ~@2 [a3,c4,e4]@6 ~@2",
  C: "[a3,c4,e4]@4 ~ [f3,a3,c4]@10 ~",
  D: "[f3,a3,c4]@3 ~ [f3,a3,c4]@3 ~ ~@2 [c4,e4,g4]@2 ~@2 [c4,e4,g4]@2"
}

const melodieMotifs = {
  A: "c5 d5 e5 c6 a5 ~!2 a5",
  B: "d5 ~!5 c6 g5",
  C: "e5 ~!2 c6 ~!3 g5",
  D: "a5 ~ c6 c5 c6 d5 ~ d5"
}

stack(
  s("<A A A B>".pickRestart(kickMotifs)).gain(0.55),
  s("<A A A B>".pickRestart(snareMotifs)).gain(0.45),
  s("<A A B B>".pickRestart(hatMotifs)).gain(0.24),
  note("<A B C D>".pickRestart(bassMotifs)).s("gm_electric_bass_finger").gain(0.38),
  note("<A B C D>".pickRestart(pianoMotifs)).s("gm_epiano2").gain(0.30),
  note("<A B C D>".pickRestart(melodieMotifs)).s("gm_steel_drums").gain(0.22),
  note("<~ ~ ~ [~ c4@3]>").s("gm_applause").gain(0.25)
)
