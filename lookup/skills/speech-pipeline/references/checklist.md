# Done-when checklist: speech pipeline

## Job and timing

- [ ] The mode is set (batch, live captions or conversation), with the timing target for each.
- [ ] The input is described: sample rate, channels, microphone, telephone or room audio, noise, overlap, languages and accents.
- [ ] Constraints are written: memory, any browser or phone target, and whether audio may leave the machine.
- [ ] 10 to 20 real recordings are collected, including noise, overlap, accents and short replies.

## Chain

- [ ] Each stage has one job, one alternative, and an official page for the chosen part.
- [ ] Stages that run live share one memory budget. Batch stages may run one after another.
- [ ] Partial transcripts are not sent to a language model or a translator.
- [ ] Diarization runs on whole segments, and speaker labels are stored with their timestamps.
- [ ] Text-to-speech starts at the first clause boundary.
- [ ] Barge-in cancels the pending model and tool calls, stops playback and removes the unplayed part of the reply.

## Timing

- [ ] A latency budget is written for each stage before the first test.
- [ ] Latency is measured on the target machine, with the models loaded and a warm-up run discarded.
- [ ] Endpointing was compared on the recordings, counting cut-offs and late replies.

## Evaluation

- [ ] The baseline chain was scored before any stage was added.
- [ ] Recordings are split by speaker or session, not by file.
- [ ] Word error rate uses a fixed normalisation, and short replies are scored separately.
- [ ] Diarization is scored on clips with overlap, not only on clean turns.
- [ ] Translation was judged by a bilingual reader on a sample.
- [ ] Errors are grouped by noise, accent, speaker count, language and distance from the microphone.
- [ ] Speech output was listened to, using a script that covers numbers, names and dates.

## Safety and delivery

- [ ] Voice cloning has the speaker's consent and a disclosure to listeners. Generated audio that leaves the system has a
      provenance step.
- [ ] Transcripts passed to tools go through the guardrail controls.
- [ ] The report states what was not measured, including the languages, dialects and hardware that were not covered.
