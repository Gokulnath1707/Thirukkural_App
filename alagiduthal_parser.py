"""Tamil letter groups and rules for alagiduthal parsing."""

import argparse
import re
import sys
import unicodedata

UYIR = [
    "அ", "ஆ", "இ", "ஈ", "உ", "ஊ",
    "எ", "ஏ", "ஐ", "ஒ", "ஓ", "ஔ",
]

MEI = [
    "க்", "ங்", "ச்", "ஞ்", "ட்", "ண்",
    "த்", "ந்", "ப்", "ம்", "ய்", "ர்",
    "ல்", "வ்", "ழ்", "ள்", "ற்", "ன்", "ஃ",
]

UYIRMEI = [
    "க", "கா", "கி", "கீ", "கு", "கூ", "கெ", "கே", "கை", "கொ", "கோ", "கௌ",
    "ங", "ஙா", "ஙி", "ஙீ", "ஙு", "ஙூ", "ஙெ", "ஙே", "ஙை", "ஙொ", "ஙோ", "ஙௌ",
    "ச", "சா", "சி", "சீ", "சு", "சூ", "செ", "சே", "சை", "சொ", "சோ", "சௌ",
    "ஞ", "ஞா", "ஞி", "ஞீ", "ஞு", "ஞூ", "ஞெ", "ஞே", "ஞை", "ஞொ", "ஞோ", "ஞௌ",
    "ட", "டா", "டி", "டீ", "டு", "டூ", "டெ", "டே", "டை", "டொ", "டோ", "டௌ",
    "ண", "ணா", "ணி", "ணீ", "ணு", "ணூ", "ணெ", "ணே", "ணை", "ணொ", "ணோ", "ணௌ",
    "த", "தா", "தி", "தீ", "து", "தூ", "தெ", "தே", "தை", "தொ", "தோ", "தௌ",
    "ந", "நா", "நி", "நீ", "நு", "நூ", "நெ", "நே", "நை", "நொ", "நோ", "நௌ",
    "ப", "பா", "பி", "பீ", "பு", "பூ", "பெ", "பே", "பை", "பொ", "போ", "பௌ",
    "ம", "மா", "மி", "மீ", "மு", "மூ", "மெ", "மே", "மை", "மொ", "மோ", "மௌ",
    "ய", "யா", "யி", "யீ", "யு", "யூ", "யெ", "யே", "யை", "யொ", "யோ", "யௌ",
    "ர", "ரா", "ரி", "ரீ", "ரு", "ரூ", "ரெ", "ரே", "ரை", "ரொ", "ரோ", "ரௌ",
    "ல", "லா", "லி", "லீ", "லு", "லூ", "லெ", "லே", "லை", "லொ", "லோ", "லௌ",
    "வ", "வா", "வி", "வீ", "வு", "வூ", "வெ", "வே", "வை", "வொ", "வோ", "வௌ",
    "ழ", "ழா", "ழி", "ழீ", "ழு", "ழூ", "ழெ", "ழே", "ழை", "ழொ", "ழோ", "ழௌ",
    "ள", "ளா", "ளி", "ளீ", "ளு", "ளூ", "ளெ", "ளே", "ளை", "ளொ", "ளோ", "ளௌ",
    "ற", "றா", "றி", "றீ", "று", "றூ", "றெ", "றே", "றை", "றொ", "றோ", "றௌ",
    "ன", "னா", "னி", "னீ", "னு", "னூ", "னெ", "னே", "னை", "னொ", "னோ", "னௌ",
]

KURIL = [
    "அ", "இ", "உ", "எ", "ஒ",
    "க", "கி", "கு", "கெ", "கொ",
    "ங", "ஙி", "ஙு", "ஙெ", "ஙொ",
    "ச", "சி", "சு", "செ", "சொ",
    "ஞ", "ஞி", "ஞு", "ஞெ", "ஞொ",
    "ட", "டி", "டு", "டெ", "டொ",
    "ண", "ணி", "ணு", "ணெ", "ணொ",
    "த", "தி", "து", "தெ", "தொ",
    "ந", "நி", "நு", "நெ", "நொ",
    "ப", "பி", "பு", "பெ", "பொ",
    "ம", "மி", "மு", "மெ", "மொ",
    "ய", "யி", "யு", "யெ", "யொ",
    "ர", "ரி", "ரு", "ரெ", "ரொ",
    "ல", "லி", "லு", "லெ", "லொ",
    "வ", "வி", "வு", "வெ", "வொ",
    "ழ", "ழி", "ழு", "ழெ", "ழொ",
    "ள", "ளி", "ளு", "ளெ", "ளொ",
    "ற", "றி", "று", "றெ", "றொ",
    "ன", "னி", "னு", "னெ", "னொ",
]

