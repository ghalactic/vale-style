"""Generate Ghalactic/USSpelling.yml from the English Speller Database (ESDB).

ESDB, previously known as SCOWL, records every spelling of a word and ranks
each spelling for American and British English. This script finds each word
form whose spelling isn't the preferred American one, and pairs it with the
preferred American spelling of the same form.

Usage: python3 generate-us-spelling.py SCOWL_PRE_TXT > Ghalactic/USSpelling.yml

SCOWL_PRE_TXT is data/scowl-pre.txt from https://github.com/en-wl/wordlist.
Its format is described in that repository's README.
"""

import re
import sys
from collections import defaultdict

# The largest ESDB size to take spellings from. Size 70 is the size of the
# "large" spell-checking dictionaries.
MAX_SIZE = 70

# A spelling that is a preferred American spelling in some other sense at or
# below this size is never flagged. Size 60 is the size of the default
# spell-checking dictionaries.
AMERICAN_ELSEWHERE_SIZE = 60

# ESDB's variant levels. Lower is more preferred.
VARIANT_LEVELS = {
    "": 0,  # non-variant
    ".": 1,  # include
    "=": 2,  # equal
    "?": 3,  # disagreement
    "v": 4,  # common
    "~": 5,  # variant
    "V": 6,  # acceptable
    "@": 7,  # archaic
    "-": 8,  # uncommon
    "x": 9,  # invalid
}

SPELLING_INFO = re.compile(r"^[ABZCD_][.=?v~V@x-]?( [ABZCD_][.=?v~V@x-]?)*( \{\d+\})?$")


def parse_spellings(text):
    """Return {spelling code: variant level} for a line's VARIANT-INFO."""
    return {
        token[0]: VARIANT_LEVELS[token[1:]]
        for token in text.split(" ")
        if not token.startswith("{")
    }


def parse_alternative_spellings(text):
    """Return {spelling code: variant level} for a DERIVED-VARIANT-INFO.

    A code may be omitted, in which case "*" stands for every spelling.
    """
    spellings = {}
    for token in text.split(" "):
        if token and token[0] in "ABZCD_":
            spellings[token[0]] = VARIANT_LEVELS.get(token[1:], 9)
        else:
            spellings["*"] = VARIANT_LEVELS.get(token, 9)
    return spellings


def clean_word(text):
    """Strip ESDB's annotations from a word, or return None for a gap."""
    text = text.strip()
    if text == "-":
        return None
    return text.lstrip("-@!").rstrip("*-@~!†") or None


def split_entries(text):
    """Split a line's derived forms on commas that aren't inside parentheses."""
    entries, depth, current = [], 0, ""
    for char in text:
        depth += {"(": 1, ")": -1}.get(char, 0)
        if char == "," and depth == 0:
            entries.append(current.strip())
            current = ""
        else:
            current += char
    if current.strip():
        entries.append(current.strip())
    return entries


def parse_slot(entry):
    """Return the (word, spellings) alternatives for one derived form.

    The spellings are None when they're the same as the line's.
    """
    if not (entry.startswith("(") and entry.endswith(")")):
        return [(clean_word(entry), None)]
    alternatives = []
    for alternative in entry[1:-1].split(" | "):
        if ": " in alternative:
            info, word = alternative.split(": ", 1)
            alternatives.append((clean_word(word), parse_alternative_spellings(info)))
        else:
            alternatives.append((clean_word(alternative), None))
    return alternatives


def parse_line(text):
    """Parse one line of a group, or return None for a line to skip."""
    text = text.split("#", 1)[0].rstrip()
    fields = text.split(": ")
    size = re.match(r"\d+", fields[0])
    if not size or len(fields) < 2:
        return None
    fields = fields[1:]

    spellings = None
    if fields[0] == "+":
        return None  # an override line
    if SPELLING_INFO.match(fields[0]):
        spellings = parse_spellings(fields[0])
        fields = fields[1:]
    if not fields:
        return None

    lemma = re.match(r"(\S+)(?: <([^>]+)>)?", fields[0])
    if not lemma or " " in fields[0].split(" <")[0]:
        return None  # a multi-word entry

    entries = split_entries(": ".join(fields[1:])) if len(fields) > 1 else []
    return {
        "size": int(size.group()),
        "spellings": spellings,
        "pos": lemma.group(2),
        "slots": [[(clean_word(lemma.group(1)), None)]] + [parse_slot(e) for e in entries],
    }


def american_level(spellings):
    """Return the American variant level, or None if it isn't American."""
    if spellings is None:
        return 0
    if "A" in spellings:
        return spellings["A"]
    return spellings.get("*")


