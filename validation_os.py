#!/usr/bin/env python3
"""
Validation OS — API Launcher
Runs the Validation Planner (Agent 0) via the Anthropic API directly,
with all knowledge files, templates, playbooks, and instructions loaded as context.

Setup:
    pip install anthropic
    export ANTHROPIC_API_KEY=your_key_here

Usage:
    python validation_os.py                  # Interactive session
    python validation_os.py --model opus     # Use Opus (slower, smarter)
    python validation_os.py --model sonnet   # Use Sonnet (faster, cheaper — default)
    python validation_os.py --check          # Verify all files are present
"""

import os
import sys
import glob
import argparse
from pathlib import Path

try:
    from anthropic import Anthropic
except ImportError:
    print("Error: anthropic SDK not installed.")
    print("Run: pip install anthropic")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

MODELS = {
    "sonnet": "claude-sonnet-4-6",
    "opus": "claude-opus-4-6",
}

PROJECT_ROOT = Path(__file__).resolve().parent

# Files to load as system context (order matters — CLAUDE.md first)
SYSTEM_FILES = [
    "CLAUDE.md",
    "skills/validation-planner/SKILL.md",
]

KNOWLEDGE_FILES = sorted(glob.glob(str(PROJECT_ROOT / "knowledge" / "*.md")))
TEMPLATE_FILES = sorted(glob.glob(str(PROJECT_ROOT / "templates" / "validate-*.md")))
PLAYBOOK_FILES = sorted(glob.glob(str(PROJECT_ROOT / "playbooks" / "*.md")))

OPTIONAL_FILES = [
    "ARCHITECTURE.md",
    "capabilities/registry.yaml",
]


# ---------------------------------------------------------------------------
# File loading
# ---------------------------------------------------------------------------

def load_file(filepath: str) -> str | None:
    path = Path(filepath)
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    if path.exists():
        return path.read_text(encoding="utf-8")
    return None


def build_system_prompt() -> str:
    sections = []

    # Core instruction files
    for filepath in SYSTEM_FILES:
        content = load_file(filepath)
        if content:
            sections.append(f"{'=' * 60}\n# FILE: {filepath}\n{'=' * 60}\n\n{content}")
        else:
            print(f"⚠️  WARNING: Required file not found: {filepath}")
            print(f"   Expected at: {PROJECT_ROOT / filepath}")

    # Knowledge files
    if KNOWLEDGE_FILES:
        sections.append(f"\n{'=' * 60}\n# KNOWLEDGE FILES\n{'=' * 60}\n")
        for filepath in KNOWLEDGE_FILES:
            content = load_file(filepath)
            if content:
                name = Path(filepath).name
                sections.append(f"\n--- {name} ---\n\n{content}")
    else:
        print("⚠️  WARNING: No knowledge files found in knowledge/")

    # Validation templates
    if TEMPLATE_FILES:
        sections.append(f"\n{'=' * 60}\n# VALIDATION TEMPLATES (internal reference — never show to client)\n{'=' * 60}\n")
        for filepath in TEMPLATE_FILES:
            content = load_file(filepath)
            if content:
                name = Path(filepath).name
                sections.append(f"\n--- {name} ---\n\n{content}")
    else:
        print("⚠️  WARNING: No validation templates found in templates/")

    # Playbooks
    if PLAYBOOK_FILES:
        sections.append(f"\n{'=' * 60}\n# PLAYBOOKS (reference for step-by-step guidance)\n{'=' * 60}\n")
        for filepath in PLAYBOOK_FILES:
            content = load_file(filepath)
            if content:
                name = Path(filepath).name
                sections.append(f"\n--- {name} ---\n\n{content}")
    else:
        print("⚠️  WARNING: No playbooks found in playbooks/")

    # Optional files
    for filepath in OPTIONAL_FILES:
        content = load_file(filepath)
        if content:
            sections.append(f"\n{'=' * 60}\n# FILE: {filepath}\n{'=' * 60}\n\n{content}")

    full_prompt = "\n".join(sections)
    approx_tokens = len(full_prompt) // 4
    print(f"📋 System prompt loaded: ~{approx_tokens:,} tokens from {len(sections)} sections")

    return full_prompt