NEDIL = [
    "ஆ", "ஈ", "ஊ", "ஏ", "ஐ", "ஓ", "ஔ",
    "கா", "கீ", "கூ", "கே", "கை", "கோ", "கௌ",
    "ஙா", "ஙீ", "ஙூ", "ஙே", "ஙை", "ஙோ", "ஙௌ",
    "சா", "சீ", "சூ", "சே", "சை", "சோ", "சௌ",
    "ஞா", "ஞீ", "ஞூ", "ஞே", "ஞை", "ஞோ", "ஞௌ",
    "டா", "டீ", "டூ", "டே", "டை", "டோ", "டௌ",
    "ணா", "ணீ", "ணூ", "ணே", "ணை", "ணோ", "ணௌ",
    "தா", "தீ", "தூ", "தே", "தை", "தோ", "தௌ",
    "நா", "நீ", "நூ", "நே", "நை", "நோ", "நௌ",
    "பா", "பீ", "பூ", "பே", "பை", "போ", "பௌ",
    "மா", "மீ", "மூ", "மே", "மை", "மோ", "மௌ",
    "யா", "யீ", "யூ", "யே", "யை", "யோ", "யௌ",
    "ரா", "ரீ", "ரூ", "ரே", "ரை", "ரோ", "ரௌ",
    "லா", "லீ", "லூ", "லே", "லை", "லோ", "லௌ",
    "வா", "வீ", "வூ", "வே", "வை", "வோ", "வௌ",
    "ழா", "ழீ", "ழூ", "ழே", "ழை", "ழோ", "ழௌ",
    "ளா", "ளீ", "ளூ", "ளே", "ளை", "ளோ", "ளௌ",
    "றா", "றீ", "றூ", "றே", "றை", "றோ", "றௌ",
    "னா", "னீ", "னூ", "னே", "னை", "னோ", "னௌ",
]

OTTRU = MEI

TAMIL_LETTERS = UYIR + MEI + UYIRMEI

KURIL_SET = set(KURIL)
NEDIL_SET = set(NEDIL)
OTTRU_SET = set(OTTRU)

LETTER_KIND = {
    **{letter: "kuril" for letter in KURIL},
    **{letter: "nedil" for letter in NEDIL},
    **{letter: "ottru" for letter in OTTRU},
}

TOKEN_MATCH_ORDER = sorted(TAMIL_LETTERS, key=len, reverse=True)
PUNCTUATION = set(".,;:!?()[]{}\"'`-/\\|")


def is_tamil_letter(value):
    return value in LETTER_KIND


def get_letter_kind(value):
    return LETTER_KIND.get(value, "unknown")


def tokenize_tamil(text):
    """Split text into known Tamil letter units, preserving spaces as separators."""
    tokens = []
    index = 0

    while index < len(text):
        char = text[index]

        if char.isspace():
            tokens.append({"text": char, "kind": "space"})
            index += 1
            continue

        if char in PUNCTUATION:
            tokens.append({"text": char, "kind": "punctuation"})
            index += 1
            continue

        match = None
        for letter in TOKEN_MATCH_ORDER:
            if text.startswith(letter, index):
                match = letter
                break

        if match is None:
            tokens.append({"text": char, "kind": "unknown"})
            index += 1
            continue

        tokens.append({"text": match, "kind": get_letter_kind(match)})
        index += len(match)

    return tokens


