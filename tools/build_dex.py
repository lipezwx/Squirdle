"""Rebuild the Pokémon list embedded in index.html from PokeAPI's open data.

Usage:  python tools/build_dex.py  > dex.txt
Prints one line: every species #1..N in National Dex order, upper-case letters
only. Names that are not a single plain word in English (Mr. Mime, Ho-Oh,
Iron Valiant, Porygon2...) get a leading "*": they are accepted as guesses but
never picked as answers. Paste the line into the DEX string in index.html.
"""
import csv, io, re, unicodedata, urllib.request

BASE = "https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/"


def rows(name):
    with urllib.request.urlopen(BASE + name) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode("utf-8"))))


def letters(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub("[^A-Za-z]", "", "".join(c for c in s if not unicodedata.combining(c))).upper()


english = {int(r["pokemon_species_id"]): r["name"]
           for r in rows("pokemon_species_names.csv") if r["local_language_id"] == "9"}
out = []
for i in range(1, max(english) + 1):
    name = english[i]
    plain = re.fullmatch(r"[A-Za-zÀ-ÿ]+", name) is not None
    out.append(("" if plain else "*") + letters(name))
print(" ".join(out))