# ---------------------------------------------------------------------------
# Conversation loop
# ---------------------------------------------------------------------------

def run_conversation(model_key: str = "sonnet"):
    model = MODELS.get(model_key, MODELS["sonnet"])
    print(f"\n🧪 Validation OS — Idea Validation Planner")
    print(f"   Model: {model}")
    print(f"   Project: {PROJECT_ROOT}")
    print(f"   Type 'exit' or 'quit' to end. Type 'reset' to start over.\n")

    client = Anthropic()
    system_prompt = build_system_prompt()
    messages = []

    print(f"\n{'─' * 60}")
    print("Ready. Describe your idea or say 'esto es un test' to test the system.")
    print(f"{'─' * 60}\n")

    while True:
        try:
            user_input = input("\n🧑 You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nSession ended.")
            break

        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit", "salir"):
            print("\nSession ended.")
            break

        if user_input.lower() == "reset":
            messages = []
            print("\n🔄 Conversation reset. Start fresh.\n")
            continue

        messages.append({"role": "user", "content": user_input})

        print(f"\n🧪 Validation OS:\n")
        full_response = ""

        try:
            with client.messages.stream(
                model=model,
                max_tokens=16384,
                system=system_prompt,
                messages=messages,
            ) as stream:
                for text in stream.text_stream:
                    print(text, end="", flush=True)
                    full_response += text

            print("\n")

        except Exception as e:
            print(f"\n❌ API Error: {e}\n")
            messages.pop()
            continue

        messages.append({"role": "assistant", "content": full_response})

        usage = stream.get_final_message().usage
        if usage:
            print(f"   [{usage.input_tokens:,} in / {usage.output_tokens:,} out tokens]")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Validation OS — Idea Validation Planner launcher"
    )
    parser.add_argument(
        "--model",
        choices=["sonnet", "opus"],
        default="sonnet",
        help="Model to use (default: sonnet)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check that all project files are present, then exit",
    )

    args = parser.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ ANTHROPIC_API_KEY environment variable not set.")
        print("   Get your key at: https://console.anthropic.com/settings/keys")
        print("   Then run: export ANTHROPIC_API_KEY=your_key_here")
        sys.exit(1)

    if args.check:
        print(f"📁 Project root: {PROJECT_ROOT}\n")
        all_good = True

        print("Core files:")
        for filepath in SYSTEM_FILES:
            path = PROJECT_ROOT / filepath
            status = "✅" if path.exists() else "❌ MISSING"
            if not path.exists():
                all_good = False
            print(f"  {status}  {filepath}")

        print("\nKnowledge files:")
        if KNOWLEDGE_FILES:
            for filepath in KNOWLEDGE_FILES:
                name = Path(filepath).name
                print(f"  ✅  knowledge/{name}")
        else:
            print("  ❌ MISSING  knowledge/*.md")
            all_good = False

        print("\nValidation templates:")
        if TEMPLATE_FILES:
            for filepath in TEMPLATE_FILES:
                name = Path(filepath).name
                print(f"  ✅  templates/{name}")
        else:
            print("  ❌ MISSING  templates/validate-*.md")
            all_good = False

        print("\nPlaybooks:")
        if PLAYBOOK_FILES:
            for filepath in PLAYBOOK_FILES:
                name = Path(filepath).name
                print(f"  ✅  playbooks/{name}")
        else:
            print("  ❌ MISSING  playbooks/*.md")
            all_good = False

        print("\nOptional files:")
        for filepath in OPTIONAL_FILES:
            path = PROJECT_ROOT / filepath
            status = "✅" if path.exists() else "⚠️  optional"
            print(f"  {status}  {filepath}")

        print()
        if all_good:
            print("✅ All required files present. Ready to run.")
        else:
            print("❌ Some required files are missing. Fix before running.")

        sys.exit(0 if all_good else 1)

    run_conversation(model_key=args.model)


if __name__ == "__main__":
    main()