def split_words(text):
    """Return Tamil words without punctuation."""
    words = []
    current = []

    for token in tokenize_tamil(text):
        if token["kind"] in {"space", "punctuation"}:
            if current:
                words.append("".join(current))
                current = []
            continue

        current.append(token["text"])

    if current:
        words.append("".join(current))

    return words


def split_asai(word):
    """Split one word into ner/nirai asai by Tamil prosody length rules."""
    letters = [
        token
        for token in tokenize_tamil(word)
        if token["kind"] not in {"space", "punctuation"}
    ]
    asai = []
    index = 0

    while index < len(letters):
        current = letters[index]
        current_kind = current["kind"]
        next_token = letters[index + 1] if index + 1 < len(letters) else None
        next_kind = next_token["kind"] if next_token else None
        third_token = letters[index + 2] if index + 2 < len(letters) else None
        third_kind = third_token["kind"] if third_token else None
        # If we encounter an ottru (pulli) sequence, merge consecutive ottrus
        # and attach them to the previous asai when possible so they don't
        # form separate asai boundaries.
        if current_kind == "ottru":
            end = index + 1
            while end < len(letters) and letters[end]["kind"] == "ottru":
                end += 1

            group = letters[index:end]
            if asai:
                # attach ottru group to previous asai
                prev = asai[-1]
                prev["letters"].extend(group)
                prev["text"] = "".join(letter["text"] for letter in prev["letters"])
            else:
                # no previous asai, create an ottru asai
                asai.append(_make_asai("ottru", group))

            index = end
            continue

        if current_kind == "kuril":
            if next_kind == "ottru":
                asai.append(_make_asai("ner", letters[index:index + 2]))
                index += 2
                continue

            if next_kind in {"kuril", "nedil"}:
                end = index + 2
                if third_kind == "ottru":
                    end += 1
                asai.append(_make_asai("nirai", letters[index:end]))
                index = end
                continue

            asai.append(_make_asai("ner", letters[index:index + 1]))
            index += 1
            continue

        if current_kind == "nedil":
            end = index + 1
            if next_kind == "ottru":
                end += 1
            asai.append(_make_asai("ner", letters[index:end]))
            index = end
            continue

        asai.append(_make_asai(current_kind, letters[index:index + 1]))
        index += 1

    return asai


def split_word_seer_candidates(word):
    """Create valid 2/3-asai partitions for a word or joined word unit."""
    asai = split_asai(word)
    if not asai:
        return []
    if len(asai) == 1:
        return [[{
            "text": word,
            "asai": asai,
            "asai_pattern": [item["type"] for item in asai],
        }]]

    partitions = []

    def visit(start, chunks):
        if start == len(asai):
            if chunks:
                partitions.append([dict(chunk) for chunk in chunks])
            return
        for size in (2, 3):
            if start + size <= len(asai):
                group = asai[start:start + size]
                pattern = [item["type"] for item in group]
                if len(pattern) == 3 and pattern[-1] != "ner":
                    continue
                chunks.append({
                    "text": "".join(item["text"] for item in group),
                    "asai": group,
                    "asai_pattern": pattern,
                })
                visit(start + size, chunks)
                chunks.pop()

    visit(0, [])
    return partitions


def split_seer(line, target_count):
    """Split words into seers, while retaining written words as boundaries."""
    words = split_words(line)
    word_candidates = [split_word_seer_candidates(word) for word in words]
    if not word_candidates:
        return []

    combinations = [[]]
    for candidates in word_candidates:
        combinations = [
            existing + candidate
            for existing in combinations
            for candidate in candidates
        ]
        if len(combinations) > 5000:
            combinations = combinations[:5000]

    exact = [candidate for candidate in combinations if len(candidate) == target_count]
    if exact:
        return exact[0]

    flattened = []
    for candidate in combinations:
        if len(candidate) == 1:
            flattened.append(candidate)
    if flattened:
        return flattened[0]

    seers = []
    for candidate in combinations:
        if len(candidate) > len(seers):
            seers = candidate
    return seers[:target_count]


def _get_line_asai_types(line):
    return [asai_type for seer in line["seer"] for asai_type in seer["asai_pattern"]]


def _get_asai_label(kind):
    return {
        "ner": "நேர்",
        "nirai": "நிரை",
    }.get(kind, kind)


