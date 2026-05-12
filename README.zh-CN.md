# Remotion Video Builder with QWEN Audio

这是一个可复用的 Codex skill 项目，用来制作带本地 Qwen TTS 配音的 Remotion 视频，支持英文和中文。

安装到 Codex 后，skill 调用名保持为：

- `$remotion-video-builder`

这个项目不限制视频题材、内容风格或表达方式。它主要沉淀的是一套稳定流程：

- 从 brief 到分镜
- 中英文旁白与字幕组织
- 字幕与主内容不重叠的版式规则
- 本地 Qwen 配音分配
- Remotion composition 接入
- 成片渲染与封面图输出

## 项目包含内容

- [SKILL.md](./SKILL.md)：实际给 Codex 使用的 skill
- [agents/openai.yaml](./agents/openai.yaml)：Codex UI 元数据
- [references](./references)：模板、版式规则、QA 清单、TTS manifest 模板、声线说明
- [scripts/scaffold_video_job.py](./scripts/scaffold_video_job.py)：生成新视频规格目录的脚手架脚本
- [scripts/install_to_codex.sh](./scripts/install_to_codex.sh)：把这个项目安装到 `~/.codex/skills`

## 默认配置

- 支持语言：`en`、`zh`
- 中文默认声线：`Serena`
- 英文默认声线：`Aiden`
- 默认 Qwen 模型：`Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`
- 默认视频格式：`16:9`

## 1. 安装 skill 到 Codex

### 方式 A：使用安装脚本

```bash
cd "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio"
./scripts/install_to_codex.sh
```

脚本会把项目安装到：

```bash
~/.codex/skills/remotion-video-builder
```

### 方式 B：手动复制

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

安装完成后，就可以在 Codex 里这样调用：

```text
$remotion-video-builder 帮我做一个 60 秒英文 Remotion 视频，介绍我的开源工具，并使用 Qwen TTS。
```

## 2. 安装本地 Qwen 音频模型

如果你希望这个 skill 本地生成旁白音频，就需要先准备好 Qwen TTS 环境。

### 推荐安装方式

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

如果你已经把 `Qwen3-TTS` clone 到别的目录，只需要把示例路径替换成你的实际路径即可。

第一次生成语音时，会自动下载这个模型权重：

- `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`

### 可选：提前手动下载模型权重

```bash
. .venv312/bin/activate
pip install -U "huggingface_hub[cli]"
huggingface-cli download Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice \
  --local-dir ./Qwen3-TTS-12Hz-0.6B-CustomVoice
```

### Apple Silicon / CPU 说明

如果本机没有合适的 GPU 或 `flash-attn` 环境，也可以直接用 CPU 推理。速度会慢一些，但对于短视频旁白来说通常是可用且稳定的。在较小内存的 Apple Silicon 机器上，CPU 往往反而更稳。

## 3. 验证 Qwen 是否安装成功

在 Qwen 项目目录里运行：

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

如果输出了 speaker 列表，就说明这个 skill 需要的本地语音模型已经准备好了。

## 4. 生成一个新视频任务模板

可以先用脚手架脚本生成一个可编辑的规格目录：

```bash
python3 "/Users/yaochang/Documents/Codex/projects/Remotion Video Builder with QWEN Audio/scripts/scaffold_video_job.py" \
  --output /absolute/path/to/spec-folder \
  --language zh \
  --title "我的视频标题" \
  --role narrator:Serena \
  --role guest:Dylan
```

会生成：

- `brief.md`
- `storyboard.md`
- `tts-manifest.json`
- `qa-checklist.md`

## 5. 在 Codex 里怎么使用这个 skill

示例：

```text
$remotion-video-builder 帮我做一个 45 秒中文 Remotion 视频，介绍我的产品，用 Serena 配音，带字幕，并输出 16:9 和 4:3 两张封面。
```

```text
$remotion-video-builder make a bilingual developer video for GitHub, use Aiden for narrator and Ryan for guest, and keep the visuals clean and terminal-inspired.
```

## 6. 这个 skill 默认会坚持的规则

- 字幕和主内容不能重叠
- 所有文字和图形都要遵守安全区
- 旁白要短句化，便于 TTS 自然发声
- 每个 scene 只承载一个主要信息点
- 画面节奏优先跟随音频时长
- 支持多角色配音

## 默认声线

- 中文默认：`Serena`
- 英文默认：`Aiden`

用户可以覆盖默认声线；如果视频里有多个角色，也可以为不同角色分配不同声线。

## 作者信息

- 作者：`JohnYao007`
- 机构：`Vue Tech Pte. Ltd.`
- 地区：`Singapore`
- 许可证：`Apache-2.0`
