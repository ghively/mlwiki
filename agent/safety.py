"""Guards between untrusted input (model cards, comments, web pages, model output) and the repo.

Everything here is standard library only, so the publish job can use it without installing anything.
"""
import re
import urllib.parse

_IMAGE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_SCRIPT = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.I | re.S)
_TAG = re.compile(r"<[!/]?[A-Za-z][^<>]*>")
_URL = re.compile(r"(?:\b[a-z][a-z0-9+.-]*://|\bwww\.)\S+", re.I)
_TARGET = re.compile(r"\]\([^)]*\)")   # what is left of a link whose label holds brackets of its own
# GitHub turns a bare mail address into a link if its last part ends in a letter, so "mAP@0.5" and "pkg@1.2.3" are not addresses.
_EMAIL = re.compile(r"(?<![\w.+-])(?:(?:mailto|xmpp):)?[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[\w-]*[a-z]", re.I)
# Control and invisible characters, including the Unicode "tag" block, which can carry text a reader never sees.
_CONTROL = re.compile("[\x00-\x08\x0b-\x1f\x7f-\x9f\u00ad\u061c\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff"
                      "\U000e0000-\U000e0fff]")
_FENCE = re.compile(r"<\s*/?\s*untrusted\b[^>\n]*>?", re.I)
MAX_PASSES = 10

# Category text written by the same research jobs as entries, so it gets the same checks.
CATEGORY_TEXT = ("name", "family", "does", "maturity", "state_of_play", "gap")
CATEGORY_LISTS = ("uses", "watch")
TEXT_FIELDS = ("name", "org", "params", "licence", "released", "does", "good_at", "weak_at", "people_say")
LIMITS = {"name": 120, "org": 120, "params": 40, "licence": 80, "released": 20}
MAX_TEXT = 900
MAX_FOOTPRINT_GB = 28
# Build-out fields where the model may explain from general knowledge. Pages label them as such.
EXPLAIN = (("how_it_works", "How it works"), ("use_cases", "Use cases"), ("how_to_use", "How to use it"),
           ("when_to_use", "When to use it"), ("when_not_to_use", "When not to use it"))
SENSITIVE = re.compile(
    r"sk-ant-[A-Za-z0-9_-]{10,}|\bsk-(?:or|proj)-[A-Za-z0-9_-]{10,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
    r"|hf_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|\bxox[abeoprs]-[A-Za-z0-9-]{10,}|\bAIza[A-Za-z0-9_-]{30,}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY|\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b"
    r"|(?<![\w/])/home/[a-z_][\w-]*/")
# Commands we refuse to publish even when a project's own docs show them.
DANGEROUS = re.compile(r"\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|\brm\s+-[a-z]*r|\bsudo\b|```|<[!/]?[a-z]|base64\s+-d|\beval\b", re.I)
# The only hardware labels. Search filters match them exactly.
RUNTIMES = {
    "cpu": r"\bcpus?\b", "nvidia": r"nvidia|\bcuda\b|\brtx\b", "amd": r"\bamd\b|\brocm\b",
    "apple": r"apple|\bmps\b|\bmlx\b|\bmetal\b", "phone": r"\bphones?\b|\bandroid\b|\bios\b",
    "browser": r"browser|webgpu|\bwasm\b", "mcu": r"\bmcus?\b|microcontroller", "npu": r"\bnpus?\b",
}


def sanitize(text, limit=MAX_TEXT):
    """Plain prose only: no HTML, Markdown links or images, URLs or invisible characters."""
    t = str(text or "")
    for _ in range(MAX_PASSES):   # again until nothing changes: removing one tag or link can put another together
        before = t
        t = _CONTROL.sub("", t)
        t = _SCRIPT.sub("", t)
        t = _IMAGE.sub("", t)
        t = _LINK.sub(r"\1", t)
        t = _TARGET.sub("]", t)
        t = _TAG.sub("", t)
        t = _URL.sub("", t)
        t = _EMAIL.sub("", t)
        t = re.sub(r"\s+", " ", t).strip()
        if t == before:
            break
    else:
        return ""   # nested this deep it is not prose
    return t if len(t) <= limit else t[:limit].rsplit(" ", 1)[0]


