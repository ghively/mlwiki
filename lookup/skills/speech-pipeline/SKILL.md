---
name: speech-pipeline
description: Build a speech pipeline that runs on the asker's own hardware, covering voice activity detection, speech-to-text, speaker diarization, speech or text translation, text-to-speech and the latency budget for real-time use. Use when someone asks how to transcribe meetings, caption video, build a voice assistant or phone agent, translate spoken language, or make a speech system respond fast enough for conversation.
license: CC-BY-4.0
---

# Build a speech pipeline

The goal is a chain of speech stages that each do one job, with a check after each stage and a measured latency
budget for the whole chain. Speech systems fail at the joins: a segment cut in the wrong place, a speaker label that
moves between sentences, a reply that starts too late or talks over the user. Design the chain and its timing
together, then measure both on recordings from the real setting. For one speech model on its own, use
[[skill:choose-local-model]]; for a voice agent that calls tools, also read [[skill:build-agent]].

## 1. Pin down the job and the timing

Get these before choosing any part:

- **Mode.** Batch (a file in, a transcript out, latency measured in minutes), live captions (seconds), or a
  conversation (first audible reply within about a second of the user stopping).
- **Input.** Sample rate and channel count, microphone or telephone or room audio, background noise, how many speakers
  overlap, and the languages and accents expected. For accents or dialects outside the common languages, see
  [[category:Low-resource and dialect speech recognition]].
- **Output.** Plain text, timed subtitles, a transcript with speaker labels, translated text, or translated speech.
- **Constraints.** Memory on the target machine, whether any stage may run in a browser or on a phone, and whether
  audio may leave the machine. A phone or microcontroller target needs the small models in
  [[category:Tiny speech recognition (CPU/phone)]]. The catalog models here all run locally, but a hosted voice service may still be
  requested, and that changes the privacy review.

Ask for 10 to 20 real recordings that include the hard cases: noise, overlap, accents, short replies and the
languages that will be used. Synthetic clips flatter every stage.

## 2. Map the job to stages

Write the chain as a list. A typical conversational chain is:

1. Capture and resampling to the rate the recogniser expects.
2. Optional noise reduction or voice isolation, only when recordings show that noise is the cause of errors.
3. Voice activity detection (VAD) that cuts audio into speech segments and reports the end of speech.
4. Speech-to-text, streaming for live use or offline for batch.
5. Speaker diarization, when the transcript must say who spoke.
6. Translation: speech-to-speech translation, or text translation after the transcript.
7. A language model step, if the reply needs reasoning or tools.
8. Text-to-speech, streamed in clauses.
9. Playback with barge-in: stopping output when the user speaks.

Use `category_map()` once and read the speech headings; the same stage can sit under unexpected names. The categories
that cover most stages are:

- VAD and endpointing: [[category:Voice activity detection]]
- Live recognition: [[category:Streaming speech-to-text]]
- Batch recognition: [[category:Speech-to-text (offline transcription)]]
- Who spoke when: [[category:Speaker diarization (who spoke when)]]
- Speech-to-speech and speech translation: [[category:Speech translation, speech-to-text and speech-to-speech]]
- Text translation after transcription: [[category:Machine translation]]
- Speech output: [[category:Text-to-speech]]
- Cleaning noisy input: [[category:Speech enhancement, isolation and echo cancellation]]
- Orchestration and transport: [[category:Voice agent frameworks and pipeline orchestration]]
- Serving behind one interface: [[category:Local speech servers and OpenAI-compatible audio APIs (Speaches, Wyoming, Kokoro-FastAPI, whisper.cpp server)]]
- Captions and subtitles: [[category:Subtitle generation]] and [[category:Subtitle translation and matching]].
- Command-style assistants that map speech to fixed actions: [[category:Rule and template intent engines for voice and command control (HassIL, Rhino grammars)]]
  and [[category:Intent classification (voice assistants)]].

## 3. Choose parts for each stage

1. For each stage, run `find_models(` with the stage in plain words, such as "detect when someone is speaking in a
   noisy room" or "turn a spoken question into text as it is being said".
2. `category_entries(` for the chosen categories, then shortlist two candidates per stage.
3. `related_models(` for the serious ones, to find smaller or streaming relatives.
4. `fit_stack(` with one job per stage and the machine's memory. Speech stages run together in a live pipeline, so
   their memory adds up; a batch pipeline can run them one after another.
5. `check_licences(` across the whole chain. A single non-commercial part makes the whole product non-commercial, and
   several speech models in the catalog are non-commercial, for example some translation and diarization weights.

Examples from the catalog, to be checked on the official page before use:

- [[entry:Silero VAD]] is a VAD listed with a footprint of 0.05 GB and an MIT licence. Its catalog licence note says
  the README badge conflicts with that, so read the licence file in the repository before shipping.
- [[entry:Whisper large-v3-turbo]] is listed under offline transcription with an MIT licence and a footprint of 2.5 GB.
  Treat it as a batch recogniser unless the official page says otherwise, and pair it with a VAD that cuts segments
  first.
- [[entry:Kokoro-82M]] is a text-to-speech model listed under Apache-2.0 with a footprint of 0.5 GB. Check its
  languages and voices on the official page against the job.