def _get_vaipaadu_name(asai_types):
    filtered = [kind for kind in asai_types if kind != "ottru"]
    if len(filtered) < 2:
        return None

    mapping = {
        # ஈரசைச் சீர்கள்
        ("ner", "ner"): "தேமா",
        ("nirai", "ner"): "புளிமா",
        ("nirai", "nirai"): "கருவிளம்",
        ("ner", "nirai"): "கூவிளம்",
        ("ner", "ner", "ner"): "தேமாங்காய்",
        ("nirai", "ner", "ner"): "புளிமாங்காய்",
        ("nirai", "nirai", "ner"): "கருவிளங்காய்",
        ("ner", "nirai", "ner"): "கூவிளங்காய்",
        ("ner", "ner", "nirai"): "தேமாங்கனி",
        ("nirai", "ner", "nirai"): "புளிமாங்கனி",
        ("nirai", "nirai", "nirai"): "கருவிளங்கனி",
        ("ner", "nirai", "nirai"): "கூவிளங்கனி",
    }

    if len(filtered) >= 3:
        result = mapping.get(tuple(filtered[-3:]))
        if result:
            return result

    return mapping.get(tuple(filtered[-2:]))


# ---------------------------------------------------------------------------
# KADAI SEER (ஈற்றுச்சீர் / கடைச்சீர்)
#
# The final seer of the kural is classified by its LAST ASAI only.
# The total number of asai in the seer (1, 2, or 3) does NOT matter.
#
#   last asai = ner     →  நாள்
#   last asai = nirai   →  மலர்
#   last asai = nerpu   →  காசு     (word ends in வல்லின உகரம்: கு சு டு து பு று)
#   last asai = niraipu →  பிறப்பு  (word ends in இடையின/மெல்லின உகரம்: ஙு ஞு ணு நு மு யு ரு லு வு ழு ளு னு)
# ---------------------------------------------------------------------------

# குற்றியலுகரம் — வல்லினம் + உ → nerpu → காசு
NERPU_FINALS = {"கு", "சு", "டு", "து", "பு", "று"}

# குற்றியலுகரம் — இடையினம் / மெல்லினம் + உ → niraipu → பிறப்பு
NIRAIPU_FINALS = {"ஙு", "ஞு", "ணு", "நு", "மு", "யு", "ரு", "லு", "வு", "ழு", "ளு", "னு"}


def _get_kadai_final_asai_type(word):
    """Classify a final short-u by the asai before it."""
    tokens = [t for t in tokenize_tamil(word) if t["kind"] not in {"space", "punctuation"}]
    if not tokens:
        return None
    last = tokens[-1]["text"]
    if last not in NERPU_FINALS and last not in NIRAIPU_FINALS:
        return None
    asai = split_asai(word)
    filtered = [item for item in asai if item["type"] != "ottru"]
    if len(filtered) >= 2:
        before_final = filtered[-2]["type"]
        return "niraipu" if before_final == "nirai" else "nerpu"
    if len(filtered) == 1:
        return "niraipu" if filtered[0]["type"] == "nirai" else "nerpu"
    return None


KADAI_SEER = {
    ("ner",):     "நாள்",
    ("nirai",):   "மலர்",
    ("nerpu",):   "காசு",
    ("niraipu",): "பிறப்பு",
}


def _get_kadai_seer_vaipaadu_name(asai_types, word=None):
    """Get vaipaadu name for the last seer (Kadai seer / ஈற்றுச்சீர்).

    Only the LAST asai element determines the result.
    The total number of asai (1, 2, or 3) does not matter.

    If `word` is provided, the word-final token is checked for
    kutriyalugaram (nerpu / niraipu) and overrides the last asai
    from split_asai when applicable.

    Examples:
        ["ner", "nirai", "ner"]          → last = "ner"     → "நாள்"
        ["nirai", "nirai"]               → last = "nirai"   → "மலர்"
        ["nerpu"]                        → last = "nerpu"   → "காசு"
        ["niraipu"]                      → last = "niraipu" → "பிறப்பு"
        ["nirai", "ner"], word="தறிவு"   → வு=niraipu override → "பிறப்பு"
        ["nirai", "ner"], word="உலகு"    → கு=nerpu override   → "காசு"
    """
    if not asai_types:
        return None

    # Ignore ottru — they are not independent asai
    filtered = [kind for kind in asai_types if kind != "ottru"]
    if not filtered:
        return None

    # Check for kutriyalugaram override when word is supplied
    if word is not None:
        kutriyalam = _get_kadai_final_asai_type(word)
        if kutriyalam is not None:
            return KADAI_SEER.get((kutriyalam,))

    last_asai = filtered[-1]
    return KADAI_SEER.get((last_asai,))


