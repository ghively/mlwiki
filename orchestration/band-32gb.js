export const meta = {
  name: 'mlwiki-band32',
  description: 'Research the 16-28 GB (32 GB class) band for each mlwiki family',
  phases: [{ title: 'Band', detail: 'one researcher per family, 16-28 GB models only', model: 'sonnet' }],
}

const FAMS = [
 ['Agents & safety','band32-agents-safety'],
 ['Documents & text','band32-documents-text'],
 ['Generation: image, 3D & animation','band32-generation-image-3d-animation'],
 ['Generation: video, music & sound','band32-generation-video-music-sound'],
 ['Geospatial & earth observation','band32-geospatial-earth-observation'],
 ['Long-tail domains','band32-long-tail-domains'],
 ['Mid-size single-job LLMs','band32-mid-size-single-job-llms'],
 ['Speech & audio','band32-speech-audio'],
 ['Time series, tabular & classic ML','band32-time-series-tabular-classic-ml'],
 ['Retrieval & embeddings','band32-retrieval-embeddings'],
 ['Robotics, games & simulation','band32-robotics-games-simulation'],
 ['Runtimes, tooling & serving','band32-runtimes-tooling-serving'],
 ['Science, bio & medical','band32-science-bio-medical'],
 ['Security & ops','band32-security-ops'],
 ['Vision','band32-vision'],
]
const OUT = args.out   // the repo's research/raw directory
const DATE = '2026-12-02'

const prompt = (fam, slug) => `You research for "mlwiki", a public open catalog of small specialist AI/ML models that run locally.
Your family: "${fam}".

THE TASK: an earlier pass only collected models needing 16 GB of memory or less. Find every useful open-weight model or method in this family whose practical footprint is MORE THAN 16 GB AND AT MOST 28 GB (fits a 32 GB unified-memory machine such as a 32 GB Apple Silicon Mac, or a 24 GB GPU). Typical cases: 20-35B LLMs/VLMs at Q4-Q6, 12-14B models at bf16/Q8, full-precision image/video diffusion models (e.g. 12-20B transformers), large audio/speech models, big domain models (medical, legal, finance, code, science), MoE models whose quantized weights land in 16-28 GB. Also include a model ALREADY listed only if its larger variant falls in this band (name the variant, e.g. "Qwen3-32B (Q4)").

STEP 1: read the category names for your family: python3 -c "import json;print('\\n'.join(json.load(open('${args.catalog}'))['${fam}']))"
Use those EXACT category names. Skip categories where nothing in the band exists (most small-model categories). Only add a new category name if an in-band model truly fits none.

HOW TO SEARCH (web search may be exhausted or rate limited; do not rely on it):
- Hugging Face Hub API with curl, no auth needed, e.g. curl -s "https://huggingface.co/api/models?search=32B&pipeline_tag=image-text-to-text&sort=downloads&limit=50" and "https://huggingface.co/api/models/<id>?blobs=true" or the /tree/main listing to read file sizes; GGUF repos (unsloth, bartowski, lmstudio-community) show Q4_K_M sizes, which is the footprint to use for LLMs (add ~1-2 GB for context). Also the Hugging Face MCP tools (ToolSearch "hugging face hub repo search").
- Ollama library pages (curl https://ollama.com/library/<name>/tags) list sizes.
- Try WebSearch/WebFetch for Reddit r/LocalLLaMA, r/StableDiffusion etc. for what people say; if they fail, move on and write "no thread read" in people_say.
- Go wide within the band: aim for completeness, but keep it in the band.

RULES: open weights / locally runnable only, no cloud/API models. NO benchmark numbers or scores. footprint_gb = smallest practical memory to run it well (a common quant counts), must be >16 and <=28. Never invent URLs: only ones you opened or saw.

WRITE the file ${OUT}/${slug}.json (UTF-8, valid JSON, verify with python3 -m json.tool) in this format:
{"chunk":"${slug}","family":"${fam}","researched":"${DATE}","categories":[{"name":"<exact category>","does":"","uses":[],"maturity":"","state_of_play":"<1-3 sentences on the 32 GB-class options in this category, or empty>","entries":[{"name":"<model + size/quant>","org":"","kind":"neural-model | classical-method | library | tool-app","params":"e.g. 27B","footprint_gb":19,"runs_on":["nvidia","apple","amd","cpu"],"licence":"","released":"YYYY-MM","status":"active | maintained | stale | superseded","does":"","good_at":"","weak_at":"","people_say":"","links":{"hf":"","repo":"","paper":"","home":""},"community_links":[]}],"watch":[],"gap":""}],"new_categories":[]}
Leave "does"/"uses"/"maturity" empty for existing categories (the build keeps the existing ones). Omit link keys you lack.

Return a short summary: file path, number of categories touched, number of entries, and whether web search worked.`

phase('Band')
const res = await parallel(FAMS.map(([f, s]) => () => agent(prompt(f, s), { label: s, phase: 'Band', model: 'sonnet' })))
return res
