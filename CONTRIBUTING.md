# Contributing

Read [AGENTS.md](AGENTS.md): it applies to people and AI agents alike.

1. Edit `research/raw/*.json`, never the generated pages.
2. `python3 tools/build_pages.py`
3. `python3 -m unittest discover -s tests` and `uvx ruff@0.14.0 check agent lookup tools tests` (the version CI pins;
   `ruff.toml` selects the rules explicitly, so a newer ruff checks the same ones)
4. `python3 tools/validate.py --base origin/main`
5. Open a pull request.