def parse_kural(kural_text):
    """Parse a two-line kural into lines, seer candidates, and asai."""
    lines = [line.strip() for line in kural_text.splitlines() if line.strip()]
    parsed_lines = []
    for line_index, line in enumerate(lines):
        target_count = 4 if line_index == 0 else 3
        parsed_lines.append({
            "text": line,
            "seer": split_seer(line, target_count),
        })

    last_line_idx = len(parsed_lines) - 1

    for line_idx, line in enumerate(parsed_lines):
        last_seer_idx = len(line["seer"]) - 1

        for seer_idx, seer in enumerate(line["seer"]):
            seer["asai_pattern_labels"] = [
                _get_asai_label(item) for item in seer["asai_pattern"]
            ]
            seer["syllable_count"] = _get_syllable_count(seer["asai_pattern"])

            # Kadai seer: only the very last seer of the very last line (line 2)
            is_kadai_seer = (
                line_idx == last_line_idx and
                seer_idx == last_seer_idx
            )

            if is_kadai_seer:
                seer["vaipaadu"] = _get_kadai_seer_vaipaadu_name(
                    seer["asai_pattern"],
                    word=seer["text"],
                )
            else:
                seer["vaipaadu"] = _get_vaipaadu_name(seer["asai_pattern"])

    line_seer_counts = [len(line["seer"]) for line in parsed_lines]
    seer_count = sum(line_seer_counts)
    line_asai_syllable_counts = [
        _get_syllable_count(
            [kind for seer in line["seer"] for kind in (seer.get("asai_pattern") or [])]
        )
        for line in parsed_lines
    ]

    # Thalai analysis
    thalai_list = _get_kural_thalai(parsed_lines)
    thalai_warnings = _get_thalai_warnings(thalai_list)

    all_warnings = _get_kural_warnings(line_seer_counts) + thalai_warnings

    return {
        "text": kural_text,
        "lines": parsed_lines,
        "line_seer_counts": line_seer_counts,
        "line_asai_syllable_counts": line_asai_syllable_counts,
        "thalai": thalai_list,
        "expected_line_seer_counts": [4, 3],
        "seer_count": seer_count,
        "expected_seer_count": 7,
        "is_kural_seer_count": seer_count == 7,
        "is_kural_line_pattern": line_seer_counts == [4, 3],
        "warnings": all_warnings,
    }


def make_alagiduthal_rows(kural_text):
    """Return flat table rows for a parsed kural."""
    parsed = parse_kural(kural_text)
    rows = []

    for line_index, line in enumerate(parsed["lines"], start=1):
        for seer_index, seer in enumerate(line["seer"], start=1):
            rows.append(
                {
                    "line": line_index,
                    "seer": seer_index,
                    "word": seer["text"],
                    "asai": ", ".join(asai["text"] for asai in seer["asai"]),
                    "pattern": ", ".join(_get_asai_label(item) for item in seer["asai_pattern"]),
                    "syllable_count": _get_syllable_count(seer["asai_pattern"]),
                    "vaipaadu": seer.get("vaipaadu") or "",
                }
            )

    return rows


def _get_syllable_count(pattern):
    return len([kind for kind in pattern if kind != "ottru"])


