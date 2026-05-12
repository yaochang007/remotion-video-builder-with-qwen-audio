#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


VOICE_DEFAULTS = {
    "zh": "Serena",
    "en": "Aiden",
}

PERSONA_DEFAULTS = {
    "zh": "语气冷静、清晰、专业。像独立开发者在分享自己做过的项目。节奏自然，不夸张。",
    "en": "Speak clearly and naturally. Sound calm, practical, and technically confident. Keep the pacing moderate.",
}

LANGUAGE_NAMES = {
    "zh": "Chinese",
    "en": "English",
}


def parse_role(raw_role: str, language: str) -> dict[str, str]:
    if ":" in raw_role:
        name, voice = raw_role.split(":", 1)
        name = name.strip()
        voice = voice.strip()
    else:
        name = raw_role.strip()
        voice = VOICE_DEFAULTS[language]

    if not name:
        raise ValueError(f"Invalid role '{raw_role}': role name is empty.")
    if not voice:
        raise ValueError(f"Invalid role '{raw_role}': voice name is empty.")

    return {
        "name": name,
        "voice": voice,
        "persona": PERSONA_DEFAULTS[language],
    }


def build_brief(title: str, language: str, duration_target: str, roles: list[dict[str, str]]) -> str:
    default_voice = VOICE_DEFAULTS[language]
    role_lines = "\n".join(f"  - {role['name']}: {role['voice']}" for role in roles)
    return f"""# Video Brief

## Core
- Language: `{language}`
- Duration target: {duration_target}
- Topic: {title}
- Goal:
- Audience:

## Story Direction
- Desired takeaway:
- Tone:
- Style notes:
- Must-include points:
- Avoid:

## Assets
- Logo:
- Repo / URL:
- Screenshots:
- Code snippets:
- Diagrams:
- Cover image needed: `yes/no`

## Audio
- Voice provider: `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`
- Default voice: `{default_voice}`
- Roles:
{role_lines}
- Background music: `none / optional / required`

## Deliverables
- Final narration script: `yes`
- Storyboard: `yes`
- Scene audio files + manifest: `yes`
- Remotion composition: `yes`
- Final render: `yes`
- Title covers: `16:9 / 4:3 / none`
"""


def build_storyboard(title: str, language: str, composition_name: str, roles: list[dict[str, str]]) -> str:
    speaker = roles[0]["name"]
    return f"""# Storyboard

## Project
- Title: {title}
- Language: {language}
- Duration target:
- Primary composition name: {composition_name}

## Scene 01
- Goal:
- On-screen text:
- Narration:
- Subtitle:
- Visual direction:
- Motion / transition:
- Speaker: {speaker}
- Target duration:

## Scene 02
- Goal:
- On-screen text:
- Narration:
- Subtitle:
- Visual direction:
- Motion / transition:
- Speaker: {speaker}
- Target duration:

## Scene 03
- Goal:
- On-screen text:
- Narration:
- Subtitle:
- Visual direction:
- Motion / transition:
- Speaker: {speaker}
- Target duration:

Repeat for as many scenes as needed. Keep one dominant idea per scene.
"""


def build_manifest(project_slug: str, language: str, roles: list[dict[str, str]]) -> dict[str, object]:
    speaker = roles[0]["name"]
    return {
        "provider": "qwen3-tts",
        "model": "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice",
        "language": LANGUAGE_NAMES[language],
        "defaultVoice": VOICE_DEFAULTS[language],
        "roles": roles,
        "scenes": [
            {
                "id": "01-hook",
                "speaker": speaker,
                "text": "",
                "subtitle": "",
                "durationTargetSeconds": 0,
                "file": f"public/voiceover/{project_slug}/01-hook.wav",
            },
            {
                "id": "02-main",
                "speaker": speaker,
                "text": "",
                "subtitle": "",
                "durationTargetSeconds": 0,
                "file": f"public/voiceover/{project_slug}/02-main.wav",
            },
            {
                "id": "03-close",
                "speaker": speaker,
                "text": "",
                "subtitle": "",
                "durationTargetSeconds": 0,
                "file": f"public/voiceover/{project_slug}/03-close.wav",
            },
        ],
    }


def build_qa_checklist() -> str:
    return """# QA Checklist

## Story
- Each scene has one dominant idea
- Hook appears early
- The script still works without music

## Audio
- Every scene has a speaker
- Voice choices match language and role
- TTS pacing sounds natural
- Subtitle phrasing matches spoken phrasing

## Layout
- No overlap between subtitles and core content
- No text outside the safe area
- No overcrowded frame

## Render
- Audio is wired into the composition
- Duration matches narration
- Covers are readable at a glance
"""


def slugify(value: str) -> str:
    cleaned = "".join(ch.lower() if ch.isalnum() else "-" for ch in value)
    parts = [part for part in cleaned.split("-") if part]
    return "-".join(parts) or "video-project"


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a Remotion video spec folder.")
    parser.add_argument("--output", required=True, help="Output folder for generated spec files.")
    parser.add_argument("--language", choices=("en", "zh"), required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--duration-target", default="45-60s")
    parser.add_argument(
        "--role",
        action="append",
        default=[],
        help="Role in name or name:voice format. Repeat for multiple roles.",
    )
    args = parser.parse_args()

    output_dir = Path(args.output).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    roles = [parse_role(role, args.language) for role in args.role] if args.role else [
        parse_role("narrator", args.language)
    ]
    project_slug = slugify(args.title)
    composition_name = "".join(word.capitalize() for word in project_slug.split("-"))

    (output_dir / "brief.md").write_text(
        build_brief(args.title, args.language, args.duration_target, roles),
        encoding="utf-8",
    )
    (output_dir / "storyboard.md").write_text(
        build_storyboard(args.title, args.language, composition_name, roles),
        encoding="utf-8",
    )
    (output_dir / "tts-manifest.json").write_text(
        json.dumps(build_manifest(project_slug, args.language, roles), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (output_dir / "qa-checklist.md").write_text(build_qa_checklist(), encoding="utf-8")

    print(f"Created scaffold in {output_dir}")


if __name__ == "__main__":
    main()
