"""Reader-facing clean-up of research text, applied by the build so every page reads the same way.

The research passes left two kinds of notes about their own work in the text: placeholders such as "No thread read for this
entry" in a dozen wordings, and the research agent's first person ("I found no ...", "the page I read"). Neither tells a
reader anything about the model. This module removes the placeholders and turns the first person into impersonal wording.
It only rewords or drops the agent's notes: text inside quotation marks (someone else's words) is never changed.
Standard library only, deterministic, and covered by tests/test_tidy.py.
"""
import re

# Quoted spans are other people's words: masked before any rule runs, then put back.
_QUOTED = re.compile(r"“[^”]*”|\"[^\"]*\"|(?<![\w'])'[^']+'(?![\w'])")
# The research agent speaking about its own work ("I found no ...", "the page I read", "my estimate"). Other first person,
# such as an issue title quoted without quotation marks ("how do I ..."), is left alone.
_FIRST = re.compile(r"\bI (?:did|didn't|could|couldn't|found|read|saw|see|opened|open|checked|check|only|have|haven't|was|"
                    r"looked|searched|confirmed|confirm|verified|verify|find|list|am|also|actually)\b|\b[Mm]y (?:estimate|inference|read|"
                    r"reading|search|own knowledge|knowledge)\b")

# A clause that only says no discussion was read or found, in any of the wordings the research passes used.
_NO = r"(?:no|not much|none|nothing)"
_TALK = (r"(?:threads?|discussions?|reports?|feedback|comments?|reviews?|posts?|write-?ups?|forums?|usage threads?"
         r"|community|practitioners?|field reports?|replications?|head-to-head|comparisons?|evaluations?|verdicts?)")
_LOOKED = r"the research (?:also )?(?:did not|didn't|could not|couldn't|has not) (?:find|read|open|see|check|extract)\b"
PLACEHOLDER = re.compile(
    rf"^(?:(?:(?:very |too )?new|early|it is new)(?: release)?[;,:]?\s*)?(?:the research (?:also )?found )?(?:"
    rf"{_NO}\b(?: [\w'/-]+){{0,6}}? {_TALK}\b.*"                                   # No (dedicated) forum thread read ...
    rf"|{_NO} (?:outside |third-party |independent |hands-on |dedicated |recent |fresh )*{_TALK}.*"
    rf"|(?:little|few) (?:[\w-]+ ){{0,3}}{_TALK}\b(?: (?:read|found|located))?"
    rf"|not sourced from (?:a|any) {_TALK}.*"                     # (the research found) little discussion
    rf"|{_LOOKED}.*{_TALK}\b.*"                                                    # the research did not read user threads
    rf"|the research read (?:the|a|its) [\w ]{{0,40}}but no {_TALK}.*"
    rf"|not (?:sampled|checked|researched|searched|read|covered|discussed|mentioned)\b.*"   # Not checked (beyond the repo)
    rf"|[^,;]{{0,60}}\bhad no (?:[\w-]+ ){{0,2}}{_TALK} (?:read|found)"                  # the repository itself had no thread read
    rf"|too new\b.*|(?:very )?new|early"                                         # a bare "New." says nothing                                                               # Too new for threads
    rf"|(?:web )?search (?:was )?unavailable.*"
    rf"|(?:newer project, )?not yet widely discussed.*"
    rf")$", re.I)
# The same note at the end of a clause: "..., but the research found no practitioner threads."
_TAIL = re.compile(rf"(?:,|;)?\s+(?:but|and|so|though|although)\s+(?:the research (?:also )?(?:found|read) (?:no|little|few)\b|{_LOOKED})"
                   rf"[^.;]*\b{_TALK}\b[^.;]*", re.I)

# ... or a short note at the very end of a clause: "About 190 likes but no threads read", "few stars, no forum threads read".
_END = re.compile(rf"(?:,?\s+(?:but|and|with)\s+|,\s*)(?:had )?(?:no|few|little) (?:[\w-]+ ){{0,3}}?{_TALK}"
                  rf"(?: (?:were |was )?(?:read|found|searched|checked|located))?(?: yet| so far)?\s*$", re.I)