# ---------------------------------------------------------------------------
# THALAI (தளை) — Linkage Rules for Kural Venba
#
# Thalai is the rule governing how consecutive seers connect.
# It is determined by:
#   - The LAST asai of the previous seer (நின்றசீர்)
#   - The FIRST asai of the next seer (வரும்சீர்)
#
# Kural Venba allows ONLY two types of thalai:
#
# 1. இயற்சீர் வெண்டளை (Iyarcheer Vendalai) — Natural-seer linkage
#    - மா முன் நிரை: seer ends ner (தேமா/கூவிளம்) → next starts nirai
#    - விளம் முன் நேர்: seer ends nirai (புளிமா/கருவிளம்) → next starts ner
#
# 2. வெண்சீர் வெண்டளை (Vencheer Vendalai) — Ornamental-seer linkage
#    - காய் முன் நேர்: 3-asai seer ending ner (காய்ச்சீர்) → next starts ner
#      (தேமாங்காய், புளிமாங்காய், கருவிளங்காய், கூவிளங்காய்)
# ---------------------------------------------------------------------------

# Seer vaipaadu → whether it ends in ner or nirai (ignoring ottru)
_SEER_ENDS_NER = {"தேமா", "கூவிளம்", "தேமாங்காய்", "புளிமாங்காய்", "கருவிளங்காய்", "கூவிளங்காய்"}
_SEER_ENDS_NIRAI = {"புளிமா", "கருவிளம்", "தேமாங்கனி", "புளிமாங்கனி", "கருவிளங்கனி", "கூவிளங்கனி"}

# Seer vaipaadu → whether it is a 3-asai kAychIir
_KAAY_SEER = {"தேமாங்காய்", "புளிமாங்காய்", "கருவிளங்காய்", "கூவிளங்காய்"}

# Kadai seer types
_KADAI_ENDS_NER = {"நாள்", "காசு"}
_KADAI_ENDS_NIRAI = {"மலர்", "பிறப்பு"}


def _get_last_asai_of_seer(seer):
    """Get the last non-ottru asai kind for a seer."""
    pattern = seer.get("asai_pattern", [])
    filtered = [k for k in pattern if k != "ottru"]
    return filtered[-1] if filtered else None


def _get_first_asai_of_seer(seer):
    """Get the first non-ottru asai kind for a seer."""
    pattern = seer.get("asai_pattern", [])
    filtered = [k for k in pattern if k != "ottru"]
    return filtered[0] if filtered else None


def _classify_thalai(prev_seer, next_seer, prev_vaipaadu=None):
    """Classify thalai between two consecutive seers.

    Returns a dict with:
      - kind: "இயற்சீர் வெண்டளை", "வெண்சீர் வெண்டளை", or None
      - name: specific thalai name (e.g., "மா முன் நிரை")
      - detail: explanation
    """
    last_asai = _get_last_asai_of_seer(prev_seer)
    first_asai = _get_first_asai_of_seer(next_seer)

    if last_asai is None or first_asai is None:
        return {"kind": None, "name": None, "detail": ""}

    # Determine what the previous seer ends with
    prev_ends_ner = last_asai == "ner"
    prev_ends_nirai = last_asai == "nirai"

    # Check if previous seer is a 3-asai kAychIir (vencheer)
    prev_vaip = prev_vaipaadu or prev_seer.get("vaipaadu", "")
    prev_is_kaay = prev_vaip in _KAAY_SEER

    # A kaay seer must be followed by a ner-start seer.
    if prev_is_kaay and first_asai != "ner":
        return {
            "kind": "தவறான தளை",
            "name": f"{prev_vaip}: காய் முன் {_get_asai_label(first_asai)}",
            "detail": "காய்ச்சீர் நேர் தொடங்கும் சீரைத் தொடர்ந்து வர வேண்டும்",
        }

    # வெண்சீர் வெண்டளை — காய் முன் நேர்
    # Previous seer is kAychIir (3-asai) ending ner, next starts ner
    if prev_is_kaay and prev_ends_ner and first_asai == "ner":
        return {
            "kind": "வெண்சீர் வெண்டளை",
            "name": "காய் முன் நேர்",
            "detail": f"{prev_vaip} → நேர் தொடக்கம்",
        }

    # இயற்சீர் வெண்டளை — மா முன் நிரை
    # Previous seer ends ner (2-asai), next starts nirai
    if prev_ends_ner and first_asai == "nirai":
        return {
            "kind": "இயற்சீர் வெண்டளை",
            "name": "மா முன் நிரை",
            "detail": f"{prev_vaip or 'நேர்'} → நிரை தொடக்கம்",
        }

    # இயற்சீர் வெண்டளை — விளம் முன் நேர்
    # Previous seer ends nirai, next starts ner
    if prev_ends_nirai and first_asai == "ner":
        return {
            "kind": "இயற்சீர் வெண்டளை",
            "name": "விளம் முன் நேர்",
            "detail": f"{prev_vaip or 'நிரை'} → நேர் தொடக்கம்",
        }

    # Invalid thalai
    return {
        "kind": "தவறான தளை",
        "name": f"{_get_asai_label(last_asai)} → {_get_asai_label(first_asai)}",
        "detail": f"இது வெண்பா விதியை மீறுகிறது",
    }


