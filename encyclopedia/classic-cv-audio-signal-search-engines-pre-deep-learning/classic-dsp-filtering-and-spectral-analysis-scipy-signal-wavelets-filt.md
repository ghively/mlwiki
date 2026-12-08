# Classic DSP filtering and spectral analysis (SciPy signal, wavelets, filter design)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Design and apply digital filters, compute spectra, spectrograms and wavelet transforms of one-dimensional signals such as sensor, vibration, audio and biomedical data.

**Uses:** Removing noise or drift from sensor data; Spectral analysis of vibration, EEG, radio and audio; Time-frequency analysis with wavelets; Embedded filtering and FFTs on microcontrollers; Software-defined radio signal chains

## State of play

SciPy's scipy.signal is the default toolbox in Python (filter design, filtering, Welch spectra, spectrograms, short-time FFT, peak finding). In SciPy 1.15 its old wavelet functions were removed and users are told to use PyWavelets instead. FFTW is still the reference FFT library, with pyFFTW wrapping it. For embedded work CMSIS-DSP covers Arm Cortex-M and Cortex-A, for radio there is liquid-dsp and GNU Radio, and Julia users have DSP.jl. Specialised tools like ssqueezepy (synchrosqueezed transforms, optional GPU) and PyEMD (empirical mode decomposition) cover niches. Nothing neural is required; the open issues are mostly edge cases and numerics.

## What's still missing

