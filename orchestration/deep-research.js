export const meta = {
  name: 'mlwiki-deep-research',
  description: 'Deep-research every small-specialist-model category (<=16 GB), hunt missed models, find missing categories',
  phases: [
    { title: 'Research', detail: 'one researcher per chunk of ~10 categories', model: 'sonnet' },
    { title: 'Hunt', detail: 'independent second pass per chunk for missed models', model: 'sonnet' },
    { title: 'Gaps', detail: 'find categories the catalog is missing' },
    { title: 'New', detail: 'research the new categories', model: 'sonnet' },
  ],
}

const OUT = args.out
const DATE = args.date

const FORMAT = `
JSON file format (UTF-8, one object):
{
  "chunk": "<slug>", "family": "<family name>", "researched": "${DATE}",
  "categories": [
    {
      "name": "<category name, without '(swept only)' or GAP markers>",
      "does": "<one plain sentence: what this kind of model/method does>",
      "uses": ["<example use>", "..."],
      "maturity": "mature | moving-fast | early | research-only | unsolved",
      "state_of_play": "<3-6 plain sentences: what exists, what people actually use, what changed recently, open problems>",
      "entries": [
        {
          "name": "<model/method/tool name>",
          "org": "<maker or 'community'>",
          "kind": "neural-model | classical-method | library | tool-app",
          "params": "<e.g. 0.6B, 25M, n/a>",
          "footprint_gb": <smallest practical RAM/VRAM in GB to run it, quantized allowed; number, or null if unknown>,
          "runs_on": ["cpu","nvidia","amd","apple","phone","browser","mcu","npu"],
          "licence": "<SPDX id or plain words; say 'non-commercial' / 'gated' plainly>",
          "released": "<YYYY-MM or YYYY or unknown>",
          "status": "active | maintained | stale | superseded",
          "does": "<1-2 plain sentences: what it does and what makes it different>",
          "good_at": "<plain words, no scores>",
          "weak_at": "<plain words, no scores>",
          "people_say": "<1-3 sentences: what practitioners say about it in forums/issues/threads>",
          "links": {"hf": "...", "repo": "...", "paper": "...", "home": "..."},
          "community_links": ["<url of a thread/issue/post you actually read>"]
        }
      ],
      "watch": ["<orgs, repos, subreddits, hubs to follow for this category>"],
      "gap": "<empty string, or what is still missing as an open model>"
    }
  ],
  "new_categories": [ {"name": "...", "family": "...", "why": "...", "examples": ["..."]} ]
}
Omit link keys you do not have. Never invent a URL: only include URLs you opened or saw in search results.`

const RULES = `
SCOPE (strict):
- This catalog is about SMALL SPECIALIST models and methods: anything useful that runs in 16 GB of RAM or VRAM or less (quantized builds count). If it cannot fit in 16 GB even quantized, leave it out.
- Leave out closed / cloud-only / API-only models entirely. Open weights, open source, or locally runnable freeware only (paid local apps may appear as kind "tool-app" when people widely use them; say the licence plainly).
- Include traditional machine learning and non-neural methods (statistics, classic CV, signal processing, search, solvers, rule engines) with their standard libraries, alongside neural models.
- NO benchmark numbers, leaderboard ranks or scores. Describe capability in plain words and report what people say.
- Prefer primary sources (model card, repo, paper) for facts like size and licence; use community sources (Reddit, Hacker News, GitHub issues/discussions, forums, blogs) for what people say.

HOW TO SEARCH (go deep, get your hands dirty):
- Hugging Face Hub: load the Hugging Face tools with ToolSearch (query "hugging face hub repo search") and search each category by task/pipeline tag and keywords, sorted by downloads, likes and recency. Also check ModelScope, Kaggle Models, GitHub topics and awesome-lists, Papers (arXiv), Ollama library, and vendor zoos where relevant.
- Use web search for "best <category> model", "<category> local", "<category> self-hosted", Reddit (r/LocalLLaMA, r/MachineLearning, r/computervision, r/selfhosted, r/homeassistant, domain subreddits), Hacker News.
- Aim for completeness: typically 8-25 entries per category where that many exist, including older ones still in wide use (mark superseded ones). Fewer is fine when a category is genuinely thin; say so in "gap".`

const SUMMARY = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    categories: { type: 'integer' },
    entries: { type: 'integer' },
    new_categories: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, family: { type: 'string' }, why: { type: 'string' } }, required: ['name', 'family'] } },
    notes: { type: 'string' },
  },
  required: ['file', 'categories', 'entries', 'new_categories'],
}

const researchPrompt = (c, isNew) => `You are a researcher for an open, public catalog of small specialist AI/ML models ("mlwiki").
Family: ${c.family}
Categories to research (${c.categories.length}):
${c.categories.map(x => '- ' + x).join('\n')}
${isNew ? '\nThese are NEW categories that the catalog does not cover yet. If one turns out to be a duplicate of a common existing category or to have nothing that fits the scope, keep it with an explanation in "gap".\n' : '\nThe catalog already lists these categories but the earlier research was shallow. Do fresh, deep research; do not rely on prior knowledge alone.\n'}
${RULES}
${FORMAT}

Write the result with the Write tool to ${OUT}/${c.slug}.json, then validate it with: python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(len(d['categories']), sum(len(c['entries']) for c in d['categories']))" ${OUT}/${c.slug}.json
Fix and rewrite until it validates. Do not write anywhere else. Return the summary (file path, counts, any new categories you noticed that belong in the catalog).`

