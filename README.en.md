**[Español](README.md)**

<p align="center">
  <img src="docs/assets/banner.png" alt="Cotorreando: voice dictation for all of Windows" width="720">
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-157f35"></a>
  <img alt="Windows 10 and 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-0f6b4a">
  <img alt="No cloud" src="https://img.shields.io/badge/privacy-no%20cloud-5a7d0e">
  <a href="https://github.com/alfiq/cotorreando/releases"><img alt="Version" src="https://img.shields.io/github/v/release/alfiq/cotorreando?label=version&color=cb4426"></a>
</p>

# Cotorreando: voice dictation for Windows

Cotorreando is voice dictation for Windows that adapts to your voice and your words: it learns your voice from under 3 minutes of reading. You talk and the text appears wherever your cursor is: in the browser, in the editor, in the chat, wherever. It's that easy, in almost any Windows program.

<!--
  Demo pending: record docs/assets/demo.gif (see docs/IDENTIDAD.md). It should show text coming out
  while someone talks, and the bubble changing state (ripples when it hears you, iridescent when it types).
  <p align="center"><img src="docs/assets/demo.gif" alt="Cotorreando typing while you talk" width="720"></p>
-->

## What sets it apart

- **Learns your voice.** You read 12 short texts and a LoRA adapter is trained on your PC. It is only used if it improves recognition. See [Train your voice](#train-your-voice-lora).
- **Learns your words and corrections.** It learns from what you fix and from your hard words. It's optional, and what it stores is encrypted. See [Learns your words and corrections](#learns-your-words-and-corrections) and [Privacy](docs/PRIVACY.md).
- **Everything on your computer.** No cloud, no accounts, no telemetry; your stored data is encrypted. See [Privacy](docs/PRIVACY.md).
- **Types while you talk.** Text comes out mid-sentence, and only the last few words get corrected. See [The parrot on screen](#the-parrot-on-screen).
- **Tells you at a glance.** The bubble on screen shows whether it hears you, whether it's typing, and whether it's loading the model. See [The parrot on screen](#the-parrot-on-screen).
- **Four listening modes.** Open microphone, push-to-talk, voice activation, or keyword activation with "oye cotorro". See [How it listens to you](#how-it-listens-to-you).
- **Cancels echo.** It removes the echo from your speakers, and if you type it drops the sentence so it doesn't type over you. See [How it listens to you](#how-it-listens-to-you).
- **25 languages**, with punctuation and capitalization.
- **Hand-drawn art.** The parrot was drawn by hand. See [Identity](docs/IDENTIDAD.md).
- **Bring your own model, and an installer that needs no administrator rights.** See [Using your own model](#using-your-own-model).
- **Free and open source**, under the MIT license. See [Frequently asked questions](#frequently-asked-questions).

Everything happens on your computer. No cloud, no accounts, no telemetry. It only connects to the
internet to download the models and, once a day, to check whether there is a new version. If you
decide to train your voice, it also downloads the tools to do it. Your audio is never uploaded.
What you say is yours. Period.
Details are in [Privacy](docs/PRIVACY.md).

Under the hood it uses [NVIDIA Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
on ONNX Runtime. It understands 25 European languages and adds punctuation and capitalization on its own.

## The parrot on screen

It's a bubble that floats above all windows and tells you at a glance:

- **If it hears you.** When you speak, it deforms with your voice and sends ripples outward. No
  ripples, no listening. When turned off it goes grey and still, and it uses no CPU to animate.
- **If it's typing.** While it types the text where your cursor is, its fill turns iridescent and
  cycles through the colors of its plumage: mint, green, lime, yellow, orange and red.
- **If it's loading.** A ring spins around it while the model loads.

It listens and types at the same time. Text appears while you speak, with a delay of ≈0.8 s on GPU
or ≈1.1 s on CPU alone. Text that is already settled stays put: it only corrects the last few words
it is still typing, and if you move the cursor, not even those. Talk as much as you like. You choose
the bubble's size in Settings.

- **Drag it** wherever you like. It follows with a spring motion and remembers where you left it.
- **Right-click**: Enable or Disable, Hide, Settings…, Calibrate my voice…, About… and Quit.
- **System tray**: left-click to show or hide it; right-click brings up the same menu.

## How it listens to you

| Mode | How it works |
|---|---|
| Open microphone | Always listening. Each sentence, separated by pauses, gets typed. |
| Push-to-talk | Hold the hotkey (`Ctrl+Win` by default) while you speak. |
| Voice activation | Only reacts when your voice rises above the energy threshold. |
| Keyword activation | Say "oye cotorro…" and it keeps listening for a few more seconds. |

In every mode except push-to-talk, the hotkey turns dictation on or off.

**If you type, it drops the sentence you were dictating** so it never types over you. It picks up
again with the next sentence after a short pause: 1.2 s by default, and you can change that.

You can set the threshold by hand or let the app work it out. It measures the background noise while
you aren't speaking and sets the threshold 12 dB above it.

Audio goes through WebRTC's processor, which removes noise, cancels the echo from your speakers and
adjusts the volume automatically. That way it won't start typing what the video you have open is saying.

## Train your voice (LoRA)

The more it knows you, the better it understands you. From the menu choose **Calibrate my voice…**,
or go to **Settings → Model**: you read 12 short texts aloud, about 2.4 minutes for each language you
picked at the start (any of the 25 the model understands), and that trains a LoRA adapter for the model.

Training requires PyTorch and NeMo (~6 GB). They are **not included**: the app tells you and installs
them separately, and only if you ask it to. Details are in [docs/LORA.md](docs/LORA.md).

## Learns your words and corrections

Cotorreando also learns your words. It's optional: turn it on under **Settings → Privacy → Learn from
my corrections**. It requires that you have created a password.

- **Words it hesitated on.** Saves the word, without audio, when the model is unsure how to recognize it.
- **Corrections.** If you swap some words for others that sound alike, it saves the corrected sentence
  along with its audio. If you rewrite nearly the whole text, that doesn't count.
- **Boost while dictating.** When dictating, the model leans toward your words and corrections when it
  is torn between similar-sounding words (*boosting*). You choose this under **Settings → Model → Lean
  towards your words**: *Automatic (if it helps with your voice)*, *Always* or *Never*.

Everything is stored encrypted on your computer and never leaves it. To review it, go to **Settings →
Privacy → View my data…**: you can listen to, edit or delete each correction, delete all of them, or
remove words from your lists. Anything older than the "Delete data older than (days)" limit (180 days by
default) is deleted when the app opens. See [Privacy](docs/PRIVACY.md).

## Frequently asked questions

**Does it work without internet?** Yes. Speech recognition is offline: it runs on your computer. You
need a connection the first time, to download the models (and the tokenizer the first time you use the
[word boost](#learns-your-words-and-corrections)) and, if you want, to train your voice. Apart from that,
it only connects, at most once a day, to check for a new version.

**How is it different from Windows dictation (`Win+H`)?** Depending on your Windows version and
settings, Windows dictation may use Microsoft's online services. Cotorreando recognizes speech on your
machine, it can be trained on your voice, and it lets you choose how it listens: open microphone,
push-to-talk, or activation (by voice or by keyword).

**Does it cost anything?** No. It's free and open source, under the MIT license.

**Does it work in any program?** In almost all of them. It types wherever the cursor is: Word, the
browser, email, chat or the code editor. The exception is windows opened as administrator: for security
reasons, Windows doesn't let a normal program type into them. If you need to dictate there, close
Cotorreando and open it again as administrator; if another copy is already open, the new one closes by
itself. If you have "Start with Windows" turned on, logging in again opens it without administrator rights.

**Which languages does it understand?** Spanish, English and 23 other European languages, with
punctuation and capitalization.

## Install and run

You need Windows 10 or 11 and Python 3.10 or newer.

```bash
pip install -e .
```

```bash
cotorreando
```

The first run downloads the model (~670 MB) to `%LOCALAPPDATA%\Cotorreando\models`. While it downloads
you see the progress, with the parrot lighting up little by little, and a cancel button.

Before starting, make sure you have enough disk space. Each file is downloaded as a `.part` file and is
only accepted if its size and its SHA-256, published by Hugging Face, match. If there is no connection,
the download is interrupted or the model fails to load, Cotorreando tells you and lets you choose:
retry (it picks up where it left off), download it again, use your own model, or quit.

#### Using your own model

Go to **Settings → Model → Choose folder…**, or do it from the error notice, and pick the folder of
another model. It must be an NVIDIA NeMo **FastConformer-TDT** model, for example Parakeet TDT 0.6B v2
or v3, exported to ONNX with the layout used by [onnx-asr](https://github.com/istupakov/onnx-asr):

| File | Contents |
|---|---|
| `nemo128.onnx` | preprocessor: inputs `waveforms`, `waveforms_lens` → 128-band mel spectrogram |
| `encoder-model.onnx` or `encoder-model.int8.onnx` | inputs `audio_signal`, `length`; 2 outputs (8× subsampling, 80 ms per frame) |
| `decoder_joint-model.onnx` or `.int8.onnx` | inputs `encoder_outputs`, `targets`, `target_length`, `input_states_1`, `input_states_2`; 4 outputs; the first one carries the tokens, the blank and the TDT durations |
| `vocab.txt` | one `token index` line per token; `▁` marks the start of a word; the highest index is the blank |
| `tokenizer.json` (optional) | Hugging Face tokenizer, to boost your words |

The audio runs at 16 kHz. It doesn't matter whether it is quantized to int8 or float32; if both are
present, the int8 one is used. RNN-T or CTC models (their decoder doesn't predict durations), Whisper or
other architectures, and an unexported `.nemo` file don't work.

Before accepting the folder, the app opens the three graphs in ONNX Runtime and checks their inputs and
outputs. Heads up: with your own model the LoRA adaptations are not used, because they are trained on
the stock model.

### winget (pending)

The `Alfiq.Cotorreando` package is ready for the winget community repository, but it is not published
there yet. For now, install from the [Releases page](https://github.com/alfiq/cotorreando/releases).
Once Microsoft accepts it, `winget install Alfiq.Cotorreando` will be enough, and this section will be
updated then.

### Executable

```bash
powershell -ExecutionPolicy Bypass -File build.ps1
```

This builds `dist\cotorreando.dist\Cotorreando.exe` with Nuitka and the installer
`dist\Cotorreando-<version>-setup.exe` with [Inno Setup](https://jrsoftware.org/isinfo.php)
(`winget install JRSoftware.InnoSetup`). The installer does not ask for administrator rights.

### GPU

It uses `onnxruntime-directml`, which runs on CPU and takes advantage of any GPU with DirectX 12 if you
turn on **Use GPU when available** in Settings.

## Documentation

- [docs/DISENO.md](docs/DISENO.md): how it is built and why.
- [docs/LORA.md](docs/LORA.md): how the adapter is trained.
- [docs/DECISIONES.md](docs/DECISIONES.md): questions we settled along the way.
- [docs/IDENTIDAD.md](docs/IDENTIDAD.md): visual identity: logo, palette, typography and tone.
- [docs/IDEAS.md](docs/IDEAS.md): ideas and to-dos.
- [docs/VERSIONES.md](docs/VERSIONES.md): how versions are numbered and how one is published.
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md): licenses and credits.
- [CONTRIBUTING.md](CONTRIBUTING.md): how to report bugs, suggest ideas and contribute code.
- [SECURITY.md](SECURITY.md): how to privately report a vulnerability.
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md): the project's code of conduct.

## Credits

Author: **Alfiq** · [github.com/alfiq](https://github.com/alfiq) ·
[github.com/alfiq/cotorreando](https://github.com/alfiq/cotorreando)

The idea comes from [Handy](https://github.com/cjpais/handy) (MIT).
The [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) model is by NVIDIA,
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); Ilya Stupakov converted it to ONNX and
quantized it to int8. The other components and their licenses are listed in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Cotorreando's code is licensed under MIT.

## The Windows warning when installing

The installer is not signed, so Windows SmartScreen may show "Windows protected your PC" and list the
publisher as "Unknown publisher". Don't panic: click **More info** and then **Run anyway**.

To check that it is the file we publish, compare its SHA-256 with the one in `SHA256SUMS.txt`, which
comes with each [Release](https://github.com/alfiq/cotorreando/releases):

```powershell
Get-FileHash Cotorreando-setup.exe -Algorithm SHA256
```

If they don't match, don't run it and download it again.
