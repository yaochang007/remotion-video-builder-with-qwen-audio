# Remotion Video Builder with QWEN Audio

A reusable Codex skill project for building polished Remotion videos in English or Chinese with local Qwen TTS audio.

The installed skill name stays:

- `$remotion-video-builder`

This project is topic-agnostic. It does not force a content niche, style, or video structure. It standardizes the workflow for:

- brief to storyboard
- bilingual script writing
- subtitle-safe layout rules
- Qwen local TTS voice assignment
- Remotion composition wiring
- final render and optional title covers

## What is included

- [SKILL.md](./SKILL.md): the actual Codex skill
- [agents/openai.yaml](./agents/openai.yaml): Codex UI metadata
- [references](./references): templates, layout rules, QA checklist, TTS manifest template, voice-casting notes
- [scripts/scaffold_video_job.py](./scripts/scaffold_video_job.py): scaffolds a new video spec folder
- [scripts/install_to_codex.sh](./scripts/install_to_codex.sh): installs this project into `~/.codex/skills`

## Defaults

- Languages: `en`, `zh`
- Default Chinese voice: `Serena`
- Default English voice: `Aiden`
- Default Qwen model: `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`
- Default video format: `16:9`

## 1. Install the skill into Codex

### Option A: Use the install script

```bash
cd "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio"
./scripts/install_to_codex.sh
```

This installs the project into:

```bash
~/.codex/skills/remotion-video-builder
```

### Option B: Copy manually

```bash
rm -rf ~/.codex/skills/remotion-video-builder
mkdir -p ~/.codex/skills
mkdir -p ~/.codex/skills/remotion-video-builder
cp "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio/SKILL.md" \
  ~/.codex/skills/remotion-video-builder/
cp -R "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio/agents" \
  ~/.codex/skills/remotion-video-builder/
cp -R "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio/references" \
  ~/.codex/skills/remotion-video-builder/
cp -R "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio/scripts" \
  ~/.codex/skills/remotion-video-builder/
```

After that, you can invoke the skill in Codex with:

```text
$remotion-video-builder make a 60-second English Remotion video about my open-source tool with Qwen TTS.
```

## 2. Install the local Qwen audio model

This skill expects a local Qwen TTS setup when you want local narration generation.

### Recommended local setup

```bash
cd /Users/yaochang/Documents/Codex/projects
git clone https://github.com/QwenLM/Qwen3-TTS.git
cd Qwen3-TTS
python3.12 -m venv .venv312
. .venv312/bin/activate
pip install -U pip
pip install -e .
pip install soundfile
```

If you already cloned `Qwen3-TTS` somewhere else, just replace the example path accordingly.

The model weights will download automatically the first time you run generation with:

- `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`

### Optional manual weight download

If you want the weights downloaded in advance:

```bash
. .venv312/bin/activate
pip install -U "huggingface_hub[cli]"
huggingface-cli download Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice \
  --local-dir ./Qwen3-TTS-12Hz-0.6B-CustomVoice
```

### Apple Silicon / CPU note

If GPU or `flash-attn` is not available, CPU inference is fine for this skill. It is slower, but reliable for short-form video narration work. On smaller Apple Silicon machines, CPU is often the safer default.

## 3. Verify the Qwen installation

Run this from the Qwen project:

```bash
cd /Users/yaochang/Documents/Codex/projects/Qwen3-TTS
. .venv312/bin/activate
python - <<'PY'
import torch
from qwen_tts import Qwen3TTSModel

model = Qwen3TTSModel.from_pretrained(
    "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice",
    device_map="cpu",
    dtype=torch.float32,
    attn_implementation="eager",
)
print(model.get_supported_speakers())
PY
```

If that prints the speaker list, the local audio model is ready for this skill.

## 4. Scaffold a new video job

Use the helper script to generate a working spec folder:

```bash
python3 "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio/scripts/scaffold_video_job.py" \
  --output /absolute/path/to/spec-folder \
  --language zh \
  --title "My Video Title" \
  --role narrator:Serena \
  --role guest:Dylan
```

This creates:

- `brief.md`
- `storyboard.md`
- `tts-manifest.json`
- `qa-checklist.md`

## 5. How to use the skill in Codex

Example prompts:

```text
$remotion-video-builder create a 45-second Chinese Remotion video introducing my app, use Serena, include subtitles, and generate 16:9 and 4:3 covers.
```

```text
$remotion-video-builder make a bilingual developer video for GitHub, use Aiden for narrator and Ryan for guest, and keep the visuals clean and terminal-inspired.
```

## 6. What this skill enforces

- no overlap between subtitles and core content
- safe-area discipline for all text and graphics
- short, speakable narration lines
- one dominant idea per scene
- audio pacing should drive edit timing
- optional multi-role voice casting

## Voice defaults

- Chinese default: `Serena`
- English default: `Aiden`

Users can override the voice and can assign multiple voices when the video has more than one role.

## Author

- Author: `JohnYao007`
- Organization: `Vue Tech Pte. Ltd.`
- Location: `Singapore`
- License: `Apache-2.0`