- [[entry:Pipecat]] is listed as a voice agent framework under BSD-2-Clause. Consider a framework when the turn timing
  and interruption logic is more work than the models themselves.

A single audio model can replace stages 4 to 8 of the chain. Compare it with the chain on the same recordings before
choosing it. Candidates are in [[category:Small audio LLMs and speech-to-speech]].

## 4. Assemble the chain with timing

1. VAD marks speech start and end. Pass only speech to recognition, with a short pre-roll so the first phonemes are
   not lost.
2. Streaming recognition emits partial text. Treat partials as provisional: only final results go to a language model
   or a translator.
3. Endpointing decides the user has finished. A fixed silence window is simple but cuts off speakers who pause; a
   semantic end-of-turn check reads the transcript. Compare both on the recordings.
4. Diarization runs on the full segment or on the stored audio, not on partials, because speaker labels change as
   more audio arrives. Keep the speaker identity and the timestamps together in the record.
5. Translation takes final text or final segments. For speech-to-speech translation, check how the output handles
   names, numbers and overlapping speech.
6. Text-to-speech starts at the first clause boundary, not at the end of the reply.
7. Barge-in cancels the pending model call and any tool call, stops playback, and removes the unplayed part of the
   reply from the history. See [[guide:building-and-orchestrating-agents.md#turn-taking-and-barge-in]].

Write the latency budget per stage before the first test: endpointing, final transcript, first token of any language
model, first audio of speech output, and transport and playback buffers. The guide's
[[guide:building-and-orchestrating-agents.md#latency-budget-per-stage]] section lists published starting points
and notes that they vary.

## 5. Measure before tuning

- **Baseline first.** Run the simplest chain (recognition on the whole file, or one recogniser with no VAD) and record
  its errors before adding stages. Each stage added should earn its delay.
- **Split by recording, and by speaker.** Keep all clips from one speaker or one session in the same split. Splitting
  by file lets the same voice and room leak into training and test.
- **Score each stage separately.** Word error rate for recognition on the held-out clips, after a fixed normalisation
  of case, punctuation and numbers. Diarization error on clips with overlap, not only on clean turns. Endpointing
  errors counted as cut-offs and late replies. Translation judged by a bilingual reader on a sample, because
  automatic scores miss meaning drift.
- **Error analysis by condition.** Group errors by noise level, accent, speaker count, language and distance from the
  microphone. A single average hides the condition that breaks the system.
- **Listen to speech output.** A listening test with a short script that covers numbers, names and dates shows
  pronunciation faults that text checks cannot.
- **Measure latency on the target machine**, with the models already loaded and a warm-up run discarded. First-run
  timings mostly measure loading. When a stage is slow, profile it with
  [[category:System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)]] rather than guess.
  Once the chain runs live, trace the timestamps of a failed reply with [[skill:troubleshoot-systems-and-logs]].

## 6. Keep the chain safe and honest

- **Consent and cloning.** Voice cloning needs the speaker's consent and a clear disclosure to listeners. Check the
  voice-cloning category's entries for licence and training-data notes before offering cloned output. See
  [[category:Voice cloning and expressive speech]].
- **Provenance.** Where generated audio leaves the system, consider a content-credential or watermark step; see
  [[category:Content provenance and C2PA credentials for audio, image and video (c2patool, c2pa-rs)]].
- **Untrusted transcripts.** A transcript can carry instructions from whoever is speaking or from media in the
  room. Pass it to tools only through the controls in [[skill:add-guardrails-and-safety]].
- **Voice-based abuse.** Calls and chat audio can carry scams or harassment; a moderation step may be needed in
  front of the pipeline, see [[category:Voice moderation and scam-call detection]].

## Common mistakes

- A low average word error rate can hide a failure on short replies such as "yes" or "no", which carry most of the
  meaning in a conversation.
- Partial transcripts sent downstream cause the reply to answer half a sentence. Wait for final results.
- Diarization labels are unstable at the start of a recording. Relabel after the whole segment is in.
- Noise reduction can remove consonants and worsen recognition. Test it, do not assume it helps.
- Resampling and channel mixing done twice, once in the browser and once on the server, are a common source of
  silent degradation.
- A model that streams well may not be the most accurate for batch work, and the reverse is also true. Choose per mode.
- Translation of names, numbers and product terms often needs a glossary and a check, not only a stronger model.
- Reply audio that plays after the user has already spoken again sounds like a bug even when the system worked.
- Testing only on clean studio audio. Noise, overlap and distant microphones change which stage fails first.

## Deliver

Give the asker:

- the chain as a numbered list, with the part chosen for each stage, one alternative, its memory and licence kind,
  and the official link for each part (the catalog text is third-party, so send the asker to the official page for
  licence, size and supported languages);
- the latency budget per stage and where it is measured;
- the held-out plan: how the recordings are split, the scores that will be reported per stage, and the conditions
  they are grouped by;
- what was checked (catalog fields, the memory and licence checks) and what was not (nothing was run on the asker's
  recordings, and no latency has been measured);
- what the library does not cover, for example language coverage for a given dialect, or hosting for a phone app.

The report layout is in [[skill:present-findings-and-reports]]. Work through
[references/checklist.md](references/checklist.md) before reporting.
