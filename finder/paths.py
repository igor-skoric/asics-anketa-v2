ANSWER_PATHS = (
    ("road/comfort/soft", "Asfalt → Udobnost → Mekan korak", 1),
    ("road/comfort/support", "Asfalt → Udobnost → Dodatni oslonac", 2),
    ("road/speed/training", "Asfalt → Brzina → Trening", 3),
    ("road/speed/race", "Asfalt → Brzina → Trka", 4),
    ("trail/protection/technical", "Trail → Zaštita → Neravan teren", 5),
    ("trail/protection/smooth", "Trail → Zaštita → Prohodan teren", 6),
    ("trail/light/technical", "Trail → Lakoća → Neravan teren", 7),
    ("trail/light/smooth", "Trail → Lakoća → Prohodan teren", 8),
)

DEFAULT_SHOES = {
    "road/comfort/soft": ["gel-nimbus", "gel-cumulus", "dynablast"],
    "road/comfort/support": ["gel-kayano", "gt-2000"],
    "road/speed/training": ["superblast", "novablast", "noosa-tri", "dynablast", "versablast"],
    "road/speed/race": ["metaspeed", "magic-speed", "noosa-tri"],
    "trail/protection/technical": ["trabuco-max"],
    "trail/protection/smooth": ["trabuco-max"],
    "trail/light/technical": ["fujispeed", "metafuji-trail"],
    "trail/light/smooth": ["fujispeed", "metafuji-trail"],
}

TRAIL_EXTRA = "blazeblast"

# Kratke oznake u imenu Google Analytics događaja (limit 40 znakova).
# Isti kod važi na sva tri tržišta. Posle objave se ne menja.
SHOE_EVENT_CODES = {
    "metaspeed": "meta",
    "magic-speed": "magic",
    "superblast": "super",
    "megablast": "mega",
    "novablast": "nova",
    "gel-nimbus": "nimbus",
    "gel-nimbus-tr": "nimtr",
    "gel-cumulus": "cumul",
    "gel-kayano": "kayano",
    "gel-pulse": "pulse",
    "gt-2000": "gt2000",
    "gt-2000-tr": "gt2tr",
    "trabuco-max": "trabu",
    "trabuco": "trbc",
    "trabuco-terra": "terra",
    "fujispeed": "fuji",
    "blazeblast": "blaze",
    "metafuji-trail": "mfuji",
    "noosa-tri": "noosa",
    "dynablast": "dyna",
    "versablast": "versa",
}

FAMILY_NAMES = {
    "metaspeed": "METASPEED™",
    "magic-speed": "MAGIC SPEED™",
    "superblast": "SUPERBLAST™",
    "megablast": "MEGABLAST™",
    "novablast": "NOVABLAST™",
    "gel-nimbus": "GEL-NIMBUS™",
    "gel-nimbus-tr": "GEL-NIMBUS™ TR",
    "gel-cumulus": "GEL-CUMULUS™",
    "gel-kayano": "GEL-KAYANO™",
    "gel-pulse": "GEL-PULSE™",
    "gt-2000": "GT-2000™",
    "gt-2000-tr": "GT-2000™ TR",
    "trabuco-max": "TRABUCO MAX™",
    "trabuco": "TRABUCO™",
    "trabuco-terra": "TRABUCO TERRA™",
    "fujispeed": "FUJISPEED™",
    "blazeblast": "BLAZEBLAST™",
    "metafuji-trail": "METAFUJI TRAIL™",
    "noosa-tri": "NOOSA TRI™",
    "dynablast": "DYNABLAST™",
    "versablast": "VERSABLAST™",
}
