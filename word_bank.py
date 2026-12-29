#!/usr/bin/env python3
"""Vocabulary database for Word Mahjong.

Modification log:
2026 Dec 28 (v1.1):
- Added prepositions, pronouns, adjectives, adverbs, infinitive/base verbs,
  and conjugated verbs (past, participles, 3rd-person, US/UK variants) to
  broaden part-of-speech variety beyond nouns.
2026 Dec 28:
- Created modular vocabulary bank with grade levels (3rd grade through College),
  academic subjects (Chemistry, Biology, Medicine, Engineering, Mathematics,
  Physics, History & Geography, Literature & Law), commonly misspelled words,
  ACT/SAT words with antonym pairs, US/UK spelling variants, capitalized proper
  nouns (excluding people's first names), etymology/nationality roots, and
  French translations with grammatical gender/number/agreement tags
  (f_sg, f_pl, m_sg, m_pl, inv).
"""

# Modification Log:
#   2026 Dec 28 v1.4 - When no subject is selected ('general'), randomly assign 3-4 subject
#                      areas per board and pull words from those random subject areas (plus a
#                      balanced age-tiered WordNet sample) instead of dumping every word.
#   2026 Dec 28 v1.3 - Integrated 31,597-word age-tiered Hunspell x Princeton WordNet
#                      bank (wordnet_en_bank.json) into get_word_pool for vast board variety.
#   2026 Dec 28 v1.2 - Added part-of-speech tagging (infer_en_pos) and 'pos' key on pool items for Easy-mode word list abbreviations.
#
# Entry format:
# (us, uk, root, grade, subject, fr, fr_tag, antonym)
#   root: "greek" | "latin" | "english" | "french" | "german" | "other"
#   grade: 3, 6, 9, 12 (HS Grad / ACT-SAT), 14 (College)
#   subject: "general" | "chemistry" | "biology" | "medicine" | "engineering"
#            | "math" | "physics" | "history" | "literature"
#   fr_tag: "f_sg" | "f_pl" | "m_sg" | "m_pl" | "inv"
#   antonym: optional paired antonym word (str or None)