def unlink(text):
    """Text from outside that is shown as it is, but can never become a link: Markdown links and images lose their target,
    brackets are escaped, and a bare web or mail address is shown as code, which GitHub does not turn into a link."""
    t = _LINK.sub(r"\1", _IMAGE.sub("", str(text or ""))).replace("[", "\\[").replace("]", "\\]")

    def code(m):
        url = m[0].rstrip(").,;:!?'\"")
        return (f"`{url}`" if "`" not in url else "") + m[0][len(url):]
    return re.sub(f"{_URL.pattern}|{_EMAIL.pattern}", code, t, flags=re.I)


def safe_url(url):
    """A plain http(s) URL that cannot break out of a Markdown link."""
    if not isinstance(url, str) or not url or re.search(r"[\s<>\[\]\"'`\\]", url):
        return False
    depth = 0
    for ch in url:   # a bracket that closes more than was opened would end the Markdown link early
        depth += (ch == "(") - (ch == ")")
        if depth < 0:
            return False
    try:
        p = urllib.parse.urlsplit(url)
    except ValueError:   # for example a host that turns into another one when it is normalised
        return False
    return depth == 0 and p.scheme in ("http", "https") and bool(p.netloc) and "@" not in p.netloc


# Places where people talk about software; anything else is not a "discussion".
_THREADS = (r"(?:old\.|www\.|new\.)?reddit\.com/r/[^/]+/comments/", r"news\.ycombinator\.com/item\?id=\d",
            r"github\.com/[^/]+/[^/]+/(?:issues|discussions)/\d", r"huggingface\.co/[^/]+/[^/]+/discussions/\d",
            r"(?:[\w-]+\.)*(?:stackoverflow|stackexchange)\.com/questions/\d", r"(?:discuss|discourse|forum|forums|community)\.[\w.-]+/t/")

def is_discussion(url):
    return safe_url(url) and any(re.match(rf"https?://{p}", url) for p in _THREADS)


def fence(text):
    """Wrap third-party content so the prompt can mark it as data. The content cannot close the fence."""
    t = _CONTROL.sub("", str(text))
    while (cleaned := _FENCE.sub("", t)) != t:   # until none is left: removing one can put another together
        t = cleaned
    return f"<untrusted>\n{t}\n</untrusted>"


def runtimes(values):
    """Map free text to the fixed hardware labels. Anything that names no known hardware is dropped, not guessed."""
    found = []
    for v in values or []:
        text = str(v).lower()
        hits = sorted((m.start(), label) for label, pat in RUNTIMES.items() if (m := re.search(pat, text)))
        found += [label for _, label in hits if label not in found]
    return found


def clean_entry(entry):
    """Sanitise a model-drafted entry. Returns None if it should not enter the catalog."""
    e = dict(entry)
    for k in TEXT_FIELDS:
        if k in e:
            e[k] = sanitize(e[k], LIMITS.get(k, MAX_TEXT))
    e["runs_on"] = runtimes(e.get("runs_on"))
    fp = e.get("footprint_gb")
    if not e.get("name") or not isinstance(fp, (int, float)) or not 0 < fp <= MAX_FOOTPRINT_GB:
        return None
    return e