# Phrases inside a kept clause that only describe the research session.
_SESSION = [
    (re.compile(r"\s*\((?:read|checked|opened|seen) (?:in )?this (?:pass|sweep|session)\)", re.I), ""),
    (re.compile(r"\s*\b(?:in|during|for) this (?:pass|sweep|session|run)\b", re.I), ""),
    (re.compile(r"\s*\bthis (?:pass|sweep|session)\b", re.I), ""),
    (re.compile(r"\s*\bfor this (?:entry|item)\b", re.I), ""),
    (re.compile(r"^General reputation or signal only:\s*", re.I), ""),
]

# Elsewhere (category text, what an entry does or is weak at) a session reference is reworded rather than dropped, so a
# stated limit stays: "not verified in this pass" -> "not verified"; "the most downloaded in this pass" -> "... when checked".
_WHEN = re.compile(r"\s*\b(?:(?:in|during|for|from) )?this (?:pass|sweep|session|run)\b", re.I)
_NEGATED = re.compile(r"\b(?:not|no|n't|could not|unverified|failed|timed out|exhausted|unavailable|ran out|blocked)\b", re.I)
# A sentence in category text that only reports which forums the research could not reach.
_THREAD_NOTE = re.compile(
    r"\b(?:reddit|hacker news|hn|forums?|community|outside-the-repo|threads?|discussions?|opinions?|forum searches|web searches)\b"
    r".*\b(?:could not be (?:read|searched|reached)|(?:were|was) not (?:read|searched|reachable|located|reviewed)|not reachable|"
    r"could not (?:read|run|be read)|did not find|read for this|were read|threads read|was exhausted|ran out|quota)\b"
    r"|^this sweep could not\b|\bpeople_say\b", re.I)


def _when(part):
    part = re.sub(r"\bwhich this (?:pass|sweep|session|run) did not ([\w-]+)", r"which were not \1", part)
    return _WHEN.sub("" if _NEGATED.search(part) else " when checked", part)


# The research agent's first person, reworded. "I found no ..." becomes "the research found no ...", which keeps the
# meaning (the research looked and did not find; it does not claim that nothing exists). In a relative clause ("the page
# I read") a past participle reads better ("the page read"). Order matters.
_PRESENT = {"list": "lists", "have": "has", "see": "sees", "find": "finds", "check": "checks", "open": "opens",
            "confirm": "confirms", "verify": "verifies", "am": "is", "was": "was"}
_PP = {"read": "read", "saw": "seen", "opened": "opened", "found": "found", "checked": "checked", "confirmed": "confirmed",
       "verified": "verified", "looked for": "looked for", "searched": "searched"}
_SUBJECT = r"(^\s*|[:(,]\s*|\b(?:but|and|so|though|although|because|while|where|when|as)\s+)"
_REWORD = [
    (re.compile(r"\b(?:the|this|a|an) (?:footprint|figure|VRAM figure|footprint figure|size|estimate)?\s*is my estimate\b", re.I),
     lambda m: m[0].replace("my estimate", "an estimate")),
    (re.compile(r"\bmy (estimate|inference|reading)\b"), r"an \1"),
    (re.compile(r"\bMy (estimate|inference|reading)\b"), r"An \1"),
    (re.compile(r"\b(?:by|in) my search\b"), "in a search"),
    (re.compile(r"\bmy (?:own )?knowledge\b"), "general knowledge"),
    (re.compile(r"\bI actually (opened|read)\b"), r"\1"),
    (re.compile(r"\bin my read\b"), "in the sources checked"),
    (re.compile(r"\b(?:in )?what I (?:could )?(?:read|saw)\b"), "in the sources checked"),
    (re.compile(r"\b(?:in )?(?:the )?sources I (?:read|saw|checked)\b"), "in the sources checked"),
    (re.compile(r"\b(?:that )?I could (?:read|see|confirm|reach|cite)\b"), "available"),
    (re.compile(r"\banywhere I found\b"), "in the sources checked"),
    (re.compile(r"\bthe same day I checked\b"), "the same day it was checked"),
    (re.compile(r"\bat the time I read\b"), "at the time of checking"),
    (re.compile(r"\bwas all I found\b"), "was all that was found"),
    # the subject of a clause: "I could not confirm X" -> "the research could not confirm X"
    (re.compile(rf"{_SUBJECT}I (list|have|see|find|check|open|confirm|verify|am)\b"), lambda m: f"{m[1]}the research {_PRESENT[m[2]]}"),
    (re.compile(rf"{_SUBJECT}I\b(?! (?:list|have|see|find|check|open|confirm|verify|am)\b)"), r"\1the research"),
    # a relative clause: "the page I read", "the issues I saw", "the GGUF I found"
    (re.compile(r"\b(?:that )?I (read|saw|opened|found|checked|confirmed|verified|looked for|searched)\b"), lambda m: _PP[m[1]]),
]