ENTRIES = [
    # --- 3rd-5th Grade (grade 3), including capitalized proper nouns & common misspellings ---
    ("friend", "friend", "english", 3, "general", "ami", "m_sg", "foe"),
    ("friends", "friends", "english", 3, "general", "amies", "f_pl", None),
    ("school", "school", "greek", 3, "general", "ecole", "f_sg", None),
    ("color", "colour", "latin", 3, "general", "couleur", "f_sg", None),
    ("colors", "colours", "latin", 3, "general", "couleurs", "f_pl", None),
    ("water", "water", "english", 3, "general", "eau", "f_sg", None),
    ("earth", "earth", "english", 3, "history", "terre", "f_sg", None),
    ("river", "river", "french", 3, "history", "riviere", "f_sg", None),
    ("rivers", "rivers", "french", 3, "history", "rivieres", "f_pl", None),
    ("garden", "garden", "french", 3, "biology", "jardin", "m_sg", None),
    ("gardens", "gardens", "french", 3, "biology", "jardins", "m_pl", None),
    ("forest", "forest", "french", 3, "biology", "foret", "f_sg", None),
    ("forests", "forests", "french", 3, "biology", "forets", "f_pl", None),
    ("island", "island", "english", 3, "history", "ile", "f_sg", None),
    ("planet", "planet", "greek", 3, "physics", "planete", "f_sg", None),
    ("planets", "planets", "greek", 3, "physics", "planetes", "f_pl", None),
    ("bright", "bright", "english", 3, "general", "claire", "f_sg", "dim"),
    ("quiet", "quiet", "latin", 3, "general", "calme", "inv", "loud"),
    ("quietly", "quietly", "latin", 3, "general", "doucement", "inv", None),
    ("gentle", "gentle", "french", 3, "general", "douce", "f_sg", "harsh"),
    ("strong", "strong", "english", 3, "general", "forts", "m_pl", "weak"),
    ("pretty", "pretty", "english", 3, "general", "jolies", "f_pl", None),
    ("happy", "happy", "english", 3, "general", "heureuse", "f_sg", "sad"),
    ("brave", "brave", "french", 3, "general", "braves", "m_pl", "timid"),
    ("April", "April", "latin", 3, "general", "avril", "m_sg", None),
    ("Monday", "Monday", "english", 3, "general", "lundi", "m_sg", None),
    ("Friday", "Friday", "english", 3, "general", "vendredi", "m_sg", None),
    ("March", "March", "latin", 3, "general", "mars", "m_sg", None),
    ("Paris", "Paris", "other", 3, "history", "Paris", "m_sg", None),
    ("London", "London", "english", 3, "history", "Londres", "m_sg", None),
    ("Europe", "Europe", "greek", 3, "history", "Europe", "f_sg", None),
    ("Africa", "Africa", "latin", 3, "history", "Afrique", "f_sg", None),
    ("French", "French", "french", 3, "history", "francais", "m_sg", None),
    ("English", "English", "english", 3, "literature", "anglais", "m_sg", None),
    ("gray", "grey", "english", 3, "general", "grise", "f_sg", None),
    ("center", "centre", "greek", 3, "math", "centre", "m_sg", None),
    ("meter", "metre", "greek", 3, "math", "metre", "m_sg", None),
    ("liter", "litre", "french", 3, "math", "litre", "m_sg", None),
    ("angle", "angle", "latin", 3, "math", "angle", "m_sg", None),
    ("angles", "angles", "latin", 3, "math", "angles", "m_pl", None),
    ("circle", "circle", "latin", 3, "math", "cercle", "m_sg", None),
    ("square", "square", "french", 3, "math", "carre", "m_sg", None),
    ("number", "number", "latin", 3, "math", "nombre", "m_sg", None),
    ("bridge", "bridge", "english", 3, "engineering", "pont", "m_sg", None),
    ("bridges", "bridges", "english", 3, "engineering", "ponts", "m_pl", None),
    ("wheel", "wheel", "english", 3, "engineering", "roue", "f_sg", None),
    ("wheels", "wheels", "english", 3, "engineering", "roues", "f_pl", None),
    ("metal", "metal", "greek", 3, "chemistry", "metal", "m_sg", None),
    ("metals", "metals", "greek", 3, "chemistry", "metaux", "m_pl", None),
    ("heart", "heart", "english", 3, "medicine", "coeur", "m_sg", None),
    ("blood", "blood", "english", 3, "medicine", "sang", "m_sg", None),
    ("fever", "fever", "latin", 3, "medicine", "fievre", "f_sg", None),
    ("plant", "plant", "latin", 3, "biology", "plante", "f_sg", None),
    ("plants", "plants", "latin", 3, "biology", "plantes", "f_pl", None),
    ("animal", "animal", "latin", 3, "biology", "animal", "m_sg", None),
    ("animals", "animals", "latin", 3, "biology", "animaux", "m_pl", None),
    ("story", "story", "french", 3, "literature", "histoire", "f_sg", None),
    ("poems", "poems", "greek", 3, "literature", "poemes", "m_pl", None),
    ("music", "music", "greek", 3, "general", "musique", "f_sg", None),
    ("flavor", "flavour", "french", 3, "general", "saveur", "f_sg", None),
    ("humor", "humour", "latin", 3, "literature", "humour", "m_sg", None),
    ("honor", "honour", "latin", 3, "general", "honneur", "m_sg", None),
    ("labor", "labour", "latin", 3, "history", "travail", "m_sg", None),
    ("neighbor", "neighbour", "english", 3, "general", "voisin", "m_sg", None),
    ("cozy", "cosy", "english", 3, "general", "douillet", "m_sg", None),
    ("believe", "believe", "english", 3, "general", "croire", "inv", "doubt"),
    ("receive", "receive", "french", 3, "general", "recevoir", "inv", "send"),
    ("achieve", "achieve", "french", 3, "general", "reussir", "inv", "fail"),
    ("calendar", "calendar", "latin", 3, "general", "agenda", "m_sg", None),
    ("library", "library", "latin", 3, "literature", "librairie", "f_sg", None),
    ("weather", "weather", "english", 3, "physics", "temps", "m_sg", None),
    ("whether", "whether", "english", 3, "general", "soit", "inv", None),

    # --- 6th-8th Grade (grade 6), commonly misspelled, US/UK, capitalized, subjects ---
    ("separate", "separate", "latin", 6, "general", "separee", "f_sg", "unite"),
    ("grammar", "grammar", "greek", 6, "literature", "grammaire", "f_sg", None),
    ("rhythm", "rhythm", "greek", 6, "literature", "rythme", "m_sg", None),
    ("theater", "theatre", "greek", 6, "literature", "theatre", "m_sg", None),
    ("dialog", "dialogue", "greek", 6, "literature", "dialogue", "m_sg", None),
    ("catalog", "catalogue", "greek", 6, "general", "catalogue", "m_sg", None),
    ("program", "programme", "greek", 6, "engineering", "programme", "m_sg", None),
    ("defense", "defence", "french", 6, "history", "defense", "f_sg", "offense"),
    ("offense", "offence", "french", 6, "history", "offense", "f_sg", "defense"),
    ("license", "licence", "french", 6, "literature", "licence", "f_sg", None),
    ("fiber", "fibre", "latin", 6, "biology", "fibre", "f_sg", None),
    ("fibers", "fibres", "latin", 6, "biology", "fibres", "f_pl", None),
    ("sulfur", "sulphur", "latin", 6, "chemistry", "soufre", "m_sg", None),
    ("oxygen", "oxygen", "greek", 6, "chemistry", "oxygene", "m_sg", None),
    ("carbon", "carbon", "latin", 6, "chemistry", "carbone", "m_sg", None),
    ("acidic", "acidic", "latin", 6, "chemistry", "acides", "m_pl", "basic"),
    ("solvent", "solvent", "latin", 6, "chemistry", "solvant", "m_sg", None),
    ("crystal", "crystal", "greek", 6, "chemistry", "cristal", "m_sg", None),
    ("crystals", "crystals", "greek", 6, "chemistry", "cristaux", "m_pl", None),
    ("nucleus", "nucleus", "latin", 6, "biology", "noyau", "m_sg", None),
    ("habitat", "habitat", "latin", 6, "biology", "habitat", "m_sg", None),
    ("species", "species", "latin", 6, "biology", "especes", "f_pl", None),
    ("fossil", "fossil", "latin", 6, "biology", "fossile", "m_sg", None),
    ("fossils", "fossils", "latin", 6, "biology", "fossiles", "m_pl", None),
    ("muscle", "muscle", "latin", 6, "medicine", "muscle", "m_sg", None),
    ("muscles", "muscles", "latin", 6, "medicine", "muscles", "m_pl", None),
    ("artery", "artery", "greek", 6, "medicine", "artere", "f_sg", "vein"),
    ("vaccine", "vaccine", "latin", 6, "medicine", "vaccin", "m_sg", None),
    ("hygiene", "hygiene", "greek", 6, "medicine", "hygiene", "f_sg", None),
    ("circuit", "circuit", "latin", 6, "engineering", "circuit", "m_sg", None),
    ("circuits", "circuits", "latin", 6, "engineering", "circuits", "m_pl", None),
    ("turbine", "turbine", "latin", 6, "engineering", "turbine", "f_sg", None),
    ("lever", "lever", "french", 6, "engineering", "levier", "m_sg", None),
    ("pulley", "pulley", "french", 6, "engineering", "poulie", "f_sg", None),
    ("alloy", "alloy", "french", 6, "engineering", "alliage", "m_sg", None),
    ("gravity", "gravity", "latin", 6, "physics", "gravite", "f_sg", None),
    ("energy", "energy", "greek", 6, "physics", "energie", "f_sg", None),
    ("magnet", "magnet", "greek", 6, "physics", "aimant", "m_sg", None),
    ("prism", "prism", "greek", 6, "physics", "prisme", "m_sg", None),
    ("fraction", "fraction", "latin", 6, "math", "fraction", "f_sg", None),
    ("decimal", "decimal", "latin", 6, "math", "decimale", "f_sg", None),
    ("polygon", "polygon", "greek", 6, "math", "polygone", "m_sg", None),
    ("radius", "radius", "latin", 6, "math", "rayon", "m_sg", None),
    ("algebra", "algebra", "other", 6, "math", "algebre", "f_sg", None),
    ("January", "January", "latin", 6, "general", "janvier", "m_sg", None),
    ("October", "October", "latin", 6, "general", "octobre", "m_sg", None),
    ("Tuesday", "Tuesday", "german", 6, "general", "mardi", "m_sg", None),
    ("Pacific", "Pacific", "latin", 6, "history", "Pacifique", "m_sg", None),
    ("Arctic", "Arctic", "greek", 6, "history", "Arctique", "m_sg", None),
    ("Sahara", "Sahara", "other", 6, "history", "Sahara", "m_sg", None),
    ("Amazon", "Amazon", "greek", 6, "history", "Amazone", "m_sg", None),
    ("Mercury", "Mercury", "latin", 6, "physics", "Mercure", "m_sg", None),
    ("Saturn", "Saturn", "latin", 6, "physics", "Saturne", "m_sg", None),
    ("Jupiter", "Jupiter", "latin", 6, "physics", "Jupiter", "m_sg", None),
    ("Senate", "Senate", "latin", 6, "history", "Senat", "m_sg", None),
    ("Roman", "Roman", "latin", 6, "history", "romaine", "f_sg", None),
    ("Greek", "Greek", "greek", 6, "history", "grecque", "f_sg", None),
    ("Latin", "Latin", "latin", 6, "literature", "latine", "f_sg", None),
    ("foreign", "foreign", "french", 6, "history", "etranger", "m_sg", "native"),
    ("grateful", "grateful", "latin", 6, "general", "reconnu", "m_sg", None),
    ("gauge", "gauge", "french", 6, "engineering", "jauge", "f_sg", None),
    ("canceled", "cancelled", "latin", 6, "general", "annulees", "f_pl", None),
    ("labeled", "labelled", "french", 6, "general", "marques", "m_pl", None),
    ("traveler", "traveller", "french", 6, "general", "voyageur", "m_sg", None),
    ("fulfill", "fulfil", "english", 6, "general", "remplir", "inv", None),
    ("skillful", "skilful", "german", 6, "general", "habiles", "m_pl", "clumsy"),
    ("mold", "mould", "english", 6, "biology", "moule", "m_sg", None),
    ("plow", "plough", "english", 6, "history", "charrue", "f_sg", None),
    ("check", "cheque", "french", 6, "general", "cheque", "m_sg", None),
    ("tire", "tyre", "english", 6, "engineering", "pneu", "m_sg", None),

    # --- 9th-11th Grade (grade 9), subjects + misspellings + US/UK ---
    ("analyze", "analyse", "greek", 9, "general", "analyser", "inv", None),
    ("catalyze", "catalyse", "greek", 9, "chemistry", "activer", "inv", None),
    ("paralyze", "paralyse", "greek", 9, "medicine", "figer", "inv", None),
    ("dilemma", "dilemma", "greek", 9, "literature", "dilemme", "m_sg", None),
    ("cemetery", "cemetery", "greek", 9, "history", "cimetiere", "m_sg", None),
    ("colleague", "colleague", "latin", 9, "general", "collegue", "m_sg", None),
    ("consensus", "consensus", "latin", 9, "history", "accord", "m_sg", "dissent"),
    ("harass", "harass", "french", 9, "literature", "harceler", "inv", None),
    ("imitate", "imitate", "latin", 9, "general", "imiter", "inv", None),
    ("incident", "incident", "latin", 9, "history", "incident", "m_sg", None),
    ("maneuver", "manoeuvre", "french", 9, "engineering", "manoeuvre", "f_sg", None),
    ("artifact", "artefact", "latin", 9, "history", "artefact", "m_sg", None),
    ("skeptic", "sceptic", "greek", 9, "literature", "sceptique", "m_sg", "believer"),
    ("anemia", "anaemia", "greek", 9, "medicine", "anemie", "f_sg", None),
    ("edema", "oedema", "greek", 9, "medicine", "oedeme", "m_sg", None),
    ("molecule", "molecule", "latin", 9, "chemistry", "molecule", "f_sg", None),
    ("isotope", "isotope", "greek", 9, "chemistry", "isotope", "m_sg", None),
    ("valence", "valence", "latin", 9, "chemistry", "valence", "f_sg", None),
    ("polymer", "polymer", "greek", 9, "chemistry", "polymere", "m_sg", None),
    ("oxide", "oxide", "greek", 9, "chemistry", "oxyde", "m_sg", None),
    ("soluble", "soluble", "latin", 9, "chemistry", "solubles", "f_pl", "opaque"),
    ("genome", "genome", "greek", 9, "biology", "genome", "m_sg", None),
    ("osmosis", "osmosis", "greek", 9, "biology", "osmose", "f_sg", None),
    ("synapse", "synapse", "greek", 9, "biology", "synapse", "f_sg", None),
    ("enzyme", "enzyme", "greek", 9, "biology", "enzyme", "f_sg", None),
    ("mutate", "mutate", "latin", 9, "biology", "muter", "inv", None),
    ("chronic", "chronic", "greek", 9, "medicine", "chronique", "f_sg", "acute"),
    ("acute", "acute", "latin", 9, "medicine", "aigue", "f_sg", "chronic"),
    ("biopsy", "biopsy", "greek", 9, "medicine", "biopsie", "f_sg", None),
    ("neural", "neural", "greek", 9, "medicine", "neuronal", "m_sg", None),
    ("torque", "torque", "latin", 9, "engineering", "couple", "m_sg", None),
    ("piston", "piston", "other", 9, "engineering", "piston", "m_sg", None),
    ("voltage", "voltage", "other", 9, "engineering", "tension", "f_sg", None),
    ("bearing", "bearing", "english", 9, "engineering", "palier", "m_sg", None),
    ("conduit", "conduit", "french", 9, "engineering", "conduit", "m_sg", None),
    ("theorem", "theorem", "greek", 9, "math", "theoreme", "m_sg", None),
    ("matrix", "matrix", "latin", 9, "math", "matrice", "f_sg", None),
    ("vector", "vector", "latin", 9, "math", "vecteur", "m_sg", "scalar"),
    ("scalar", "scalar", "latin", 9, "math", "scalaire", "m_sg", "vector"),
    ("tangent", "tangent", "latin", 9, "math", "tangente", "f_sg", None),
    ("vertex", "vertex", "latin", 9, "math", "sommet", "m_sg", None),
    ("axiom", "axiom", "greek", 9, "math", "axiome", "m_sg", None),
    ("inertia", "inertia", "latin", 9, "physics", "inertie", "f_sg", None),
    ("photon", "photon", "greek", 9, "physics", "photon", "m_sg", None),
    ("neutron", "neutron", "latin", 9, "physics", "neutron", "m_sg", None),
    ("proton", "proton", "greek", 9, "physics", "proton", "m_sg", None),
    ("quantum", "quantum", "latin", 9, "physics", "quantum", "m_sg", None),
    ("kinetic", "kinetic", "greek", 9, "physics", "cinetique", "f_sg", "static"),
    ("thermal", "thermal", "greek", 9, "physics", "thermique", "f_sg", None),
    ("Celsius", "Celsius", "other", 9, "physics", "Celsius", "m_sg", None),
    ("treaty", "treaty", "french", 9, "history", "traite", "m_sg", None),
    ("empire", "empire", "latin", 9, "history", "empire", "m_sg", None),
    ("statute", "statute", "latin", 9, "literature", "statut", "m_sg", None),
    ("sonnet", "sonnet", "other", 9, "literature", "sonnet", "m_sg", None),
    ("satire", "satire", "latin", 9, "literature", "satire", "f_sg", None),
    ("metaphor", "metaphor", "greek", 9, "literature", "metaphore", "f_sg", None),
    ("irony", "irony", "greek", 9, "literature", "ironie", "f_sg", None),
    ("syntax", "syntax", "greek", 9, "literature", "syntaxe", "f_sg", None),

    # --- High School Graduate / ACT & SAT (grade 12), with antonym pairs + misspellings ---
    ("candid", "candid", "latin", 12, "general", "franche", "f_sg", "evasive"),
    ("evasive", "evasive", "latin", 12, "general", "evasifs", "m_pl", "candid"),
    ("lucid", "lucid", "latin", 12, "literature", "lucide", "f_sg", "obscure"),
    ("obscure", "obscure", "latin", 12, "literature", "obscures", "f_pl", "lucid"),
    ("brevity", "brevity", "latin", 12, "literature", "brievete", "f_sg", "verbose"),
    ("verbose", "verbose", "latin", 12, "literature", "verbeux", "m_sg", "brevity"),
    ("benign", "benign", "latin", 12, "medicine", "benigne", "f_sg", "malign"),
    ("malign", "malign", "latin", 12, "medicine", "maligne", "f_sg", "benign"),
    ("scarce", "scarce", "french", 12, "history", "rares", "f_pl", "ample"),
    ("ample", "ample", "latin", 12, "general", "amples", "m_pl", "scarce"),
    ("frugal", "frugal", "latin", 12, "general", "frugale", "f_sg", "lavish"),
    ("lavish", "lavish", "french", 12, "general", "fastueux", "m_sg", "frugal"),
    ("ardent", "ardent", "latin", 12, "literature", "ardente", "f_sg", "tepid"),
    ("tepid", "tepid", "latin", 12, "chemistry", "tiede", "f_sg", "ardent"),
    ("mitigate", "mitigate", "latin", 12, "general", "attenuer", "inv", "worsen"),
    ("worsen", "worsen", "english", 12, "general", "aggraver", "inv", "mitigate"),
    ("affirm", "affirm", "latin", 12, "literature", "affirmer", "inv", "refute"),
    ("refute", "refute", "latin", 12, "literature", "refuter", "inv", "affirm"),
    ("zenith", "zenith", "other", 12, "physics", "zenith", "m_sg", "nadir"),
    ("nadir", "nadir", "other", 12, "physics", "nadir", "m_sg", "zenith"),
    ("static", "static", "greek", 12, "physics", "statique", "f_sg", "dynamic"),
    ("dynamic", "dynamic", "greek", 12, "physics", "dynamique", "f_sg", "static"),
    ("explicit", "explicit", "latin", 12, "literature", "explicite", "f_sg", "implicit"),
    ("implicit", "implicit", "latin", 12, "literature", "implicite", "f_sg", "explicit"),
    ("finite", "finite", "latin", 12, "math", "finie", "f_sg", "infinite"),
    ("infinite", "infinite", "latin", 12, "math", "infinies", "f_pl", "finite"),
    ("opaque", "opaque", "latin", 12, "physics", "opaques", "m_pl", "clear"),
    ("placid", "placid", "latin", 12, "general", "placide", "f_sg", "stormy"),
    ("prudent", "prudent", "latin", 12, "general", "prudente", "f_sg", "rash"),
    ("robust", "robust", "latin", 12, "engineering", "robuste", "m_sg", "fragile"),
    ("fragile", "fragile", "latin", 12, "engineering", "fragiles", "f_pl", "robust"),
    ("subtle", "subtle", "latin", 12, "literature", "subtile", "f_sg", "blatant"),
    ("blatant", "blatant", "latin", 12, "literature", "flagrant", "m_sg", "subtle"),
    ("trivial", "trivial", "latin", 12, "general", "banale", "f_sg", "vital"),
    ("vital", "vital", "latin", 12, "medicine", "vitaux", "m_pl", "trivial"),
    ("novice", "novice", "latin", 12, "general", "novice", "m_sg", "expert"),
    ("expert", "expert", "latin", 12, "general", "experte", "f_sg", "novice"),
    ("dissent", "dissent", "latin", 12, "history", "discorde", "f_sg", "consent"),
    ("consent", "consent", "latin", 12, "history", "accord", "m_sg", "dissent"),
    ("concur", "concur", "latin", 12, "literature", "convenir", "inv", "dispute"),
    ("dispute", "dispute", "latin", 12, "history", "dispute", "f_sg", "concur"),
    ("bolster", "bolster", "english", 12, "engineering", "etayer", "inv", "weaken"),
    ("fertile", "fertile", "latin", 12, "biology", "fertiles", "f_pl", "barren"),
    ("barren", "barren", "french", 12, "biology", "sterile", "m_sg", "fertile"),
    ("cynical", "cynical", "greek", 12, "literature", "cyniques", "m_pl", "naive"),
    ("naive", "naive", "french", 12, "literature", "naives", "f_pl", "cynical"),
    ("antonym", "antonym", "greek", 12, "literature", "antonyme", "m_sg", "synonym"),
    ("synonym", "synonym", "greek", 12, "literature", "synonyme", "m_sg", "antonym"),
    ("catalyst", "catalyst", "greek", 12, "chemistry", "moteur", "m_sg", None),
    ("entropy", "entropy", "greek", 12, "physics", "entropie", "f_sg", None),
    ("paradox", "paradox", "greek", 12, "literature", "paradoxe", "m_sg", None),
    ("rhetoric", "rhetoric", "greek", 12, "literature", "discours", "m_sg", None),
    ("fallacy", "fallacy", "latin", 12, "literature", "sophisme", "m_sg", None),
    ("enigma", "enigma", "greek", 12, "literature", "enigme", "f_sg", None),
    ("nuance", "nuance", "french", 12, "literature", "nuance", "f_sg", None),
    ("nuances", "nuances", "french", 12, "literature", "nuances", "f_pl", None),
    ("eloquent", "eloquent", "latin", 12, "literature", "eloquent", "m_sg", None),
    ("diligent", "diligent", "latin", 12, "general", "assidue", "f_sg", "lazy"),
    ("feasible", "feasible", "french", 12, "engineering", "faisable", "f_sg", None),
    ("coherent", "coherent", "latin", 12, "literature", "coherent", "m_sg", None),
    ("doctrine", "doctrine", "latin", 12, "history", "doctrine", "f_sg", None),
    ("suffrage", "suffrage", "latin", 12, "history", "suffrage", "m_sg", None),
    ("embargo", "embargo", "other", 12, "history", "embargo", "m_sg", None),
    ("tariff", "tariff", "other", 12, "history", "tarif", "m_sg", None),
    ("quorum", "quorum", "latin", 12, "history", "quorum", "m_sg", None),
    ("verdict", "verdict", "french", 12, "literature", "verdict", "m_sg", None),
    ("warrant", "warrant", "french", 12, "literature", "mandat", "m_sg", None),
    ("tenet", "tenet", "latin", 12, "history", "principe", "m_sg", None),
    ("myriad", "myriad", "greek", 12, "literature", "myriade", "f_sg", None),
    ("zealous", "zealous", "greek", 12, "general", "zelees", "f_pl", "apathy"),
    ("apathy", "apathy", "greek", 12, "general", "apathie", "f_sg", "zealous"),
    ("acumen", "acumen", "latin", 12, "general", "finesse", "f_sg", None),
    ("cogent", "cogent", "latin", 12, "literature", "probante", "f_sg", None),
    ("laconic", "laconic", "greek", 12, "literature", "laconique", "m_sg", "verbose"),
    ("pithy", "pithy", "english", 12, "literature", "concise", "f_sg", "verbose"),
    ("salient", "salient", "latin", 12, "general", "saillant", "m_sg", None),
    ("tactile", "tactile", "latin", 12, "biology", "tactiles", "m_pl", None),
    ("viscous", "viscous", "latin", 12, "chemistry", "visqueux", "m_sg", None),
    ("volatile", "volatile", "latin", 12, "chemistry", "volatils", "m_pl", "stable"),
    ("stable", "stable", "latin", 12, "chemistry", "stables", "f_pl", "volatile"),
    ("hierarchy", "hierarchy", "greek", 12, "history", "ordre", "m_sg", None),
    ("existence", "existence", "latin", 12, "general", "vie", "f_sg", None),
    ("vacuum", "vacuum", "latin", 12, "physics", "vide", "m_sg", None),
    ("rhythm", "rhythm", "greek", 12, "general", "rythme", "m_sg", None),
    ("Atlantic", "Atlantic", "greek", 12, "history", "Atlantique", "m_sg", None),
    ("Alps", "Alps", "latin", 12, "history", "Alpes", "f_pl", None),
    ("Andes", "Andes", "other", 12, "history", "Andes", "f_pl", None),
    ("Nile", "Nile", "greek", 12, "history", "Nil", "m_sg", None),
    ("Venus", "Venus", "latin", 12, "physics", "Venus", "f_sg", None),
    ("Mars", "Mars", "latin", 12, "physics", "Mars", "m_sg", None),

    # --- College / Advanced (grade 14), specialized academic + ACT/SAT extensions ---
    ("topology", "topology", "greek", 14, "math", "topologie", "f_sg", None),
    ("integral", "integral", "latin", 14, "math", "integrale", "f_sg", None),
    ("gradient", "gradient", "latin", 14, "math", "gradient", "m_sg", None),
    ("bijective", "bijective", "latin", 14, "math", "bijective", "f_sg", None),
    ("manifold", "manifold", "english", 14, "math", "variete", "f_sg", None),
    ("eigen", "eigen", "german", 14, "math", "propre", "m_sg", None),
    ("enthalpy", "enthalpy", "greek", 14, "chemistry", "enthalpie", "f_sg", None),
    ("alkaline", "alkaline", "other", 14, "chemistry", "alcaline", "f_sg", "acidic"),
    ("reagent", "reagent", "latin", 14, "chemistry", "reactif", "m_sg", None),
    ("chirality", "chirality", "greek", 14, "chemistry", "chiralite", "f_sg", None),
    ("mitosis", "mitosis", "greek", 14, "biology", "mitose", "f_sg", None),
    ("meiosis", "meiosis", "greek", 14, "biology", "meiose", "f_sg", None),
    ("taxonomy", "taxonomy", "greek", 14, "biology", "taxonomie", "f_sg", None),
    ("allele", "allele", "greek", 14, "biology", "allele", "m_sg", None),
    ("alleles", "alleles", "greek", 14, "biology", "alleles", "m_pl", None),
    ("myelin", "myelin", "greek", 14, "medicine", "myeline", "f_sg", None),
    ("sepsis", "sepsis", "greek", 14, "medicine", "sepsie", "f_sg", None),
    ("ischemia", "ischaemia", "greek", 14, "medicine", "ischemie", "f_sg", None),
    ("lesion", "lesion", "latin", 14, "medicine", "lesion", "f_sg", None),
    ("lesions", "lesions", "latin", 14, "medicine", "lesions", "f_pl", None),
    ("cantilever", "cantilever", "english", 14, "engineering", "console", "f_sg", None),
    ("ductile", "ductile", "latin", 14, "engineering", "ductiles", "m_pl", "brittle"),
    ("brittle", "brittle", "english", 14, "engineering", "cassante", "f_sg", "ductile"),
    ("stator", "stator", "latin", 14, "engineering", "stator", "m_sg", "rotor"),
    ("rotor", "rotor", "latin", 14, "engineering", "rotor", "m_sg", "stator"),
    ("fermion", "fermion", "other", 14, "physics", "fermion", "m_sg", "boson"),
    ("boson", "boson", "other", 14, "physics", "boson", "m_sg", "fermion"),
    ("albedo", "albedo", "latin", 14, "physics", "albedo", "m_sg", None),
    ("treatise", "treatise", "french", 14, "literature", "traite", "m_sg", None),
    ("hegemony", "hegemony", "greek", 14, "history", "hegemonie", "f_sg", None),
    ("ephemeral", "ephemeral", "greek", 14, "literature", "ephemere", "f_sg", "eternal"),
    ("eternal", "eternal", "latin", 14, "literature", "eternelle", "f_sg", "ephemeral"),
    ("pedantic", "pedantic", "other", 14, "literature", "pedante", "f_sg", None),
    ("esoteric", "esoteric", "greek", 14, "literature", "secret", "m_sg", "common"),
    ("anomalous", "anomalous", "greek", 14, "general", "anormale", "f_sg", "normal"),

    # Extra US/UK spelling pairs (2026 Dec 28)
    ("flavor", "flavour", "french", 3, "general", "saveur", "f_sg", ""),
    ("humor", "humour", "latin", 6, "general", "humour", "m_sg", ""),
    ("favor", "favour", "latin", 3, "general", "faveur", "f_sg", ""),
    ("labor", "labour", "latin", 6, "general", "travail", "m_sg", ""),
    ("harbor", "harbour", "english", 6, "history", "port", "m_sg", ""),
    ("vapor", "vapour", "latin", 6, "chemistry", "vapeur", "f_sg", ""),
    ("odor", "odour", "latin", 6, "chemistry", "odeur", "f_sg", ""),
    ("rigor", "rigour", "latin", 12, "general", "rigueur", "f_sg", ""),
    ("vigor", "vigour", "latin", 12, "general", "vigueur", "f_sg", ""),
    ("splendor", "splendour", "latin", 12, "literature", "splendeur", "f_sg", ""),
    ("endeavor", "endeavour", "french", 12, "general", "effort", "m_sg", ""),
    ("armor", "armour", "french", 6, "history", "armure", "f_sg", ""),
    ("rumor", "rumour", "latin", 6, "general", "rumeur", "f_sg", ""),
    ("parlor", "parlour", "french", 9, "history", "salon", "m_sg", ""),
    ("theater", "theatre", "greek", 6, "literature", "theatre", "m_sg", ""),
    ("meter", "metre", "greek", 3, "physics", "metre", "m_sg", ""),
    ("liter", "litre", "french", 3, "chemistry", "litre", "m_sg", ""),
    ("fiber", "fibre", "latin", 6, "biology", "fibre", "f_sg", ""),
    ("caliber", "calibre", "french", 12, "engineering", "calibre", "m_sg", ""),
    ("somber", "sombre", "french", 12, "literature", "sombre", "inv", "cheerful"),
    ("specter", "spectre", "latin", 12, "literature", "spectre", "m_sg", ""),
    ("defense", "defence", "latin", 6, "history", "defense", "f_sg", "offense"),
    ("offense", "offence", "latin", 6, "literature", "offense", "f_sg", "defense"),
    ("license", "licence", "latin", 9, "literature", "licence", "f_sg", ""),
    ("pretense", "pretence", "latin", 12, "literature", "pretention", "f_sg", ""),
    ("catalog", "catalogue", "greek", 6, "general", "catalogue", "m_sg", ""),
    ("dialog", "dialogue", "greek", 6, "literature", "dialogue", "m_sg", ""),
    ("analog", "analogue", "greek", 9, "engineering", "analogue", "inv", "digital"),
    ("prolog", "prologue", "greek", 9, "literature", "prologue", "m_sg", "epilogue"),
    ("canceled", "cancelled", "latin", 6, "general", "annule", "m_sg", ""),
    ("traveled", "travelled", "french", 3, "general", "voyage", "m_sg", ""),
    ("modeling", "modelling", "italian", 9, "engineering", "modele", "m_sg", ""),
    ("labeling", "labelling", "french", 6, "general", "etiquette", "f_sg", ""),
    ("marvelous", "marvellous", "french", 9, "general", "merveilleux", "m_sg", ""),
    ("jewelry", "jewellery", "french", 6, "general", "bijoux", "m_pl", ""),
    ("aluminum", "aluminium", "latin", 9, "chemistry", "aluminium", "m_sg", ""),
    ("skeptical", "sceptical", "greek", 12, "general", "sceptique", "inv", "gullible"),
    ("judgment", "judgement", "french", 9, "literature", "jugement", "m_sg", ""),
    ("artifact", "artefact", "latin", 9, "history", "artefact", "m_sg", ""),
    ("anemia", "anaemia", "greek", 12, "medicine", "anemie", "f_sg", ""),
    ("leukemia", "leukaemia", "greek", 12, "medicine", "leucemie", "f_sg", ""),
    ("esophagus", "oesophagus", "greek", 12, "medicine", "oesophage", "m_sg", ""),
    ("pediatric", "paediatric", "greek", 12, "medicine", "pediatrique", "inv", ""),
    ("pajamas", "pyjamas", "other", 3, "general", "pyjama", "m_sg", ""),
    ("airplane", "aeroplane", "greek", 3, "engineering", "avion", "m_sg", ""),
    ("plow", "plough", "english", 6, "history", "charrue", "f_sg", ""),
    ("mold", "mould", "english", 6, "biology", "moisissure", "f_sg", ""),
    ("smolder", "smoulder", "english", 12, "literature", "couver", "inv", ""),
    ("skillful", "skilful", "english", 9, "general", "habile", "inv", "clumsy"),
    ("fulfill", "fulfil", "english", 9, "general", "accomplir", "inv", ""),
    ("woolen", "woollen", "english", 6, "general", "laine", "f_sg", ""),
    ("check", "cheque", "french", 6, "general", "cheque", "m_sg", ""),
    ("tire", "tyre", "english", 3, "engineering", "pneu", "m_sg", ""),
    ("program", "programme", "greek", 6, "general", "programme", "m_sg", ""),
    ("gray", "grey", "english", 3, "general", "gris", "m_sg", ""),
    # --- Mixed Parts of Speech: Prepositions, Pronouns, Adjectives, Adverbs, Infinitives & Conjugated Verbs ---
    ('above', 'above', 'english', 3, 'general', 'dessus', 'inv', 'below'),
    ('across', 'across', 'english', 3, 'general', 'travers', 'inv', None),
    ('after', 'after', 'english', 3, 'general', 'apres', 'inv', 'before'),
    ('against', 'against', 'english', 3, 'general', 'contre', 'inv', None),
    ('along', 'along', 'english', 3, 'general', 'lelong', 'inv', None),
    ('among', 'among', 'english', 3, 'general', 'parmi', 'inv', None),
    ('around', 'around', 'english', 3, 'general', 'autour', 'inv', None),
    ('before', 'before', 'english', 3, 'general', 'avant', 'inv', 'after'),
    ('behind', 'behind', 'english', 3, 'general', 'derriere', 'inv', None),
    ('below', 'below', 'english', 3, 'general', 'dessous', 'inv', 'above'),
    ('beneath', 'beneath', 'english', 6, 'general', 'sous', 'inv', None),
    ('beside', 'beside', 'english', 3, 'general', 'pres', 'inv', None),
    ('between', 'between', 'english', 3, 'general', 'entre', 'inv', None),
    ('beyond', 'beyond', 'english', 6, 'general', 'dela', 'inv', None),
    ('during', 'during', 'latin', 3, 'general', 'pendant', 'inv', None),
    ('except', 'except', 'latin', 6, 'general', 'sauf', 'inv', None),
    ('inside', 'inside', 'english', 3, 'general', 'dedans', 'inv', 'outside'),
    ('outside', 'outside', 'english', 3, 'general', 'dehors', 'inv', 'inside'),
    ('through', 'through', 'english', 3, 'general', 'par', 'inv', None),
    ('toward', 'towards', 'english', 3, 'general', 'vers', 'inv', None),
    ('under', 'under', 'english', 3, 'general', 'sous', 'inv', 'over'),
    ('until', 'until', 'english', 3, 'general', 'jusque', 'inv', None),
    ('within', 'within', 'english', 6, 'general', 'dans', 'inv', 'without'),
    ('without', 'without', 'english', 3, 'general', 'sans', 'inv', 'within'),
    ('myself', 'myself', 'english', 3, 'general', 'moi', 'inv', None),
    ('yourself', 'yourself', 'english', 3, 'general', 'toi', 'inv', None),
    ('himself', 'himself', 'english', 3, 'general', 'lui', 'inv', None),
    ('herself', 'herself', 'english', 3, 'general', 'elle', 'inv', None),
    ('itself', 'itself', 'english', 3, 'general', 'soi', 'inv', None),
    ('ourselves', 'ourselves', 'english', 6, 'general', 'nous', 'inv', None),
    ('themselves', 'themselves', 'english', 6, 'general', 'eux', 'inv', None),
    ('anyone', 'anyone', 'english', 3, 'general', 'quiconque', 'inv', None),
    ('everyone', 'everyone', 'english', 3, 'general', 'chacun', 'inv', None),
    ('someone', 'someone', 'english', 3, 'general', 'quelquun', 'inv', None),
    ('nobody', 'nobody', 'english', 3, 'general', 'personne', 'inv', None),
    ('nothing', 'nothing', 'english', 3, 'general', 'rien', 'inv', None),
    ('whoever', 'whoever', 'english', 6, 'general', 'quiconque', 'inv', None),
    ('neither', 'neither', 'english', 6, 'general', 'aucun', 'inv', 'either'),
    ('either', 'either', 'english', 3, 'general', 'lun', 'inv', 'neither'),
    ('theirs', 'theirs', 'english', 3, 'general', 'leurs', 'inv', None),
    ('yours', 'yours', 'english', 3, 'general', 'votres', 'inv', None),
    ('whose', 'whose', 'english', 3, 'general', 'dont', 'inv', None),
    ('which', 'which', 'english', 3, 'general', 'lequel', 'inv', None),
    ('these', 'these', 'english', 3, 'general', 'ceux', 'inv', 'those'),
    ('those', 'those', 'english', 3, 'general', 'celles', 'inv', 'these'),
    ('ancient', 'ancient', 'french', 6, 'general', 'ancien', 'inv', 'modern'),
    ('bitter', 'bitter', 'english', 3, 'general', 'amer', 'inv', 'sweet'),
    ('clever', 'clever', 'english', 3, 'general', 'malin', 'inv', None),
    ('curious', 'curious', 'latin', 6, 'general', 'curieux', 'inv', None),
    ('eager', 'eager', 'french', 6, 'general', 'vif', 'inv', None),
    ('fierce', 'fierce', 'french', 6, 'general', 'feroce', 'inv', None),
    ('hollow', 'hollow', 'english', 3, 'general', 'creux', 'inv', 'solid'),
    ('humble', 'humble', 'latin', 6, 'general', 'humble', 'inv', 'proud'),
    ('lively', 'lively', 'english', 3, 'general', 'vivant', 'inv', None),
    ('modest', 'modest', 'latin', 6, 'general', 'modeste', 'inv', None),
    ('narrow', 'narrow', 'english', 3, 'general', 'etroit', 'inv', 'wide'),
    ('nimble', 'nimble', 'english', 6, 'general', 'agile', 'inv', None),
    ('patient', 'patient', 'latin', 6, 'general', 'patient', 'inv', None),
    ('proud', 'proud', 'french', 3, 'general', 'fier', 'inv', 'humble'),
    ('rapid', 'rapid', 'latin', 6, 'general', 'rapide', 'inv', 'slow'),
    ('shallow', 'shallow', 'english', 6, 'general', 'plat', 'inv', 'deep'),
    ('silent', 'silent', 'latin', 3, 'general', 'muet', 'inv', None),
    ('slender', 'slender', 'english', 6, 'general', 'mince', 'inv', None),
    ('smooth', 'smooth', 'english', 3, 'general', 'lisse', 'inv', 'rough'),
    ('steady', 'steady', 'english', 3, 'general', 'stable', 'inv', None),
    ('swift', 'swift', 'english', 3, 'general', 'rapide', 'inv', None),
    ('tender', 'tender', 'french', 3, 'general', 'tendre', 'inv', None),
    ('vivid', 'vivid', 'latin', 9, 'general', 'vif', 'inv', None),
    ('weary', 'weary', 'english', 6, 'general', 'las', 'inv', None),
    ('always', 'always', 'english', 3, 'general', 'toujours', 'inv', 'never'),
    ('barely', 'barely', 'english', 3, 'general', 'apenas', 'inv', None),
    ('briefly', 'briefly', 'latin', 6, 'general', 'bref', 'inv', None),
    ('calmly', 'calmly', 'french', 3, 'general', 'calmement', 'inv', None),
    ('deeply', 'deeply', 'english', 3, 'general', 'profond', 'inv', None),
    ('easily', 'easily', 'french', 3, 'general', 'aisement', 'inv', None),
    ('fairly', 'fairly', 'english', 3, 'general', 'assez', 'inv', None),
    ('freely', 'freely', 'english', 3, 'general', 'librement', 'inv', None),
    ('gently', 'gently', 'french', 3, 'general', 'doucement', 'inv', None),
    ('gladly', 'gladly', 'english', 3, 'general', 'volontiers', 'inv', None),
    ('hardly', 'hardly', 'english', 3, 'general', 'guere', 'inv', None),
    ('nearly', 'nearly', 'english', 3, 'general', 'presque', 'inv', None),
    ('often', 'often', 'english', 3, 'general', 'souvent', 'inv', 'seldom'),
    ('rarely', 'rarely', 'latin', 3, 'general', 'rarement', 'inv', None),
    ('seldom', 'seldom', 'english', 6, 'general', 'rarement', 'inv', 'often'),
    ('slowly', 'slowly', 'english', 3, 'general', 'lentement', 'inv', 'swiftly'),
    ('softly', 'softly', 'english', 3, 'general', 'doucement', 'inv', None),
    ('surely', 'surely', 'french', 3, 'general', 'surement', 'inv', None),
    ('swiftly', 'swiftly', 'english', 6, 'general', 'vite', 'inv', 'slowly'),
    ('truly', 'truly', 'english', 3, 'general', 'vraiment', 'inv', None),
    ('usually', 'usually', 'latin', 6, 'general', 'souvent', 'inv', None),
    ('warmly', 'warmly', 'english', 3, 'general', 'chaud', 'inv', None),
    ('widely', 'widely', 'english', 6, 'general', 'largement', 'inv', None),
    ('wisely', 'wisely', 'english', 3, 'general', 'sagement', 'inv', None),
    ('answer', 'answer', 'english', 3, 'general', 'repondre', 'inv', None),
    ('arrive', 'arrive', 'french', 3, 'general', 'arriver', 'inv', 'depart'),
    ('become', 'become', 'english', 3, 'general', 'devenir', 'inv', None),
    ('begin', 'begin', 'english', 3, 'general', 'commencer', 'inv', 'finish'),
    ('borrow', 'borrow', 'english', 3, 'general', 'emprunter', 'inv', 'lend'),
    ('breathe', 'breathe', 'english', 3, 'general', 'respirer', 'inv', None),
    ('choose', 'choose', 'english', 3, 'general', 'choisir', 'inv', None),
    ('climb', 'climb', 'english', 3, 'general', 'grimper', 'inv', None),
    ('create', 'create', 'latin', 3, 'general', 'creer', 'inv', None),
    ('decide', 'decide', 'latin', 3, 'general', 'decider', 'inv', None),
    ('depend', 'depend', 'latin', 6, 'general', 'dependre', 'inv', None),
    ('escape', 'escape', 'french', 3, 'general', 'fuir', 'inv', None),
    ('follow', 'follow', 'english', 3, 'general', 'suivre', 'inv', 'lead'),
    ('forgive', 'forgive', 'english', 3, 'general', 'pardonner', 'inv', None),
    ('gather', 'gather', 'english', 3, 'general', 'reunir', 'inv', None),
    ('happen', 'happen', 'english', 3, 'general', 'arriver', 'inv', None),
    ('listen', 'listen', 'english', 3, 'general', 'ecouter', 'inv', None),
    ('manage', 'manage', 'french', 6, 'general', 'gerer', 'inv', None),
    ('notice', 'notice', 'latin', 3, 'general', 'noter', 'inv', None),
    ('obtain', 'obtain', 'latin', 6, 'general', 'obtenir', 'inv', None),
    ('prefer', 'prefer', 'latin', 6, 'general', 'preferer', 'inv', None),
    ('realize', 'realise', 'french', 6, 'general', 'realiser', 'inv', None),
    ('organize', 'organise', 'greek', 6, 'general', 'organiser', 'inv', None),
    ('remain', 'remain', 'french', 3, 'general', 'rester', 'inv', None),
    ('repair', 'repair', 'french', 3, 'general', 'reparer', 'inv', None),
    ('return', 'return', 'french', 3, 'general', 'revenir', 'inv', None),
    ('search', 'search', 'french', 3, 'general', 'chercher', 'inv', None),
    ('settle', 'settle', 'english', 3, 'general', 'regler', 'inv', None),
    ('travel', 'travel', 'french', 3, 'general', 'voyager', 'inv', None),
    ('wander', 'wander', 'english', 3, 'general', 'errer', 'inv', None),
    ('whisper', 'whisper', 'english', 3, 'general', 'chuchoter', 'inv', None),
    ('wonder', 'wonder', 'english', 3, 'general', 'songer', 'inv', None),
    ('began', 'began', 'english', 3, 'general', 'commenca', 'inv', None),
    ('begun', 'begun', 'english', 6, 'general', 'commence', 'inv', None),
    ('became', 'became', 'english', 3, 'general', 'devint', 'inv', None),
    ('brought', 'brought', 'english', 3, 'general', 'apporta', 'inv', None),
    ('caught', 'caught', 'french', 3, 'general', 'attrapa', 'inv', None),
    ('chosen', 'chosen', 'english', 3, 'general', 'choisi', 'inv', None),
    ('climbed', 'climbed', 'english', 3, 'general', 'grimpa', 'inv', None),
    ('decided', 'decided', 'latin', 3, 'general', 'decida', 'inv', None),
    ('driven', 'driven', 'english', 3, 'general', 'conduit', 'inv', None),
    ('fallen', 'fallen', 'english', 3, 'general', 'tombe', 'inv', None),
    ('flown', 'flown', 'english', 3, 'general', 'vole', 'inv', None),
    ('forgot', 'forgot', 'english', 3, 'general', 'oublia', 'inv', None),
    ('fought', 'fought', 'english', 3, 'general', 'combattit', 'inv', None),
    ('frozen', 'frozen', 'english', 3, 'general', 'gele', 'inv', None),
    ('gathers', 'gathers', 'english', 6, 'general', 'reunit', 'inv', None),
    ('given', 'given', 'english', 3, 'general', 'donne', 'inv', None),
    ('grown', 'grown', 'english', 3, 'general', 'grandi', 'inv', None),
    ('heard', 'heard', 'english', 3, 'general', 'entendu', 'inv', None),
    ('hidden', 'hidden', 'english', 3, 'general', 'cache', 'inv', None),
    ('known', 'known', 'english', 3, 'general', 'connu', 'inv', None),
    ('listens', 'listens', 'english', 3, 'general', 'ecoute', 'inv', None),
    ('meant', 'meant', 'english', 3, 'general', 'voulu', 'inv', None),
    ('risen', 'risen', 'english', 6, 'general', 'leve', 'inv', None),
    ('shaken', 'shaken', 'english', 3, 'general', 'secoue', 'inv', None),
    ('shone', 'shone', 'english', 6, 'general', 'brilla', 'inv', None),
    ('spoken', 'spoken', 'english', 3, 'general', 'parle', 'inv', None),
    ('stolen', 'stolen', 'english', 3, 'general', 'vole', 'inv', None),
    ('struck', 'struck', 'english', 6, 'general', 'frappa', 'inv', None),
    ('sworn', 'sworn', 'english', 6, 'general', 'jure', 'inv', None),
    ('taught', 'taught', 'english', 3, 'general', 'enseigna', 'inv', None),
    ('thought', 'thought', 'english', 3, 'general', 'pensa', 'inv', None),
    ('thrown', 'thrown', 'english', 3, 'general', 'jete', 'inv', None),
    ('woken', 'woken', 'english', 6, 'general', 'eveille', 'inv', None),
    ('woven', 'woven', 'english', 6, 'general', 'tisse', 'inv', None),
    ('written', 'written', 'english', 3, 'general', 'ecrit', 'inv', None),

    # --- Tricky & Advanced Spelling Words ---
    ('preferred', 'preferred', 'latin', 9, 'general', 'prefere', 'inv', None),
    ('opinionated', 'opinionated', 'latin', 12, 'general', 'obstine', 'inv', None),
    ('conscientious', 'conscientious', 'latin', 12, 'general', 'consciencieux', 'inv', None),
    ('bureaucracy', 'bureaucracy', 'french', 12, 'history', 'bureaucratie', 'f_sg', None),
    ('accommodate', 'accommodate', 'latin', 9, 'general', 'accommoder', 'inv', None),
    ('millennium', 'millennium', 'latin', 12, 'history', 'millenaire', 'm_sg', None),
    ('maintenance', 'maintenance', 'french', 9, 'engineering', 'maintenance', 'f_sg', None),
    ('perseverance', 'perseverance', 'latin', 12, 'general', 'perseverance', 'f_sg', None),
    ('pronunciation', 'pronunciation', 'latin', 9, 'literature', 'prononciation', 'f_sg', None),
    ('questionnaire', 'questionnaire', 'french', 12, 'general', 'questionnaire', 'm_sg', None),
    ('entrepreneur', 'entrepreneur', 'french', 12, 'general', 'entrepreneur', 'm_sg', None),
    ('surveillance', 'surveillance', 'french', 12, 'history', 'surveillance', 'f_sg', None),
    ('indispensable', 'indispensable', 'latin', 12, 'general', 'indispensable', 'inv', None),
    ('mischievous', 'mischievous', 'french', 9, 'general', 'espiegle', 'inv', None),
    ('exaggerate', 'exaggerate', 'latin', 9, 'general', 'exagerer', 'inv', None),
    ('embarrassed', 'embarrassed', 'french', 9, 'general', 'embarrasse', 'inv', None),
    ('acknowledgment', 'acknowledgement', 'english', 12, 'literature', 'reconnaissance', 'f_sg', None),

]