def is_flagged(spellings):
    """Report whether spellings describe a non-preferred American spelling.

    That's a British spelling that isn't American at all, or an American
    spelling below ESDB's "include" level.
    """
    level = american_level(spellings)
    if level is None:
        return spellings is not None and ("B" in spellings or "Z" in spellings)
    return level >= 2


def read_groups(path):
    """Yield each group of lines, where a group is one sense of a word."""
    group = []
    with open(path, encoding="utf-8") as file:
        for text in file:
            if text.startswith("#"):
                continue
            if not text.strip():
                if group:
                    yield group
                group = []
                continue
            line = parse_line(text)
            if line:
                group.append(line)
    if group:
        yield group


def shape(line):
    """Return what a line's American counterpart must have in common with it."""
    return (line["pos"], tuple(i for i, slot in enumerate(line["slots"]) if slot[0][0]))


def main():
    american_elsewhere = set()
    replacements = defaultdict(set)
    lemmas = defaultdict(set)

    for group in read_groups(sys.argv[1]):
        for line in group:
            for slot in line["slots"]:
                for word, spellings in slot:
                    level = american_level(spellings or line["spellings"])
                    if word and line["size"] <= AMERICAN_ELSEWHERE_SIZE and level is not None and level <= 1:
                        american_elsewhere.add(word.lower())

        # A line that only lists derived forms, such as plurals, belongs to the
        # lemma of the nearest earlier line with the same spellings. When a
        # whole line is a variant spelling, its lemma is a variant spelling too,
        # such as "dialog" on the line that lists "dialogs".
        lemma = None
        lemma_by_spellings = {}
        for line in group:
            key = str(line["spellings"])
            if line["slots"][0][0][0]:
                lemma = line["slots"][0][0][0]
                lemma_by_spellings[key] = lemma
            line["lemma"] = lemma_by_spellings.get(key, lemma)

        # A derived form can list its spellings as alternatives within the line,
        # such as "(A: canceled | Av B: cancelled)". Alternatives without
        # spelling codes, such as "(abode | ~: abided)", are different forms of
        # the word rather than different spellings, so they're skipped.
        for line in group:
            if line["size"] > MAX_SIZE:
                continue
            for slot in line["slots"]:
                preferred = [
                    word
                    for word, spellings in slot
                    if word and spellings and spellings.get("A") == 0
                ]
                for word, spellings in slot:
                    if word and preferred and spellings and "*" not in spellings and is_flagged(spellings):
                        replacements[word].update(preferred)

        # Otherwise each spelling has its own line. A group lists each American
        # line before its counterparts, so the k-th flagged line of a shape
        # pairs with the k-th American line of that shape.
        american_lines = defaultdict(list)
        flagged_lines = defaultdict(list)
        for line in group:
            if not line["spellings"]:
                continue
            if american_level(line["spellings"]) in (0, 1):
                american_lines[shape(line)].append(line)
            elif is_flagged(line["spellings"]):
                flagged_lines[shape(line)].append(line)

        for key, lines in flagged_lines.items():
            for line, american in zip(lines, american_lines.get(key, [])):
                if line["size"] > MAX_SIZE:
                    continue
                for i, slot in enumerate(line["slots"]):
                    word = slot[0][0]
                    if not word or len(slot) > 1:
                        continue
                    preferred = american["slots"][i][0][0]
                    if preferred and word != preferred:
                        replacements[word].add(preferred)
                        lemmas[word].add(line["lemma"])

    swaps = {}
    for word, preferred in replacements.items():
        # Skip possessives, which Vale already matches through the base word,
        # and proper nouns. Also skip a spelling that is the preferred American
        # spelling of another word, or a form of a word whose lemma is, such as
        # "dialogs", because "dialog" is the preferred spelling for a dialog box.
        if "'" in word or word[0].isupper():
            continue
        if any(w and w.lower() in american_elsewhere for w in lemmas[word] | {word}):
            continue
        preferred = sorted(p for p in preferred if "'" not in p)
        if preferred:
            swaps[word] = preferred

    print("# Generated by scripts/generate-us-spelling.py. Don't edit by hand.")
    print("extends: substitution")
    print("message: \"Use the US spelling '%s' instead of '%s'.\"")
    print("link: https://developers.google.com/style/spelling")
    print("level: error")
    print("ignorecase: true")
    print("action:")
    print("  name: replace")
    print("swap:")
    for word in sorted(swaps, key=str.lower):
        print(f"  {word}: {'|'.join(swaps[word])}")


main()