def _mask(text):
    spans = []

    def keep(m):
        spans.append(m[0])
        return f"\x00{len(spans) - 1}\x00"
    return _QUOTED.sub(keep, text), spans


def _unmask(text, spans):
    return re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m[1])], text)


def _clauses(text):
    """Sentences, and the parts of a sentence between semicolons: (text, the mark that ended it, whether it began a sentence)."""
    out = []
    for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z\x00(“\"'])", text.strip()):
        parts = sentence.split("; ")
        for n, part in enumerate(parts):
            out.append((part, ";" if n < len(parts) - 1 else "", n == 0))
    return out


def _join(clauses):
    """Put the kept clauses back together. A clause that now starts a sentence, and did not before, gets a capital."""
    text = ""
    for part, end, began in clauses:
        part = part.strip(" ,;:")
        if not part:
            continue
        if (not text or text.endswith((".", "!", "?"))) and not began and re.match(r"[a-z]+(?=[\s,;:]|$)", part):
            part = part[0].upper() + part[1:]   # an ordinary word; names such as "audio.cpp" or "v2" keep their case
        text = f"{text} {part}{end}" if text else part + end
        if end == "" and not re.search(r"[.!?\x00]$", text):
            text += "."
    text = text.rstrip(";")
    return text if not text or re.search(r"[.!?\x00]$", text) else text + "."


def _finish(original, result):
    """A field that did not end with a full stop (a size, a licence, a fragment) does not get one either."""
    if result.endswith(".") and not re.search(r"[.!?][\"”')]*\s*$", original):
        return result[:-1]
    return result


def first_person(text):
    """Impersonal wording for the research agent's notes about itself. Quoted words stay as they are."""
    if not text or not _FIRST.search(text):
        return text
    masked, spans = _mask(text)
    if not _FIRST.search(masked):
        return text
    kept = []
    for part, end, began in _clauses(masked):
        if _FIRST.search(part):
            for pattern, repl in _REWORD:
                part = pattern.sub(repl, part)
            if _FIRST.search(part):
                continue          # nothing impersonal is left to say
            began = began and not part.startswith("the research")
        kept.append((part, end, began))
    return _finish(text, _unmask(_join(kept), spans))


def drop_session_notes(text):
    """Remove placeholders about the research itself ("No thread read", "Not checked") and keep everything else."""
    if not text:
        return ""
    masked, spans = _mask(str(text))
    kept = []
    for part, end, began in _clauses(masked):
        for pattern, repl in _SESSION:
            part = pattern.sub(repl, part)
        cut = _END.sub("", _TAIL.sub("", part.rstrip(". ")))
        part = cut if cut != part.rstrip(". ") else part
        if PLACEHOLDER.match(part.strip().rstrip(".!")):
            continue
        kept.append((part, end, began))
    return _finish(str(text), _unmask(_join(kept), spans))


def people_say(text):
    return drop_session_notes(first_person(str(text or "")))


def text(value, category=False):
    """Any other research text: first person reworded, session references reworded, and in category text the sentences
    that only say which forums could not be read are dropped. Text without such notes comes back unchanged."""
    if not isinstance(value, str) or not value:
        return value
    value = first_person(value)
    if not _WHEN.search(value) and not (category and _THREAD_NOTE.search(value)):
        return value
    masked, spans = _mask(value)
    kept = []
    for part, end, began in _clauses(masked):
        if category and _THREAD_NOTE.search(part):
            continue
        kept.append((_when(part), end, began))
    return _finish(value, _unmask(_join(kept), spans))