Audio-specific analysis (librosa, Essentia and similar) is intentionally not covered here and belongs in an audio category. No Reddit threads were read in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CMSIS-DSP](#cmsis-dsp) | library | 1 MB | ≤16 GB | mcu, cpu, phone | Apache-2.0 | active |
| [DSP.jl](#dspjl) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [FFTW](#fftw) | library | 0.1 GB | ≤16 GB | cpu, apple, phone | GPL-2.0 (commercial licence available from MIT) | maintained |
| [GNU Radio](#gnu-radio) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [KFR](#kfr) | library | 50 MB | ≤16 GB | cpu, phone, browser, apple | GPL-2.0-or-later or commercial (dual) | active |
| [liquid-dsp](#liquid-dsp) | library | 50 MB | ≤16 GB | cpu, mcu | MIT | active |
| [PyEMD](#pyemd) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 (see LICENSE.md) | active |
| [pyFFTW](#pyfftw) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause (wraps GPL FFTW) | active |
| [PyWavelets](#pywavelets) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [SciPy signal (scipy.signal)](#scipy-signal-scipysignal) | library | 0.2 GB | ≤16 GB | cpu, apple | BSD-3-Clause | active |
| [ssqueezepy](#ssqueezepy) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [FilterPy](#filterpy) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### CMSIS-DSP

**library** · by Arm · needs about 1 MB of memory (estimate) · runs on mcu, cpu, phone · licence: Apache-2.0 · released unknown · active

- **What it does:** Optimised DSP kernels for Arm Cortex-M (Helium) and Cortex-A (Neon): filters, FFT, MFCC, DCT, statistics and some classical ML, in float and fixed-point formats, plus a NumPy-compatible Python wrapper (cmsisdsp).
- **Good at:** Filters and FFTs on microcontrollers with tiny memory.
- **Weak at:** Neon support is manual; the C++ DSP++ API is not supported with Neon yet.
- **What people say:** Embedded developers use its fixed-point Q31 functions on Cortex-M for real-time DSP and report them faster than float, and a Rust wrapper of it is said to work well. Complaints include the cmsisdsp Python wrapper failing to build from pip on newer Python and GCC volatile handling slowing the FFT.
- **Links:** [Repo](https://github.com/ARM-software/CMSIS-DSP)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28901156) · [2](https://news.ycombinator.com/item?id=45786530) · [3](https://github.com/ARM-software/CMSIS-DSP/issues/308) · [4](https://news.ycombinator.com/item?id=41762613)
- **Popularity:** 1,144 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38200277)

### DSP.jl

**library** · by JuliaDSP · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Julia package for periodograms, filter design and filtering, convolution, linear predictive coding and window functions.
- **Good at:** Fast DSP in Julia.
- **Weak at:** Smaller ecosystem than Python.
- **What people say:** Contributors describe its overlap-save convolution as substantially faster than ImageFiltering.jl for large inputs, and its pure Julia Remez filter design as faster than C on a few long filters. Frequency estimators and a multitaper spectrogram have been added.
- **Links:** [Repo](https://github.com/JuliaDSP/DSP.jl)
- **Discussion:** [1](https://github.com/JuliaDSP/DSP.jl/pull/286) · [2](https://github.com/JuliaDSP/DSP.jl/pull/210)
- **Popularity:** 425 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DSP.jl provides a number of common digital signal processing routines in Julia.” [source](https://github.com/JuliaDSP/DSP.jl)

### FFTW

**library** · by MIT (Frigo and Johnson) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, phone · licence: GPL-2.0 (commercial licence available from MIT) · released 1997 · maintained

- **What it does:** The reference C library for fast Fourier transforms of any size, which many numeric stacks call. The GitHub repository is the code generator and warns users to download release tarballs from fftw.org instead.
- **Good at:** Fast, tuned FFTs on CPU.
- **Weak at:** GPL licence is a problem for closed products.
- **What people say:** FFTW is treated as the reference C FFT, though one person argues FFTS can beat it on many sizes without runtime planning calibration. Audio plugin developers have asked for a thread-safe planner, since plugins loaded into a host need one.
- **Links:** [Repo](https://github.com/FFTW/fftw3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9985251) · [2](https://github.com/FFTW/fftw3/issues/16)
- **Popularity:** 3,120 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9985009) · [2](https://news.ycombinator.com/item?id=9480285)

### GNU Radio

**tool-app** · by GNU Radio project · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · active

- **What it does:** Free signal-processing runtime and graphical block editor, mostly used with software-defined radio hardware. GNU Radio 4.0 is under development in a separate repository.
- **Good at:** Building radio and signal flowgraphs without writing everything from scratch.
- **Weak at:** A big dependency stack; 4.0 is not yet the main line.
- **What people say:** Hobbyists use it for software-defined radio flowgraphs and for things like TCP/IP over ultrasound, and it is the usual first step for DIY radio work. Installing it from distro packages has been difficult for some, so PyBombs was used instead.
- **Links:** [Repo](https://github.com/gnuradio/gnuradio)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9445727) · [2](https://news.ycombinator.com/item?id=9593850) · [3](https://news.ycombinator.com/item?id=9562315)
- **Popularity:** 6,397 GitHub stars · licence on record: GPL-3.0

### KFR

**library** · by community (KFR / Dan Cazarin) · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple · licence: GPL-2.0-or-later or commercial (dual) · released unknown · active

- **What it does:** SIMD-optimised C++ DSP library: FFT of any size, DCT, convolution, resampling, IIR/FIR/biquad filter design and audio file I/O on x86, Arm and RISC-V, including WebAssembly. Current line is KFR 7 (C++20).
- **Good at:** Fast C++ filters and FFTs across many platforms.
- **Weak at:** GPL or paid licence for closed products.
- **What people say:** A pull request fixed DFT compilation with GCC 6 and 7, which suggests compiler portability has been a practical problem for this library.
- **Links:** [Repo](https://github.com/kfrlib/kfr)
- **Discussion:** [1](https://github.com/kfrlib/kfr/pull/46)
- **Popularity:** 1,940 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KFR is a C++ library for digital signal processing, with SIMD-optimized FFTs, FIR and IIR filters, convolution, and sample-rate conversion.” [source](https://github.com/kfrlib/kfr)

### liquid-dsp

**library** · by community (Joseph Gaeddert) · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: MIT · released unknown · active

- **What it does:** C library of DSP building blocks for software-defined radio on embedded hardware: filters, oscillators, modems, synchronisers, FFTs, forward error correction and framing. Depends only on the C standard and math libraries.
- **Good at:** Radio signal chains with a small footprint.
- **Weak at:** Optional FFTW use brings GPL terms.
- **What people say:** Some people build software-defined radio prototypes in plain C with it instead of GNU Radio, because it compiles and runs without version churn. Others praise its modular, lightweight code and want to port it to STM32 microcontrollers.
- **Links:** [Repo](https://github.com/jgaeddert/liquid-dsp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29946841) · [2](https://github.com/jgaeddert/liquid-dsp/issues/277) · [3](https://news.ycombinator.com/item?id=17086580)
- **Popularity:** 2,347 GitHub stars · licence on record: MIT

### PyEMD

**library** · by community (Dawid Laszuk) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (see LICENSE.md) · released unknown · active

- **What it does:** Empirical mode decomposition and variants (EEMD, CEEMDAN) that split a signal into intrinsic oscillation modes. Experimental JIT and 2D (image) modes are marked questionable in the README.
- **Good at:** Adaptive decomposition of non-stationary signals without choosing a basis.
- **Weak at:** 2D decomposition output is not guaranteed to be meaningful, per the author.
- **Research note (no link, unverified):** Recent releases (v1.8, v1.9 in 2025-11) improved speed and moved the build to uv and nox.
- **Links:** [Repo](https://github.com/laszukdawid/PyEMD)
- **Popularity:** 987 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/laszukdawid/PyEMD/issues/54) · [2](https://github.com/laszukdawid/PyEMD/issues/85) · [3](https://github.com/laszukdawid/PyEMD/pull/105) · [4](https://github.com/laszukdawid/PyEMD/pull/73)

### pyFFTW

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (wraps GPL FFTW) · released unknown · active

- **What it does:** Python wrapper around FFTW 3 that implements the NumPy and SciPy fft interfaces, with multithreading. Wheels cover CPython 3.12 to 3.15 on Windows, macOS and Linux.
- **Good at:** Faster repeated FFTs than NumPy for big arrays.
- **Weak at:** Inherits FFTW's GPL terms when linked.
- **What people say:** Users say it is much faster than NumPy's single-threaded FFTPACK port, with multithreading. Maintainers have said they have little time for upkeep, and Windows and newer Python wheels and build-system fixes have been recurring work.
- **Links:** [Repo](https://github.com/pyFFTW/pyFFTW)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37762899) · [2](https://news.ycombinator.com/item?id=39788054) · [3](https://github.com/pyFFTW/pyFFTW/pull/323)
- **Popularity:** 423 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38702920)

### PyWavelets

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Wavelet transforms in Python: 1D, 2D and nD discrete wavelet transforms, stationary and packet transforms, a 1D continuous wavelet transform and over 100 built-in wavelet filters.
- **Good at:** Denoising, multi-resolution analysis and compression with a wide wavelet choice.
- **Weak at:** Continuous wavelet users often ask how to interpret scales and power.
- **What people say:** Open issues (about 76) include precision of stored symlet and biorthogonal coefficients, a threshold_firm NaN bug, many CWT interpretation questions and a request for a Rust/SIMD backend.
- **Links:** [Repo](https://github.com/PyWavelets/pywt)
- **Discussion:** [1](https://github.com/PyWavelets/pywt/issues)
- **Popularity:** 2,417 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PyWavelets is a free Open Source library for wavelet transforms in Python.” [source](https://github.com/PyWavelets/pywt)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46256464) · [2](https://news.ycombinator.com/item?id=33595362)

### SciPy signal (scipy.signal)

**library** · by SciPy community · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: BSD-3-Clause · released 2001 · active

- **What it does:** Convolution, FIR and IIR filter design (Butterworth, Chebyshev, elliptic, Bessel), filtering (lfilter, sosfilt, filtfilt), Savitzky-Golay, resampling, spectral estimates (Welch, periodogram, spectrogram, ShortTimeFFT), chirp z-transform, Hilbert transform and peak finding.
- **Good at:** Nearly everything classical in 1D filtering and spectra.
- **Weak at:** No wavelet functions since SciPy 1.15 (use PyWavelets); some edge-case bugs.
- **What people say:** The signal issue label (about 700 issues) shows edge cases in filtfilt with gust, decimate, tf2sos and ShortTimeFFT padding, plus doc gaps for Savitzky-Golay window choice.
- **Links:** [Repo](https://github.com/scipy/scipy) · [Home](https://docs.scipy.org/doc/scipy/reference/signal.html)
- **Discussion:** [1](https://github.com/scipy/scipy/issues?q=is%3Aissue+label%3Ascipy.signal) · [2](https://docs.scipy.org/doc/scipy/release/1.15.0-notes.html)
- **Popularity:** 15,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9047225) · [2](https://news.ycombinator.com/item?id=42176377) · [3](https://news.ycombinator.com/item?id=6685369)

### ssqueezepy

**library** · by community (OverLordGoldDragon) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · maintained

- **What it does:** Continuous wavelet transform, STFT and their synchrosqueezed versions (forward and inverse), generalised Morse wavelets and ridge extraction, with optional GPU via CuPy or PyTorch.
- **Good at:** Sharper time-frequency pictures than plain spectrograms.
- **Weak at:** Informal support; the author says they may or may not respond to questions.
- **Research note (no link, unverified):** About 800 stars; no forum thread read.
- **Links:** [Repo](https://github.com/OverLordGoldDragon/ssqueezepy)
- **Popularity:** 811 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/OverLordGoldDragon/ssqueezepy/issues/78) · [2](https://github.com/OverLordGoldDragon/ssqueezepy/issues/6)

### FilterPy

**library** · by community (Roger Labbe) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015 · stale

- **What it does:** Python library for Kalman filters (including extended and unscented), particle filters, g-h filters, H-infinity and smoothers; companion code to the book Kalman and Bayesian Filters in Python.
- **Good at:** Learning and prototyping recursive estimation.
- **Weak at:** Single-maintainer project with signs of age (README discusses Python 2.7).
- **Research note (no link, unverified):** About 3.9k stars and 38 open issues; README itself says the author is the only developer.
- **Links:** [Repo](https://github.com/rlabbe/filterpy)
- **Popularity:** 3,908 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/rlabbe/filterpy/issues/172) · [2](https://github.com/rlabbe/filterpy/issues/154) · [3](https://github.com/rlabbe/filterpy/issues/42)

## Where to watch

- scipy release notes
- github.com/PyWavelets/pywt
- ARM-software/CMSIS-DSP
- r/DSP
- r/embedded
- r/RTLSDR
