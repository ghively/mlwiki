# Board photo to position (FEN)

*Family: [Robotics, games & simulation](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Looks at a photograph or screenshot of a chessboard and outputs the position as FEN notation that an engine can analyse.

**Uses:** Analysing an over-the-board game with Stockfish; Digitising chess book diagrams and puzzles; Camera-based play against a bot; Recording games from video to PGN

## State of play

The problem has moved from hand-built pipelines (find the board corners with OpenCV, cut the image into 64 squares, classify each) to single small networks that read the whole board, with open weights now small enough for a phone. ChessQueries (ChessQ) has models from 12M to 304M parameters, claims integration into Lichess and downstream apps such as ChessCam and CameraChess, and publishes a new real-photo dataset; ChessCam is a MobileNetV4 model that runs in about 100 ms on a phone CPU. Both are under a PolyForm Noncommercial licence, so commercial use needs permission. Older MIT projects remain useful for screenshots and synthetic rendered boards: chesscog (CNN pipeline, trained on synthetic renders), Chess_diagram_to_FEN (chess, xiangqi and shogi diagrams) and tensorflow_chessbot. Community YOLO piece detectors on the Hub vary in licence, with several under AGPL-3.0 through Ultralytics. A 2019 Hacker News thread on chessvision.ai shows the long-standing view that electronic boards are more reliable than vision for tournaments, and a student reported chess piece recognition is hard because of generalisation across sets and lighting.

## What's still missing

No permissively licensed (MIT or Apache) single-model photo-to-FEN checkpoint matches ChessQ and ChessCam, which are non-commercial; reading handwritten scoresheets and non-standard piece sets remains weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chess_diagram_to_FEN](#chess_diagram_to_fen) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [ChessCam](#chesscam) | neural-model | 0.1 GB | ≤16 GB | phone, cpu, browser | PolyForm Noncommercial 1.0.0 (non-commercial) | active |
| [ChessQueries (ChessQ V6 Nano / Lite / ViT-L)](#chessqueries-chessq-v6-nano--lite--vit-l) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser, apple | PolyForm Noncommercial 1.0.0 (non-commercial) | active |
| [Classic computer-vision board localisation (OpenCV homography, Hough lines and LAPS)](#classic-computer-vision-board-localisation-opencv-homography-hough-lines-and-laps) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (OpenCV) | maintained |
| [Community YOLO chess-piece detectors](#community-yolo-chess-piece-detectors) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, phone | mixed: Apache-2.0 (yamero999 YOLO11n), AGPL-3.0 (NAKSTStudio YOLOv8m, surawut YOLO11), unstated on dopaul models | active |
| [chesscog](#chesscog) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [LiveChess2FEN](#livechess2fen) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | stale |
| [tensorflow_chessbot](#tensorflow_chessbot) | neural-model | 0.2 GB | ≤16 GB | cpu | MIT | superseded |

## Entries

### Chess_diagram_to_FEN

**neural-model** · by Jost Triller (tsoj) · small CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Extracts FEN from images of chess, xiangqi or shogi diagrams (screenshots, book scans) by detecting the board and classifying each square tile; installable with a CPU-only extra and importable as a Python function.
- **Good at:** 2D diagrams and several board games with an MIT licence.
- **Weak at:** Aimed at diagrams rather than angled photos of 3D boards.
- **What people say:** A contributed pull request adds batch and sharded batch runners plus a dense 512x512 model path, aimed at speeding up diagram-to-FEN conversion for non-interactive processing.
- **Links:** [Repo](https://github.com/tsoj/Chess_diagram_to_FEN)
- **Discussion:** [1](https://github.com/tsoj/Chess_diagram_to_FEN/pull/3)
- **Popularity:** 37 GitHub stars · licence on record: MIT

### ChessCam

**neural-model** · by Pbatch · MobileNetV4 Conv-M (about 12M) params · needs about 0.1 GB of memory (estimate) · runs on phone, cpu, browser · licence: PolyForm Noncommercial 1.0.0 (non-commercial) · released 2026-10 · active

- **What it does:** A MobileNetV4-M model at 320x320 distributed as 24 MB LiteRT FP16 and 47 MB safetensors, used by the ChessCam site to turn chess video into PGN; the card says inference takes about 100 ms on a phone CPU.
- **Good at:** Mobile and video tracking with tiny weights.
- **Weak at:** Non-commercial licence; model works best with the app's board detection.
- **What people say:** A pull request fixing a TypeError in the piece-to-square mapping code of the ChessCam site says the change was AI-generated and needs careful review.
- **Links:** [Hugging Face](https://huggingface.co/PBatch23888/chessq-chesscam) · [Repo](https://github.com/Pbatch/ChessCam) · [Home](https://www.chesscam.net/)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k](https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k)
- **Discussion:** [1](https://github.com/Pbatch/ChessCam/pull/144)
- **Popularity:** 274 GitHub stars · 2 Hugging Face likes · 2,114 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/Pbatch/ChessCam/issues/143) · [2](https://github.com/Pbatch/ChessCam/issues/71)

### ChessQueries (ChessQ V6 Nano / Lite / ViT-L)

**neural-model** · by Joel Seytre · 12M (Nano), 32M (Lite), 304M (ViT-L) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser, apple · licence: PolyForm Noncommercial 1.0.0 (non-commercial) · released 2026-09 · active

- **What it does:** A ViT encoder with 64 learned per-square queries that decode each square's class in one pass. The Nano model takes a tight board crop and is a 23.6 MB checkpoint with an ONNX route for browsers; Lite adds viewing-direction prediction.
- **Good at:** The best open general-purpose photo-to-FEN option: cropped real photos, screenshots, and it comes with the SLCC dataset and a portable inference guide.
- **Weak at:** Non-commercial licence; the Nano model expects cropped board frames; the hosted site uses a model further trained on proprietary data.
- **What people say:** Praised as a board recognizer capable enough to run locally, which made a camera-based continuous-play project much easier; one builder added a small CRF postprocessor on top of the Lite model. Suggested next steps include a larger training dataset and a board-editor integration on Lichess.
- **Links:** [Hugging Face](https://huggingface.co/joelseytre/chessq-lite) · [Repo](https://github.com/JSeytre/chessqueries) · [Paper](https://arxiv.org/abs/2608.30762) · [Home](https://chessq.org)
- **Discussion:** [1](https://github.com/JSeytre/chessqueries/issues/2) · [2](https://github.com/JSeytre/chessqueries/issues/3)
- **Popularity:** 35 GitHub stars · 5 Hugging Face likes · 1,634 recent downloads · licence on record: other

### Classic computer-vision board localisation (OpenCV homography, Hough lines and LAPS)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (OpenCV) · released 2010 · maintained

- **What it does:** Non-neural board detection: find the grid with Hough lines or a corner-detection algorithm (LAPS in LiveChess2FEN), apply a perspective transform, then cut 64 squares for a classifier.
- **Good at:** Fast, explainable board rectification with no training data.
- **Weak at:** Breaks on clutter, glare or partially hidden boards, which is why neural board localisation has overtaken it.
- **What people say:** A student in the chessvision.ai Hacker News thread said generalising across piece sets and lighting was the hard part, and others suggested tracking board state between moves to cut errors.
- **Links:** [Repo](https://github.com/davidmallasen/LiveChess2FEN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19563768)
- **Popularity:** 96 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/davidmallasen/LiveChess2FEN/pull/16)

### Community YOLO chess-piece detectors

**neural-model** · by community (yamero999, NAKSTStudio, dopaul and others) · YOLO11n to YOLOv8m (about 3M-26M) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: mixed: Apache-2.0 (yamero999 YOLO11n), AGPL-3.0 (NAKSTStudio YOLOv8m, surawut YOLO11), unstated on dopaul models · released 2025-05 · active

- **What it does:** Object-detection models that find and label pieces on a board, with ONNX or TFLite exports; you convert boxes to squares and then to FEN yourself.
- **Good at:** Fast to fine-tune on your own pieces; weights run on phones and edge devices.
- **Weak at:** They only output boxes, so a separate board-localisation step is needed; AGPL licences on Ultralytics-based repos can be a trap.
- **Research note (no link, unverified):** Download counts are in the hundreds to low thousands; no forum threads read.
- **Links:** [Hugging Face](https://huggingface.co/yamero999/chess-piece-detection-yolo11n)
- **Popularity:** 4 Hugging Face likes · 259 recent downloads · licence on record: apache-2.0

### chesscog

**neural-model** · by Georg Wolflein · small CNNs params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** A three-stage pipeline: locate the board corners, classify each square as occupied or not, then classify pieces; trained on about 5,000 synthetic 3D-rendered positions.
- **Good at:** A clear reference pipeline you can retrain with the published dataset.
- **Weak at:** Struggles on piece sets and lighting unlike the synthetic training renders; superseded by single-model approaches.
- **What people say:** The ChessQ paper and README still evaluate against ChessCog; the HN thread on a similar tool shows a student finding generalisation across sets the main obstacle.
- **Links:** [Repo](https://github.com/georg-wolflein/chesscog)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19563768)
- **Popularity:** 151 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The goal of this project is to develop a system that is able to map a photo of a chess position to a structured format that can be understood by chess engines, such as the widely-used Forsyth–Edwards Notation (FEN).” [source](https://github.com/georg-wolflein/chesscog)
- **Discussions that name it:** [1](https://github.com/georg-wolflein/chesscog/issues/20) · [2](https://github.com/georg-wolflein/chesscog/issues/21) · [3](https://github.com/georg-wolflein/chesscog/issues/17) · [4](https://github.com/georg-wolflein/chesscog/issues/26) · [5](https://github.com/georg-wolflein/chesscog/issues/18)

### LiveChess2FEN

**neural-model** · by David Mallasen · small CNN (several variants) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2020 · stale

- **What it does:** A framework that digitises a live game from camera frames: LAPS board detection, then CNN piece classification, with a documented runtime-versus-accuracy trade-off for embedded boards.
- **Good at:** Fast piece classifiers chosen for small embedded computers.
- **Weak at:** Dated and AGPL-3.0 copyleft.
- **Research note (no link, unverified):** No forum threads read.
- **Links:** [Repo](https://github.com/davidmallasen/LiveChess2FEN)
- **Popularity:** 96 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/davidmallasen/LiveChess2FEN/pull/16)

### tensorflow_chessbot

**neural-model** · by Sameer Ansari (Elucidation) · tiny TensorFlow CNN params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · superseded

- **What it does:** An early Reddit chess bot that predicted FEN from screenshots of 2D digital boards.
- **Good at:** Historical reference for screenshot-only recognition.
- **Weak at:** Cannot read real photos and uses old TensorFlow.
- **Research note (no link, unverified):** No recent discussion.
- **Links:** [Repo](https://github.com/Elucidation/tensorflow_chessbot)
- **Popularity:** 567 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A TensorFlow Convolutional Neural Network algorithm trained on 32x32 grayscale chess tiles predicts chessboards layouts from online chessboard screenshots.” [source](https://github.com/Elucidation/tensorflow_chessbot)
- **Discussions that name it:** [1](https://github.com/Elucidation/tensorflow_chessbot/issues/34) · [2](https://github.com/Elucidation/tensorflow_chessbot/issues/41) · [3](https://github.com/Elucidation/tensorflow_chessbot/issues/35) · [4](https://github.com/Elucidation/tensorflow_chessbot/pull/27)

## Where to watch

- lichess.org blog and open-source repositories
- JSeytre/chessqueries and Pbatch/ChessCam
- ChessReD and SLCC datasets named in the ChessQ README
- r/chess and r/ComputerVision
- Hugging Face search for 'chess' with the image-to-fen tag