def _get_kural_thalai(parsed_lines):
    """Compute thalai for all consecutive seer pairs in a kural."""
    thalai_list = []

    # Flatten all seers with line info
    all_seers = []
    for line_idx, line in enumerate(parsed_lines):
        for seer_idx, seer in enumerate(line["seer"]):
            all_seers.append({
                "line": line_idx + 1,
                "seer_idx": seer_idx + 1,
                "seer": seer,
            })

    # Compute thalai between each consecutive pair
    for i in range(len(all_seers) - 1):
        prev = all_seers[i]
        next_s = all_seers[i + 1]
        prev_seer = prev["seer"]
        next_seer = next_s["seer"]
        prev_vaipaadu = prev_seer.get("vaipaadu", "")

        thalai = _classify_thalai(prev_seer, next_seer, prev_vaipaadu)
        thalai_list.append({
            "from_line": prev["line"],
            "from_seer": prev["seer_idx"],
            "from_word": prev_seer["text"],
            "to_line": next_s["line"],
            "to_seer": next_s["seer_idx"],
            "to_word": next_seer["text"],
            "kind": thalai["kind"],
            "name": thalai["name"],
            "detail": thalai["detail"],
        })

    return thalai_list


def _get_thalai_warnings(thalai_list):
    """Check if all thalai in the kural are valid for Venba."""
    warnings = []
    for t in thalai_list:
        if t["kind"] == "தவறான தளை":
            warnings.append(
                f"வரி {t['from_line']}, சீர் {t['from_seer']}→{t['to_seer']}: "
                f"தவறான தளை ({t['name']})"
            )
    return warnings


def format_alagiduthal_table(kural_text):
    """Format a parsed kural as a simple Markdown table."""
    parsed = parse_kural(kural_text)
    rows = make_alagiduthal_rows(kural_text)
    table = [
        "| Line | Seer | Word | Asai | Pattern | Syllables | Vaipaadu |",
        "|---|---:|---|---|---|---:|---|",
    ]

    for row in rows:
        table.append(
            "| {line} | {seer} | {word} | {asai} | {pattern} | {syllable_count} | {vaipaadu} |".format(
                **row
            )
        )

    table.append("")
    table.append(f"Seer count: {parsed['seer_count']} / {parsed['expected_seer_count']}")
    table.append(f"Line pattern: {parsed['line_seer_counts']} / [4, 3]")

    if parsed["warnings"]:
        table.append("Warnings: " + "; ".join(parsed["warnings"]))

    return "\n".join(table)


def print_alagiduthal_table(kural_text):
    print(format_alagiduthal_table(kural_text))


