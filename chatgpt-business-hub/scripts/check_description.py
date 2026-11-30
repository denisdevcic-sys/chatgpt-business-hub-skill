#!/usr/bin/env python3
"""Check a ChatGPT Business Hub profile description before it goes into the editor.

The Business Hub field "More about your business (optional)" stops at 300 characters,
spaces included, and silently cuts anything longer. This script gives the exact count
(Unicode NFC, so Croatian diacritics count as one character each) and flags copy that
OpenAI's review is likely to trim or that breaks agency house style.

Usage:
  python3 check_description.py "Your description text"
  python3 check_description.py --file description.txt
  python3 check_description.py --file variants.txt --split   # one variant per blank-line block
  python3 check_description.py --gbp --file gbp.txt --split  # Google Business Profile description (750)

Exit code 0 = PASS (no BLOCK issues), 1 = FAIL.
"""
import argparse
import re
import sys
import unicodedata

LIMIT = 300

# BLOCK: superlatives / unverifiable ranking claims. These get trimmed in review and give
# ChatGPT nothing it can verify. Croatian entries use stems to catch all inflections.
BLOCK_PATTERNS = [
    # English
    r"\bbest\b", r"\bbest[- ]in[- ]class\b", r"\bindustry[- ]leading\b", r"\bmarket[- ]leading\b",
    r"\bleading\b", r"\bleader\b", r"#\s?1\b", r"\bno\.?\s?1\b", r"\bnumber one\b",
    r"\bworld[- ]class\b", r"\bcutting[- ]edge\b", r"\brevolutionary\b", r"\bunparalleled\b",
    r"\bunmatched\b", r"\bunrivall?ed\b", r"\bultimate\b", r"\bpremier\b", r"\bsecond to none\b",
    r"\bfinest\b", r"\btop[- ]notch\b",
    # Croatian
    r"\bnajbolj\w*", r"\bvodeć\w*", r"\bbroj\s?1\b", r"\bbr\.\s?1\b", r"\bnenadmaš\w*",
    r"\brevolucionarn\w*", r"\bsvjetske klase\b", r"\bnajkvalitetnij\w*", r"\bbez premca\b",
    r"\bnajpovoljnij\w*", r"\bnajbrž\w*",
]

# WARN: allowed only if the claim is verifiable on the client's website or a third-party
# source. The strategist must confirm or remove.
WARN_PATTERNS = [
    r"\binnovative\b", r"\bpremium\b", r"\bunique\b", r"\bguarantee\w*\b", r"\blargest\b",
    r"\bbiggest\b", r"\btop[- ]rated\b", r"\baward[- ]winning\b", r"\btrusted\b", r"\bexpert\w*\b",
    r"\bjedinstven\w*", r"\binovativn\w*", r"\bvrhunsk\w*", r"\bgarantira\w*", r"\bjamč\w*",
    r"\bnajveć\w*", r"\bnagrađivan\w*", r"\bstručn\w*", r"\bpouzdan\w*",
    # Regulated categories: exclusivity and outcome / time promises (v1.3)
    r"\bonly\b", r"\bjedin(i|a|e|o|u|om|im)\b", r"\bu roku od\b", r"\bwithin \d+ days\b",
    r"\b\d+\s?dana\b", r"\bsigurno\b", r"\buspješnost\w*",
]

# GBP description (--gbp): Google's description guidelines exclude links, contact data and
# promotional offers; the field is 750 characters.
GBP_BLOCK_PATTERNS = [r"https?://", r"\bwww\.", r"\b[\w.-]+\.(hr|com|eu|net|org)\b", r"@",
                      r"\+?\d[\d\s/-]{7,}\d"]
GBP_WARN_PATTERNS = [r"\bpopust\w*", r"\bakcij\w*", r"\bpromocij\w*", r"\bbesplatn\w*", r"\bdiscount\w*",
                     r"\bfree\b", r"\bsale\b", r"€|\bEUR\b"]

DASH_CHARS = {"\u2014": "em dash", "\u2013": "en dash"}


