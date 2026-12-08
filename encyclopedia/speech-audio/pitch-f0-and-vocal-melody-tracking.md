# Pitch (F0) and vocal melody tracking

*Family: [Speech & audio](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Estimates the fundamental frequency (the sung or played pitch) of audio frame by frame, either for a single voice or for the lead melody inside a full mix.

**Uses:** Tuners and singing-practice or karaoke scoring; Pitch input for voice conversion (RVC-style) and singing synthesis; Turning a hummed or sung line into notes; Melody extraction for music analysis

## State of play

Classical signal-processing trackers (YIN, pYIN, WORLD Harvest, Praat) are still the default when only one note sounds at a time, and they cost almost nothing. Neural trackers took over for noisy or polyphonic input: CREPE (2018) set the template, and newer small models (RMVPE for a vocal inside a full mix, FCPE and SwiftF0 for speed, PESTO and PENN for real time) all fit comfortably on a CPU. The voice-conversion community drives much of the activity, so RMVPE and FCPE checkpoints are mostly distributed inside RVC-style projects rather than as clean standalone packages. Open problems are octave errors on breathy or noisy voices, and a lack of clearly licensed standalone weights for the best vocal-in-mix tracker.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CREPE LiteRT build](#crepe-litert-build) | neural-model | 0.1 GB | ≤16 GB | phone, cpu, npu | see model card | active |
| [Essentia PredominantPitchMelodia](#essentia-predominantpitchmelodia) | classical-method | 0.1 GB | ≤16 GB | cpu, browser | AGPL-3.0 (proprietary licence available from the maker) | active |
| [PENN (FCNF0++)](#penn-fcnf0) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [PESTO](#pesto) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | LGPL-3.0 | maintained |
| [Praat via Parselmouth](#praat-via-parselmouth) | library | 50 MB | ≤16 GB | cpu | GPL-3.0 | active |
| [pYIN and YIN (librosa, Vamp plugin)](#pyin-and-yin-librosa-vamp-plugin) | classical-method | 50 MB | ≤16 GB | cpu, phone | ISC (librosa); GPL-2.0 (c4dm pyin Vamp plugin) | maintained |
| [RMVPE](#rmvpe) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (reference PyTorch repo) | maintained |
| [SwiftF0](#swiftf0) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | MIT | active |
| [torchcrepe](#torchcrepe) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [TorchFCPE (FCPE)](#torchfcpe-fcpe) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT (repo); one Hugging Face mirror lists CC-BY-NC-SA-4.0, check the weights you use | maintained |
| [WORLD (Harvest and DIO) and pyworld](#world-harvest-and-dio-and-pyworld) | classical-method | 50 MB | ≤16 GB | cpu | pyworld: MIT; WORLD C++ core: modified BSD (listed as non-standard by GitHub) | maintained |
| [aubio (pitch and onset)](#aubio-pitch-and-onset) | library | 20 MB | ≤16 GB | cpu, phone, mcu | GPL-3.0 | stale |
| [CREPE](#crepe) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |

## Entries

### CREPE LiteRT build

**neural-model** · by litert-community · n/a (CREPE variant) params · needs about 0.1 GB of memory (estimate) · runs on phone, cpu, npu · licence: see model card · released 2026 · active

- **What it does:** CREPE converted to the LiteRT (TensorFlow Lite successor) format for on-device pitch tracking on phones.
- **Good at:** Mobile and embedded deployment without a Python runtime.
- **Weak at:** Small download base; little documentation beyond the model card; inherits CREPE limits.
- **Research note (no link, unverified):** No community discussion found; it appears as a conversion in the litert-community hub.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/CREPE-pitch-LiteRT)
- **Popularity:** 1 Hugging Face likes · 111 recent downloads · licence on record: mit

### Essentia PredominantPitchMelodia

**classical-method** · by Music Technology Group, UPF · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: AGPL-3.0 (proprietary licence available from the maker) · released 2013 · active

- **What it does:** Salience-based melody extraction that picks the main pitch contour out of polyphonic music with signal processing only.
- **Good at:** Lead-melody contour from a mix without any trained weights.
- **Weak at:** Hand-tuned, so results vary by genre; AGPL.
- **What people say:** Its salience-based melody contour is covered by regression tests that compare PitchSalienceFunctionPeaks against PredominantPitchMelodia reference output. A user trying to build Essentia with native Windows Visual Studio tools asked for help with the algorithm registration file.
- **Links:** [Repo](https://github.com/MTG/essentia) · [Home](https://essentia.upf.edu/)
- **Discussion:** [1](https://github.com/MTG/essentia/pull/1142) · [2](https://github.com/MTG/essentia/issues/330)
- **Popularity:** 3,827 GitHub stars · licence on record: AGPL-3.0

### PENN (FCNF0++)

**neural-model** · by Interactive Audio Lab, Northwestern · n/a (fully convolutional) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Pitch Estimating Neural Networks toolkit with a fast Viterbi decoder and the FCNF0++ pretrained model, aimed at accurate, fast offline pitch for speech and singing.
- **Good at:** Fast decoding and training code available in one repo.
- **Weak at:** Trained on speech and synthetic stem data, so it is less proven on full music mixes.
- **What people say:** One user found that frames marked unvoiced still returned non-zero F0, and that the interp_unvoiced_at setting did not switch the interpolation off. Others want to load the model once and then predict, and a missing torchutil dependency had to be added. A RuntimeError during inference has also been reported.
- **Links:** [Repo](https://github.com/interactiveaudiolab/penn)
- **Discussion:** [1](https://github.com/interactiveaudiolab/penn/issues/21) · [2](https://github.com/interactiveaudiolab/penn/pull/10) · [3](https://github.com/interactiveaudiolab/penn/issues/3)
- **Popularity:** 280 GitHub stars · licence on record: MIT

### PESTO

**neural-model** · by Sony CSL Paris · about 0.13M (per the paper) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: LGPL-3.0 · released 2023 · maintained

- **What it does:** Self-supervised, transposition-equivariant pitch estimator with a very small model that can run in real time in PyTorch.
- **Good at:** Real-time use with tiny model size; trained without labelled pitch data.
- **Weak at:** Python API returns MIDI-scale values by default, which trips new users; less robust than supervised trackers on some data.
- **What people say:** A user thought it underestimated F0 on NSynth; the maintainer showed the Python API returns MIDI numbers by default while the CLI converts to Hz, and promised clearer docs.
- **Links:** [Repo](https://github.com/SonyCSLParis/pesto)
- **Discussion:** [1](https://github.com/SonyCSLParis/pesto/issues/13)
- **Popularity:** 307 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/SonyCSLParis/pesto/issues/14)

### Praat via Parselmouth

**library** · by Yannick Jadoul (Python wrapper of Paul Boersma and David Weenink's Praat) · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017 · active

- **What it does:** Python access to Praat's autocorrelation and cross-correlation pitch tracker plus formant, intensity and voice-quality measurements.
- **Good at:** The accepted reference tool in phonetics; well understood behaviour and settings.
- **Weak at:** Not meant for polyphonic music; GPL-3.0.
- **What people say:** Users report install trouble: an older Python on Linux under Anaconda, a Windows DLL load error, and failed builds on Windows 11 with Visual Studio 2022. One user found praat.call hangs after many iterations when called from multiprocessing workers, and an arm64 wheel build was submitted.
- **Links:** [Repo](https://github.com/YannickJadoul/Parselmouth)
- **Discussion:** [1](https://github.com/YannickJadoul/Parselmouth/issues/10) · [2](https://github.com/YannickJadoul/Parselmouth/issues/72) · [3](https://github.com/YannickJadoul/Parselmouth/issues/18) · [4](https://github.com/YannickJadoul/Parselmouth/issues/68) · [5](https://github.com/YannickJadoul/Parselmouth/pull/143)
- **Popularity:** 1,301 GitHub stars · licence on record: GPL-3.0

### pYIN and YIN (librosa, Vamp plugin)

**classical-method** · by librosa team; Queen Mary c4dm · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: ISC (librosa); GPL-2.0 (c4dm pyin Vamp plugin) · released 2014 · maintained

- **What it does:** Probabilistic YIN: autocorrelation-style pitch tracking with a hidden Markov smoothing step and a voiced/unvoiced decision, no neural network.
- **Good at:** No model to download; smooth tracks on clean solo voice; ships inside librosa.
- **Weak at:** Struggles with noise and accompaniment; slow in pure Python for long files.
- **What people say:** librosa's YIN and pYIN arrived in a long pull request discussion; the method is the standard baseline when people ask for a model-free pitch tracker.
- **Links:** [Repo](https://github.com/librosa/librosa) · [Home](https://github.com/c4dm/pyin)
- **Discussion:** [1](https://github.com/librosa/librosa/pull/1063)
- **Popularity:** 9,369 GitHub stars · licence on record: ISC
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38702649)

### RMVPE

**neural-model** · by Haojie Wei et al. · n/a (U-Net plus recurrent layers) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (reference PyTorch repo) · released 2023 · maintained

- **What it does:** Robust model for vocal pitch estimation in polyphonic music: it finds the singing line directly inside a full mix with accompaniment, without a separation step first.
- **Good at:** Singing pitch from noisy or full-mix audio; the standard pitch extractor inside RVC-style voice conversion.
- **Weak at:** Vocal focus only; the reference repo is quiet (last push 2024-01) and the weights are mostly obtained through RVC or third-party mirrors.
- **What people say:** The default config reproduces the paper's MIR-1K results, but it does not match other annotation sets such as MDB-stem-synth, where the hop size differs. The repository has been criticised for lacking a licence, which blocks downstream work.
- **Links:** [Hugging Face](https://huggingface.co/vokra/rmvpe) · [Repo](https://github.com/Dream-High/RMVPE) · [Paper](https://arxiv.org/abs/2306.15412)
- **Discussion:** [1](https://github.com/Dream-High/RMVPE/issues/6) · [2](https://github.com/Dream-High/RMVPE/issues/4)
- **Popularity:** 337 GitHub stars · 5 recent downloads · licence on record: mit

### SwiftF0

**neural-model** · by Lars Nieradzik (community) · 14k params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2025 · active

- **What it does:** A tiny convolutional monophonic pitch detector (about 14 thousand parameters) that runs far faster than real time on one CPU core and returns a confidence per frame.
- **Good at:** Extremely small and fast; ONNX packaging; streaming mode; bundled pip package.
- **Weak at:** Monophonic, 16 kHz input and a 47 to 2094 Hz range; training code was requested by users and not yet public in the issues seen.
- **What people say:** Issues show users asking for newer ONNX opsets and for training code, and a person already ported it to other runtimes (several ONNX re-uploads on the Hub).
- **Links:** [Hugging Face](https://huggingface.co/FredrikKarlssonSpeech/swift-f0-onnx) · [Repo](https://github.com/lars76/swift-f0)
- **Discussion:** [1](https://github.com/lars76/swift-f0/issues/4)
- **Popularity:** 205 GitHub stars · licence on record: mit
- **Discussions that name it:** [1](https://github.com/lars76/swift-f0/issues/3)

### torchcrepe

**library** · by Max Morrison (community) · 22M (full) / 0.5M (tiny) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020 · maintained

- **What it does:** PyTorch port of CREPE with batched GPU inference and Viterbi or weighted-argmax decoding, used widely in voice-conversion and singing pipelines.
- **Good at:** Easy PyTorch use; faster than the TensorFlow original; configurable decoding and periodicity output.
- **Weak at:** Still the same CREPE model, so monophonic only and sensitive to post-processing choices.
- **What people say:** A long issue thread debates whether the decoding step biases pitch estimates and how to smooth quantisation error, with the maintainer proposing localised linear smoothing instead of dithering.
- **Links:** [Repo](https://github.com/maxrmorrison/torchcrepe)
- **Discussion:** [1](https://github.com/maxrmorrison/torchcrepe/issues/18)
- **Popularity:** 526 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38698005) · [2](https://github.com/maxrmorrison/torchcrepe/issues/34) · [3](https://github.com/maxrmorrison/torchcrepe/issues/21)

### TorchFCPE (FCPE)

**neural-model** · by CNChTu (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (repo); one Hugging Face mirror lists CC-BY-NC-SA-4.0, check the weights you use · released 2023 · maintained

- **What it does:** Fast Context-based Pitch Estimation: a fast neural F0 estimator with a built-in non-neural MIDI quantiser, popular as a lighter alternative to RMVPE in voice conversion.
- **Good at:** Speed on CPU and GPU; ONNX conversions exist on the Hub.
- **Weak at:** Maintainer says updates will be infrequent; licence on the weights is inconsistent across mirrors.
- **What people say:** Users ask for ONNX export and streaming F0 support. One user hit a crash when torchfcpe was imported before fairseq, because fairseq's torchaudio failed. Another reported an error from torchfcpe.mel_extractor.MelModule and asked whether it affects the extracted MIDI.
- **Links:** [Hugging Face](https://huggingface.co/gzivdo/fcpe-onnx) · [Repo](https://github.com/CNChTu/FCPE) · [Paper](https://arxiv.org/abs/2509.15140)
- **Discussion:** [1](https://github.com/CNChTu/FCPE/issues/9) · [2](https://github.com/CNChTu/FCPE/issues/4) · [3](https://github.com/CNChTu/FCPE/issues/15) · [4](https://github.com/CNChTu/FCPE/issues/19)
- **Popularity:** 216 GitHub stars · 1 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/CNChTu/FCPE/issues/5)

### WORLD (Harvest and DIO) and pyworld

**classical-method** · by Masanori Morise; Jeremy Hsu (Python wrapper) · needs about 50 MB of memory (estimate) · runs on cpu · licence: pyworld: MIT; WORLD C++ core: modified BSD (listed as non-standard by GitHub) · released 2015 · maintained

- **What it does:** Speech analysis and synthesis vocoder whose Harvest and DIO algorithms give high-quality F0 contours for clean speech and singing without any learned model.
- **Good at:** Accurate on clean voice; also yields spectral envelope and aperiodicity for resynthesis.
- **Weak at:** Poor on noise and music backing; Harvest is slow.
- **What people say:** A GitHub user reported that pip could not build pyworld on Python 3.10.6 inside an Ubuntu 22.04 CUDA Docker image, and that upgrading to 3.10.8 with pyenv did not help.
- **Links:** [Repo](https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder) · [Home](https://github.com/mmorise/World)
- **Discussion:** [1](https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder/issues/87)
- **Popularity:** 796 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder/issues/1)

### aubio (pitch and onset)

**library** · by Paul Brossier (community) · needs about 20 MB of memory (estimate) · runs on cpu, phone, mcu · licence: GPL-3.0 · released 2003 · stale

- **What it does:** C library with Python bindings for pitch (YIN, YIN-FFT and others), onset, tempo and beat detection, designed for real-time and embedded use.
- **Good at:** Tiny, real-time, runs on microcontrollers and phones; many bindings.
- **Weak at:** GPL-3.0; building on Windows and iOS is a long-running pain point; last push 2026-04 but development is slow.
- **What people say:** Its most-discussed issues are build and platform problems (Visual Studio, Swift iOS integration, PyPy) rather than accuracy.
- **Links:** [Repo](https://github.com/aubio/aubio)
- **Discussion:** [1](https://github.com/aubio/aubio/issues/114)
- **Popularity:** 3,793 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8446459) · [2](https://news.ycombinator.com/item?id=45111591) · [3](https://news.ycombinator.com/item?id=29463572) · [4](https://github.com/aubio/aubio/issues/34) · [5](https://github.com/aubio/aubio/issues/102)

### CREPE

**neural-model** · by NYU MARL · 22M (full) down to 0.5M (tiny) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2018 · stale

- **What it does:** Convolutional network that estimates pitch from raw waveform for single voices and instruments, with five model sizes. It is the reference neural pitch tracker most other tools are compared against.
- **Good at:** Clean, smooth pitch curves on solo voice or instrument recordings; model sizes from tiny to full.
- **Weak at:** Monophonic only; slow in its original TensorFlow form; repo has had no push since 2024-08.
- **What people say:** The torchcrepe maintainer and a contributor discussed decoding tweaks at length because the raw output is quantised in pitch bins and needs smoothing for singing. Many people now use the PyTorch port or newer lighter trackers instead of the original package.
- **Links:** [Repo](https://github.com/marl/crepe)
- **Discussion:** [1](https://github.com/maxrmorrison/torchcrepe/issues/18)
- **Popularity:** 1,428 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “CREPE is a monophonic pitch tracker based on a deep convolutional neural network operating directly on the time-domain waveform input.” [source](https://github.com/marl/crepe)

## Where to watch

- github.com/marl
- SonyCSLParis (PESTO)
- RVC and Applio voice-conversion projects (they carry RMVPE and FCPE)
- lars76/pitch-benchmark
- ISMIR proceedings
