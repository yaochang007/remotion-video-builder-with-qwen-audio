---
name: remotion-video-builder
description: Build or update polished Remotion videos from a user brief in English or Chinese, with Qwen TTS voiceover, subtitle-safe layouts, optional multi-role casting, and optional 16:9 plus 4:3 cover images. Use for developer videos or any other topic when the user wants a reusable short-form video workflow rather than a fixed content style.
---

# Remotion Video Builder

Use this skill when the user wants a Remotion video produced from a brief, especially when the workflow should include bilingual writing, Qwen TTS, subtitles, and a clean publishable result.

This skill is topic-agnostic. Do not force a fixed story shape, aesthetic, or niche. The skill standardizes workflow and quality, not subject matter.

## Defaults

- Default format: `16:9` landscape Remotion composition
- Supported languages: `en`, `zh`
- Default Chinese voice: `Serena`
- Default English voice: `Aiden`
- Default TTS model: `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`
- Default outputs:
  - final narration script
  - scene storyboard
  - scene-split audio files plus manifest
  - Remotion composition wired to the audio
  - final render
  - optional `16:9` and `4:3` title covers

If the user provides no style notes, aim for a modern, clean, developer-friendly visual language with strong hierarchy, restrained motion, and text-first clarity.

## Non-Negotiable Layout Rules

Read [references/layout-rules.md](references/layout-rules.md) before touching composition layout.

These rules are mandatory:

- Reserve a dedicated subtitle lane. Do not let captions sit on top of core content.
- Keep all titles, body text, labels, code windows, logos, and diagrams inside the safe area.
- Split scenes instead of overfilling a frame. Do not compress text until it becomes dense.
- Keep subtitle timing aligned to spoken phrases, not arbitrary animation beats.
- If a frame feels crowded, reduce content before reducing readability.

## Workflow

### 1. Normalize the brief

Start from the user brief. Infer reasonable defaults when safe, then state assumptions.

Collect or infer:

- `language`: `en` or `zh`
- `duration_target`
- `topic` and `goal`
- `audience`
- `assets`: logo, screenshots, repo, diagrams, brand elements, cover needs
- `roles`: optional; a single narrator is the default
- `style_notes`: optional

Use [references/brief-template.md](references/brief-template.md) if you need a structured brief.

### 2. Lock the story before visuals

Create the narrative plan first:

- concise hook
- problem or context
- insight, process, or value
- solution or walkthrough
- close or CTA

The structure can vary, but every scene should carry one dominant idea.

Draft the narration in short, speakable phrases with deliberate pause points. Prefer crisp sentences over paragraph-like copy.

Use [references/storyboard-template.md](references/storyboard-template.md) while planning.

### 3. Cast voices

Use [references/voice-casting.md](references/voice-casting.md) before assigning voices.

Voice rules:

- Single-role videos use the language default unless the user overrides it.
- Multi-role videos should assign distinct voices by role.
- If the user asks for multiple roles but does not pick voices, propose a sensible mapping and implement it.
- Keep persona directions calm, clear, and specific. Avoid exaggerated delivery instructions.

### 4. Build the TTS manifest

Create scene-split audio inputs, not one giant monologue.

Each scene should define:

- `id`
- `speaker`
- `text`
- `subtitle`
- target duration or pacing note
- output file path

Use [references/tts-manifest-template.json](references/tts-manifest-template.json).

If helper scaffolding is useful, run:

```bash
python3 ~/.codex/skills/remotion-video-builder/scripts/scaffold_video_job.py \
  --output /absolute/path/to/spec-folder \
  --language zh \
  --title "Project title"
```

Add `--role role_name[:voice]` multiple times for multi-role projects.

### 5. Build the composition

When editing or creating the Remotion composition:

- make audio duration drive the scene duration whenever practical
- bake captions into the visual system, not as an afterthought
- prefer strong layout primitives: title area, content panel, caption lane, metadata strip
- use motion to guide attention, not to decorate empty ideas
- keep the composition reusable by isolating scene config from presentational components

For multilingual work:

- Chinese usually needs fewer characters but more line-height
- English usually needs stricter line wrapping and subtitle splitting
- Adjust font choices and spacing per language rather than forcing one layout token set

### 6. Render and check

Before you call the video done, run the checklist in [references/qa-checklist.md](references/qa-checklist.md).

At minimum verify:

- no caption/content overlap
- no off-safe-area text
- no scene with more than one main idea
- no obvious audio/visual desync
- no unreadable title cover

## Cover Image Rules

If the user asks for title covers:

- default outputs are `16:9` and `4:3`
- make the main keyword the largest visual element
- keep subtitle and logo secondary
- avoid poster clutter; the cover should read in under one second

## Notes on Existing Project Assets

When working inside an existing Remotion repo, prefer adapting the current design system and helper scripts instead of rebuilding everything from scratch.

If the repo already has Qwen TTS scripts, reuse them and only generalize what is necessary for the current video.