def norm(text: str) -> str:
    return unicodedata.normalize("NFC", text.strip())


def check(text: str, limit: int, gbp: bool = False) -> tuple[bool, list[str]]:
    raw = text.strip()
    t = norm(raw)
    issues = []
    n = len(t)
    if len(raw) != n:
        issues.append(f"INFO  Text was in decomposed Unicode ({len(raw)} code points before NFC). "
                      f"Paste the NFC version so diacritics count once.")
    status = "OK" if n <= limit else "BLOCK"
    issues.append(f"{status:5} Character count: {n} / {limit} (spaces included)"
                  + ("" if n <= limit else f" - over by {n - limit}; the field will cut or refuse it"))
    if n < 120:
        issues.append(f"WARN  Only {n} characters. Usually too thin to state what/who/where/proof.")
    low = t.lower()
    for p in BLOCK_PATTERNS:
        for m in re.finditer(p, low):
            issues.append(f"BLOCK Hype or ranking claim: '{t[m.start():m.end()]}' - replace with a verifiable fact")
    for p in WARN_PATTERNS:
        for m in re.finditer(p, low):
            issues.append(f"WARN  Needs proof on site or remove: '{t[m.start():m.end()]}'")
    for ch, name in DASH_CHARS.items():
        if ch in t:
            issues.append(f"BLOCK House style: {name} found - use a standard hyphen (-) or rewrite")
    if "!" in t:
        issues.append("WARN  Exclamation mark reads as promotional")
    if "[MISSING" in t.upper():
        issues.append("BLOCK Contains a [MISSING - VERIFY WITH CLIENT] placeholder - not submit-ready")
    if re.search(r"https?://|www\.", low):
        issues.append("WARN  URL inside description - the Website field already carries it")
    if re.search(r"[\w.+-]+@[\w-]+\.\w+", t):
        issues.append("WARN  Email inside description - the Contact tab already carries it")
    year_range = re.compile(r"^(19|20)\d\d\s*-\s*(19|20)\d\d$")
    if any(len(re.sub(r"\D", "", m)) >= 8 and not year_range.match(m.strip())
           for m in re.findall(r"\+?\d[\d\s/-]{6,}\d", t)):
        issues.append("WARN  Phone-like number inside description - the Contact tab already carries it")
    caps = re.findall(r"\b[A-ZČĆŽŠĐ]{4,}\b", t)
    if caps:
        issues.append(f"WARN  ALL-CAPS words {sorted(set(caps))} - fine for acronyms, not for emphasis")
    if gbp:
        for p in GBP_BLOCK_PATTERNS:
            for m in re.finditer(p, t):
                issues.append(f"BLOCK GBP: links, email and phone numbers are not allowed in the description: '{t[m.start():m.end()]}'")
        for p in GBP_WARN_PATTERNS:
            for m in re.finditer(p, low):
                issues.append(f"WARN  GBP: reads as an offer or price - keep only if it is a plain fact: '{t[m.start():m.end()]}'")
    passed = not any(i.startswith("BLOCK") for i in issues)
    return passed, issues


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("text", nargs="?", help="Description text (quote it)")
    ap.add_argument("--file", help="Read text from a UTF-8 file")
    ap.add_argument("--split", action="store_true", help="Treat blank-line-separated blocks as separate variants")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--gbp", action="store_true", help="Google Business Profile description: 750 limit, no links/contact data, offer warnings")
    a = ap.parse_args()
    if a.limit is None:
        a.limit = 750 if a.gbp else LIMIT
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            content = f.read()
    elif a.text:
        content = a.text
    else:
        content = sys.stdin.read()
    blocks = [b for b in re.split(r"\n\s*\n", content) if b.strip()] if a.split else [content]
    all_ok = True
    for i, b in enumerate(blocks, 1):
        ok, issues = check(b, a.limit, a.gbp)
        all_ok &= ok
        label = f"Variant {i}" if len(blocks) > 1 else "Description"
        print(f"=== {label}: {'PASS' if ok else 'FAIL'} ===")
        print(norm(b))
        for line in issues:
            print("  " + line)
        print()
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