def analyze(kural_text):
    """Return a pure, NFC-normalized JSON-compatible alagiduthal analysis."""
    normalized = unicodedata.normalize("NFC", str(kural_text or ""))
    normalized = re.sub(r"<br\s*/?>", "\n", normalized, flags=re.IGNORECASE)
    if not normalized.strip():
        return {
            "text": "",
            "lines": [],
            "valid": False,
            "rules": [{"name": "உள்ளீடு", "pass": False, "reason": "குறள் உரை காலியாக உள்ளது"}],
            "warnings": ["குறள் உரை காலியாக உள்ளது"],
            "thalai": [],
            "thodai": [],
        }

    parsed = parse_kural(normalized)
    seer_rules = []
    all_valid = True

    for line_index, line in enumerate(parsed["lines"], start=1):
        for seer_index, seer in enumerate(line["seer"], start=1):
            shape = len([kind for kind in seer["asai_pattern"] if kind != "ottru"])
            ends_ner = _get_last_asai_of_seer(seer) == "ner"
            valid_shape = shape == 2 or (shape == 3 and ends_ner)
            reason = "சீர் வடிவம் சரி"
            if not valid_shape:
                reason = f"{shape} அசை; ஒரு சீரில் 2 அசைகள் அல்லது நிரை முடியும் 3 அசைகள் தேவை"
                all_valid = False
            seer_rules.append({
                "name": f"வரி {line_index}, சீர் {seer_index} வடிவம்",
                "pass": valid_shape,
                "reason": reason,
            })

    line_rule = {
        "name": "வரி மற்றும் சீர் எண்ணிக்கை",
        "pass": parsed["is_kural_line_pattern"] and parsed["is_kural_seer_count"],
        "reason": "வரி முறை 4 + 3 மற்றும் மொத்தம் 7 சீர்கள்" if
                  (parsed["is_kural_line_pattern"] and parsed["is_kural_seer_count"])
                  else "வரிகள்/சீர்கள் எதிர்பார்த்த குரல் வெண்பா வடிவத்தில் இல்லை",
    }
    if not line_rule["pass"]:
        all_valid = False

    thalai_rules = []
    for thalai in parsed["thalai"]:
        passed = thalai["kind"] != "தவறான தளை"
        if not passed:
            all_valid = False
        thalai_rules.append({
            "name": f"தளை வரி {thalai['from_line']} சீர் {thalai['from_seer']} → வரி {thalai['to_line']} சீர் {thalai['to_seer']}",
            "pass": passed,
            "reason": thalai["detail"] if passed else thalai["detail"],
        })

    rules = seer_rules + [line_rule] + thalai_rules
    return {
        "text": normalized,
        "lines": [
            {
                "text": line["text"],
                "seer": [
                    {
                        "text": seer["text"],
                        "asai": [
                            {"text": asai["text"], "type": asai["type"]}
                            for asai in seer["asai"]
                        ],
                        "asai_pattern": seer["asai_pattern"],
                        "vaipaadu": seer.get("vaipaadu"),
                    }
                    for seer in line["seer"]
                ],
            }
            for line in parsed["lines"]
        ],
        "line_seer_counts": parsed["line_seer_counts"],
        "seer_count": parsed["seer_count"],
        "thalai": parsed["thalai"],
        "thodai": [],
        "valid": all_valid,
        "rules": rules,
        "warnings": parsed["warnings"],
    }


def _make_asai(kind, letters):
    return {
        "type": kind,
        "text": "".join(letter["text"] for letter in letters),
        "letters": letters,
    }


def _get_kural_warnings(line_seer_counts):
    warnings = []

    if len(line_seer_counts) != 2:
        warnings.append("Expected 2 kural lines.")

    if sum(line_seer_counts) != 7:
        warnings.append("Expected 7 seer candidates.")

    if line_seer_counts != [4, 3]:
        warnings.append("Expected line seer pattern 4 + 3.")

    return warnings


def _get_kural_text_by_number(kural_number):
    from kural_data import Thirukkural

    Thirukkural()
    for kural in Thirukkural.db:
        if kural.no == kural_number:
            return kural.ta

    raise ValueError(f"Kural not found: {kural_number}")


def _build_arg_parser():
    parser = argparse.ArgumentParser(
        description="Print alagiduthal parsing for a Thirukkural as a table."
    )
    parser.add_argument(
        "kural_number",
        nargs="?",
        type=int,
        default=1,
        help="Kural number to parse from kural_data.py. Defaults to 1.",
    )
    parser.add_argument(
        "--text",
        help="Parse custom kural text instead of loading by number.",
    )
    return parser


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    args = _build_arg_parser().parse_args(argv)
    kural_text = args.text if args.text else _get_kural_text_by_number(args.kural_number)
    print_alagiduthal_table(kural_text)


if __name__ == "__main__":
    main()