# Deduplicate by (us, grade, subject)

# Part-of-speech classification for Easy-mode word-list abbreviations
_EN_PREP = {
    "above", "across", "after", "against", "along", "among", "around",
    "before", "behind", "below", "beneath", "beside", "between", "beyond",
    "during", "except", "inside", "outside", "through", "toward", "under",
    "until", "within", "without",
}
_EN_PRON = {
    "myself", "yourself", "himself", "herself", "itself", "ourselves",
    "themselves", "anyone", "everyone", "someone", "nobody", "nothing",
    "whoever", "neither", "either", "theirs", "yours", "whose", "which",
    "these", "those",
}
_EN_CONJ = {"whether"}
_EN_ADV = {
    "quietly", "always", "barely", "briefly", "calmly", "deeply", "easily",
    "fairly", "freely", "gently", "gladly", "hardly", "nearly", "often",
    "rarely", "seldom", "slowly", "softly", "surely", "swiftly", "truly",
    "usually", "warmly", "widely", "wisely",
}
_EN_ADJ = {
    "quiet", "somber", "sombre", "analog", "analogue", "skeptical", "sceptical",
    "pediatric", "paediatric", "skillful", "skilful", "ancient", "bitter",
    "clever", "curious", "eager", "fierce", "hollow", "humble", "lively",
    "modest", "narrow", "nimble", "patient", "proud", "rapid", "shallow",
    "silent", "slender", "smooth", "steady", "swift", "tender", "vivid",
    "weary", "opinionated", "conscientious", "indispensable", "mischievous",
    "embarrassed", "bright", "strong", "happy", "brave", "separate", "acidic",
    "foreign", "grateful", "chronic", "neural", "kinetic", "thermal", "evasive",
    "frugal", "ardent", "static", "dynamic", "prudent", "blatant", "trivial",
    "vital", "cynical", "naive", "eloquent", "diligent", "feasible", "coherent",
    "zealous", "cogent", "laconic", "salient", "viscous", "stable", "bijective",
    "ephemeral", "eternal", "pedantic", "esoteric", "anomalous", "marvelous",
    "marvellous", "preferred",
}
_EN_VERB = {
    "believe", "receive", "achieve", "fulfill", "fulfil", "analyze", "analyse",
    "catalyze", "catalyse", "paralyze", "paralyse", "harass", "imitate",
    "mutate", "mitigate", "worsen", "affirm", "refute", "concur", "bolster",
    "smolder", "smoulder", "answer", "arrive", "become", "begin", "borrow",
    "breathe", "choose", "climb", "create", "decide", "depend", "escape",
    "follow", "forgive", "gather", "happen", "listen", "manage", "notice",
    "obtain", "prefer", "realize", "realise", "organize", "organise", "remain",
    "repair", "return", "search", "settle", "travel", "wander", "whisper",
    "wonder", "began", "begun", "became", "brought", "caught", "chosen",
    "climbed", "decided", "driven", "fallen", "flown", "forgot", "fought",
    "frozen", "gathers", "given", "grown", "heard", "hidden", "known",
    "listens", "meant", "risen", "shaken", "shone", "spoken", "stolen",
    "struck", "sworn", "taught", "thought", "thrown", "woken", "woven",
    "written", "accommodate", "exaggerate", "canceled", "cancelled", "labeled",
    "labelled", "traveled", "travelled", "modeling", "modelling", "labeling",
    "labelling",
}

