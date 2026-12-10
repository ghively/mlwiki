# Research data

`chunks.json` lists the original category groups (slug, family, categories). `raw/` holds one JSON file per research pass:

- `<chunk>.json`: the first pass and hunt for one group of categories.
- `new-*.json`: whole categories added by the gap hunt.
- `band32-*.json`: the 32 GB class (entries between 16 and 28 GB).
- `daily-*.json`: new models added by the daily research agent.

`family.json` (one level up) holds the family links authors declare on Hugging Face; `tools/links.py` writes it.

`tools/build_pages.py` reads every file here and builds the encyclopedia. Files without a `categories` key are skipped.

## Format

```json
{
  "chunk": "slug", "family": "Family name", "researched": "YYYY-MM-DD",
  "categories": [{
    "name": "Category", "does": "what this kind of model does", "uses": ["..."],
    "maturity": "mature | moving-fast | early | research-only | unsolved",
    "state_of_play": "a paragraph on where the category stands",
    "gap": "what still doesn't exist or doesn't work locally",
    "watch": ["places to follow new releases"],
    "entries": [{
      "name": "Model or method", "org": "who made it", "kind": "neural-model | classical-method | library | tool-app",
      "params": "e.g. 82M", "footprint_gb": 0.3, "runs_on": ["CPU", "CUDA", "Apple Silicon"],
      "licence": "Apache-2.0", "released": "YYYY-MM", "status": "active | maintained | stale | superseded",
      "does": "...", "good_at": "...", "weak_at": "...", "people_say": "...",
      "links": {"hf": "...", "repo": "...", "paper": "...", "home": "..."},
      "community_links": ["threads people actually wrote"]
    }]
  }],
  "new_categories": ["categories spotted but not yet researched"]
}
```

`footprint_gb` is the memory the model needs to run at its usual precision or a common quantization. Entries over 28 GB are dropped at build time; 16 GB or less is the core tier, the rest is the 32 GB class. No benchmark scores go in these files.