const huntPrompt = (c) => `You are the second, independent researcher for an open catalog of small specialist AI/ML models ("mlwiki").
A first researcher wrote ${OUT}/${c.slug}.json covering family "${c.family}". Read it first.
Your job: find what they MISSED and fix what they got wrong.
- For every category, search from angles the first pass likely skipped: Hugging Face sorted by recent and by likes (not just downloads), ModelScope, Kaggle, GitHub awesome-lists and topic pages, arXiv 2025-2026, non-English communities, Reddit/HN threads asking "what do you use for X", vendor model zoos (OpenVINO, MediaPipe, Qualcomm AI Hub, NVIDIA NGC, Espressif), and classic/non-neural libraries.
- Add every missing qualifying entry, in the same format. Check doubtful entries against primary sources: remove anything closed/API-only or that cannot fit in 16 GB; correct wrong licences, sizes, dates, dead or invented links.
- Improve thin "people_say" and "state_of_play" text with what you actually read.
- Add any missing categories you discover to "new_categories" (do not research them here).
${RULES}
${FORMAT}

Rewrite ${OUT}/${c.slug}.json in place with the merged result (keep everything still valid from the first pass), validate it with: python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(len(d['categories']), sum(len(c['entries']) for c in d['categories']))" ${OUT}/${c.slug}.json
Return the summary; in "notes" say how many entries you added, removed and corrected.`

const chunks = args.chunks

phase('Research')
const results = await pipeline(
  chunks,
  c => agent(researchPrompt(c, false), { label: `research:${c.slug}`, phase: 'Research', schema: SUMMARY, model: 'sonnet', effort: 'high' }),
  (r, c) => agent(huntPrompt(c), { label: `hunt:${c.slug}`, phase: 'Hunt', schema: SUMMARY, model: 'sonnet', effort: 'medium' }).then(h => ({ chunk: c.slug, first: r, hunt: h })),
)
const done = results.filter(Boolean)
log(`${done.length}/${chunks.length} chunks researched and hunted`)

const proposed = done.flatMap(d => [...((d.first && d.first.new_categories) || []), ...((d.hunt && d.hunt.new_categories) || [])])
const existing = chunks.map(c => `${c.family}: ${c.categories.join(' | ')}`).join('\n')

phase('Gaps')
const GAPS = {
  type: 'object',
  properties: {
    chunks: { type: 'array', items: { type: 'object', properties: {
      slug: { type: 'string' }, family: { type: 'string' },
      categories: { type: 'array', items: { type: 'string' } }, why: { type: 'string' } }, required: ['slug', 'family', 'categories'] } },
    rejected: { type: 'array', items: { type: 'string' } },
  },
  required: ['chunks'],
}
const gaps = await agent(`You are the completeness critic for an open catalog of small specialist AI/ML models and classic ML methods that run in 16 GB or less ("mlwiki").
Existing categories, by family:
${existing}

Categories the researchers proposed as missing:
${proposed.map(p => `- ${p.name} [${p.family}] ${p.why || ''}`).join('\n') || '(none)'}

Find EVERY useful category of small model or classic method that is not yet covered. Check systematically against: the full Hugging Face task list, Papers-with-Code-style task taxonomies, scikit-learn / statsmodels / OpenCV / librosa / SciPy module lists, TinyML and edge-AI use-case lists, domain areas (agriculture, manufacturing/industrial inspection, retail, healthcare, accessibility, education, legal, finance, science, automotive, audio production, photography, gaming, security, networking, home automation, robotics, AR/VR, maps, languages and scripts), and awesome-lists. Use web search to check.
Dedupe the proposals against existing categories and each other; reject ones that are already covered under another name (list them in "rejected" with the existing name).
Group the accepted new categories into chunks of at most 10, each under one family (existing family name, or a new family name when nothing fits). Give each chunk a unique kebab-case slug starting with "new-". Do not cap yourself: list everything that is genuinely useful and distinct.`, { label: 'gap-hunt', phase: 'Gaps', schema: GAPS, effort: 'high' })

const newChunks = (gaps && gaps.chunks) || []
log(`gap hunt: ${newChunks.length} new chunks, ${newChunks.reduce((n, c) => n + c.categories.length, 0)} new categories; ${(gaps && gaps.rejected || []).length} proposals rejected as duplicates`)

phase('New')
const newResults = await pipeline(
  newChunks,
  c => agent(researchPrompt(c, true), { label: `new:${c.slug}`, phase: 'New', schema: SUMMARY, model: 'sonnet', effort: 'high' }),
)

return {
  existing: done.map(d => ({ chunk: d.chunk, entries: d.hunt ? d.hunt.entries : (d.first ? d.first.entries : 0), hunt_notes: d.hunt ? d.hunt.notes : 'hunt failed' })),
  failed: chunks.filter((c, i) => !results[i]).map(c => c.slug),
  new_chunks: newChunks.map((c, i) => ({ slug: c.slug, family: c.family, categories: c.categories, entries: newResults[i] ? newResults[i].entries : null })),
  rejected: (gaps && gaps.rejected) || [],
}