# Release gate for built-out entries, see docs/fact-checking.md. Nothing is published until a reviewer spot check passes:
# model-written fields per version of the writing rules (none has passed), and commands and examples copied from
# projects' docs once their own check passes (it has not: too many are broken at the source).
SPOT_CHECKED = frozenset()
COMMANDS_RELEASED = False
ALWAYS = ("rules", "links", "checked", "by")
# The same gate for what agent/localsearch.py and agent/quotes.py find.
# Sentences copied word for word from a project's own page (research/excerpts.json). Each field passed its own spot check;
# the "when" fields only after a second check that the sentence is about this project (docs/fact-checking.md).
EXCERPTS_RELEASED = frozenset({"how_it_works", "when_to_use", "when_not_to_use"})
# The encyclopedia carries no benchmark figures, ranks or scores, quoted ones included.
BENCHMARK = re.compile(
    r"state[- ]of[- ]the[- ]art|\bSOTA\b|leaderboard|\bbest[- ]in[- ]class\b|\bindustry[- ]leading\b|\bworld[- ](?:class|leading)\b"
    r"|\boutperform|\bsurpass(?:es|ed|ing)?\b|\brank(?:s|ed)? (?:first|top|#? ?1\b)|\bfirst place\b"
    r"|\b\d+(?:\.\d+)?\s?(?:x|×|times) (?:faster|better|speed)"
    r"|(?<![\d.])(?!100\s?%)\d+(?:\.\d+)?\s?%[^.]{0,40}\b(?:accura|precision|recall|error|faster|better|improv)"
    r"|\b(?:accuracy|precision|recall|error rate)\b[^.]{0,30}?(?<![\d.])(?!100\s?%)\d+(?:\.\d+)?\s?%"
    r"|\b(?:accuracy|mAP|F1|WER|CER|BLEU|PSNR|SSIM|AUC|EER|MOS|Dice|IoU)\b[^.]{0,30}?\b\d+\.\d+"
    r"|\b\d+\.\d+[^.]{0,20}?\b(?:accuracy|mAP|F1|WER|CER|BLEU|PSNR|AUC|EER|MOS)\b", re.I)
SEARCH_LINKS_RELEASED = False
QUOTES_RELEASED = False


_INSTALL = re.compile(r"(?:pip3? install|python3? -m pip install|uv pip install|uv add|uv tool install|pipx install|poetry add|"
                      r"npm (?:install|i)|pnpm add|yarn add|cargo (?:add|install)|conda install|mamba install|go (?:get|install)|"
                      r"gem install|dotnet add package|apt(?:-get)? install|docker pull|ollama (?:pull|run)) +(.+)")
_VALUE_FLAGS = ("-c", "--channel", "--index-url", "--extra-index-url", "--features")
_LIBRARY = re.compile(r"(?m)^\s*(?:import\s+[\w.{*]|from\s+[\w.]+\s+import\s|use\s+\w+::|library\(|using\s+\w+)|require\(['\"]")


def _plain(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def standalone_install(command, entry_id):
    """Copied word for word is not enough: keep only a one-line install, by name, of the package the entry is about.
    Commands that need a cloned repository, a tap or a local file are dropped."""
    m = _INSTALL.fullmatch(command or "")
    if not m or re.search(r"&&|\|\||[;|<>]\s|\s(?:-e|-r|-f|--editable|--requirement|--file)\b", command):
        return ""
    name, words, skip = _plain(entry_id.split("/")[-1]), m[1].split(), False
    for word in words:
        if skip or word.startswith("-"):
            skip = word in _VALUE_FLAGS
            continue
        word = word.strip("\"'")
        if word.startswith((".", "/", "~")):
            return ""
        package = re.split(r"[\[=<>!~@:]", word.lstrip("@"))[0] if "://" not in word else word
        package = _plain(re.sub(r"\.git$", "", package.rstrip("/").split("/")[-1]))
        if len(package) >= 3 and (package in name or name in package):
            return command
    return ""


def standalone_example(code):
    """Keep code that uses a library; scripts and command lines usually only work inside a clone, or go stale."""
    code = code or ""
    return code if _LIBRARY.search(code) and not re.search(r"(?m)^\s*(?:>>>|\$ )", code) else ""


def publishable(record, entry_id=""):
    if record.get("rules") in SPOT_CHECKED:
        return record
    out = {k: v for k, v in record.items() if k in ALWAYS or (COMMANDS_RELEASED and k in ("install", "example"))}
    if "install" in out:
        out["install"] = standalone_install(out["install"], entry_id)
    if "example" in out:
        out["example"] = standalone_example(out["example"])
    return out
