# Generation: video, music & sound

26 categories · 320 entries · [all families](../README.md)

| Category | Entries | Maturity | What it does |
|---|---|---|---|
| [Text-to-video](text-to-video.md) | 27 | moving-fast | Turns a text prompt into a short video clip (increasingly with matching audio) by running a diffusion transformer in a compressed latent space. |
| [Image-to-video](image-to-video.md) | 14 | moving-fast | Animates a still image into a short clip, optionally steered by a prompt, audio or a driving video. |
| [Stylised / distilled fast animation](stylised-distilled-fast-animation.md) | 8 | moving-fast | Fast few-step video generators and style-specific animation models: distilled copies of big video models, SD-based motion modules and anime specialists that turn minutes into seconds. |
| [Real-time / streaming video generation](real-time-streaming-video-generation.md) | 8 | early | Generates frames continuously as you watch (or play) with autoregressive few-step models, KV caches and 1-2 step distillations instead of rendering a clip then showing it. |
| [Joint video + audio generation](joint-video-audio-generation.md) | 8 | moving-fast | Generates picture and matching sound (speech, effects, ambience) together in one model so lip movement and sound events line up. |
| [Video-to-video and video upscaling](video-to-video-and-video-upscaling.md) | 13 | moving-fast | Restores, upscales or re-renders existing video: super-resolution, denoising, style or object editing, camera-path changes. |
| [Frame interpolation](frame-interpolation.md) | 13 | mature | Synthesises extra frames between existing ones to raise frame rate, make slow motion or smooth AI-generated clips. |
| [Lip-sync](lip-sync.md) | 9 | moving-fast | Edits the mouth region of an existing video (or maps audio to mouth shapes) so lips match a new speech track. |
| [Talking-head video](talking-head-video.md) | 18 | moving-fast | Animates a single portrait (or a character) into a speaking or expressive video from audio and/or a driving video. |
| [2D-to-stereo 3D video](2d-to-stereo-3d-video.md) | 11 | early | Converts a flat video into a stereoscopic pair (side-by-side, over-under, anaglyph) for VR or 3D displays by estimating depth and synthesising the second eye. |
| [Text and image to video generation](text-and-image-to-video-generation.md) | 12 | moving-fast | Generates short video clips from a text prompt or a still image. |
| [Song generation (with vocals)](song-generation-with-vocals.md) | 17 | moving-fast | Turns lyrics plus a style description into a complete song with sung vocals and accompaniment, sometimes steered by a melody or score. |
| [Instrumental music generation](instrumental-music-generation.md) | 14 | moving-fast | Makes music without vocals from a text description, optionally conditioned on chords, melody or a reference clip. |
| [Loops and samples](loops-and-samples.md) | 11 | early | Generates tempo-synced musical loops and individual one-shot sounds or playable instruments, usually controlled by BPM, bar count, key and instrument tags. |
| [Live music jamming](live-music-jamming.md) | 10 | early | Generates or transforms music continuously in real time, responding to your playing, MIDI, text or audio prompts while you perform. |
| [Sound effects generation](sound-effects-generation.md) | 12 | moving-fast | Makes sound effects, ambiences and short non-musical audio from a text description such as 'door creak, wooden'. |
| [Video-to-audio (foley)](video-to-audio-foley.md) | 10 | moving-fast | Watches a silent video clip and generates synchronised sound effects, ambience and sometimes speech or music to match it, usually with an optional text prompt. |
| [Text-to-MIDI and symbolic music](text-to-midi-and-symbolic-music.md) | 14 | moving-fast | Generates notes (MIDI, ABC or sheet-music text) rather than audio, from a text prompt or by continuing and filling in existing music. |
| [Drum pattern generation](drum-pattern-generation.md) | 9 | unsolved | Writes new drum patterns as MIDI or step-sequencer data (kick, snare, hats and fills) for a given style, tempo and feel. |
| [Neural audio codecs and vocoders](neural-audio-codecs-and-vocoders.md) | 20 | mature | Compresses audio into a few tokens or a compact latent and turns it back into sound, or turns spectrograms into waveforms; the plumbing inside TTS, music and speech-LLM models. |
| [Video editing, inpainting and camera re-direction](video-editing-inpainting-and-camera-re-direction.md) | 15 | moving-fast | Takes an existing video and removes, replaces, extends or restyles parts of it (objects, subtitles, people, the camera path) while keeping the rest of the footage and its motion. |
| [Character and pose-driven animation](character-and-pose-driven-animation.md) | 13 | moving-fast | Animates a still character image by transferring the motion (and optionally the expression) of a driving video, or swaps a character into an existing video. |
| [Speech-to-video full-body avatars](speech-to-video-full-body-avatars.md) | 12 | moving-fast | Turns one portrait image (or an existing video) and an audio track into a talking video with matching lips, head, gestures and body motion, often for unlimited length. |
| [Subject and identity-preserving video generation](subject-and-identity-preserving-video-generation.md) | 7 | moving-fast | Generates new video of a specific person, character or object given one or a few reference images, keeping the identity consistent without per-subject fine-tuning. |
| [Cover, remix and repaint of existing songs](cover-remix-and-repaint-of-existing-songs.md) | 10 | moving-fast | Re-renders an existing song in a new style or voice, rewrites part of it in place (repaint), or builds a remix from a reference recording, melody or MIDI. |
| [Unified audio scene generation](unified-audio-scene-generation.md) | 5 | early | Generates a whole audio scene in one pass from one prompt, mixing speech, music, sound effects and ambience, instead of chaining separate speech, music and effects models. |