def infer_en_pos(word):
    w = word.lower()
    if w in _EN_PREP:
        return "prep."
    if w in _EN_PRON:
        return "pron."
    if w in _EN_CONJ:
        return "conj."
    if w in _EN_ADV:
        return "adv."
    if w in _EN_ADJ:
        return "adj."
    if w in _EN_VERB:
        return "v."
    return "n."


import json as _json, os as _os, random as _random

_WN_EN_BANK = None

def _load_wn_en_bank():
    global _WN_EN_BANK
    if _WN_EN_BANK is not None:
        return _WN_EN_BANK
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "wordnet_en_bank.json")
    try:
        with open(path, "r", encoding="utf-8") as f:
            _WN_EN_BANK = _json.load(f)
    except Exception:
        _WN_EN_BANK = []
    return _WN_EN_BANK

def get_word_pool(max_grade=12, subject="general", dialect="US"):
    """Return list of dicts filtered by grade (<= max_grade) and optional subject.
    When no subject is selected ('general'), randomly chooses 3-4 subject areas
    and pulls words from those random subject areas plus a balanced WordNet sample.
    """
    seen = set()
    pool = []
    if subject == "general":
        all_subjs = sorted({s for _u, _k, _r, _g, s, _f, _ft, _a in ENTRIES if s != "general"})
        chosen_subjs = set(_random.sample(all_subjs, min(4, len(all_subjs)))) if all_subjs else set()
        chosen_subjs.add("general")
    else:
        chosen_subjs = {subject}

    for us, uk, root, grade, subj, fr, fr_tag, ant in ENTRIES:
        if grade > max_grade:
            continue
        if subj not in chosen_subjs:
            continue
        word = us if dialect == "US" else uk
        if word in seen:
            continue
        seen.add(word)
        pool.append({
            "en": word,
            "fr": fr,
            "fr_tag": fr_tag,
            "root": root,
            "grade": grade,
            "subject": subj,
            "antonym": ant,
            "pos": infer_en_pos(word),
        })

    # If a specialized subject + low grade has too few words for a full board,
    # include higher-grade words from that subject, then general words as fallback.
    if len(pool) < 18 and subject != "general":
        for us, uk, root, grade, subj, fr, fr_tag, ant in ENTRIES:
            if subj != subject:
                continue
            word = us if dialect == "US" else uk
            if word in seen:
                continue
            seen.add(word)
            pool.append({
                "en": word,
                "fr": fr,
                "fr_tag": fr_tag,
                "root": root,
                "grade": grade,
                "subject": subj,
                "antonym": ant,
                "pos": infer_en_pos(word),
            })
    if len(pool) < 18:
        for us, uk, root, grade, subj, fr, fr_tag, ant in ENTRIES:
            if grade > max_grade:
                continue
            word = us if dialect == "US" else uk
            if word in seen:
                continue
            seen.add(word)
            pool.append({
                "en": word,
                "fr": fr,
                "fr_tag": fr_tag,
                "root": root,
                "grade": grade,
                "subject": subj,
                "antonym": ant,
                "pos": infer_en_pos(word),
            })

    if subject == "general":
        wn_rows = _load_wn_en_bank()
        if wn_rows:
            elig = [r for r in wn_rows if r[2] <= max_grade]
            if elig:
                seen_en = {p["en"].lower() for p in pool}
                # Sample a balanced mix (up to 90 words) so random subject words stay prominent
                sample_k = min(90, len(elig))
                for w, root, grd, pos in _random.sample(elig, sample_k):
                    if w not in seen_en:
                        seen_en.add(w)
                        pool.append({
                            "en": w,
                            "fr": w,
                            "fr_tag": "inv",
                            "root": root,
                            "grade": grd,
                            "subject": "general",
                            "antonym": None,
                            "pos": pos,
                        })
    return pool
