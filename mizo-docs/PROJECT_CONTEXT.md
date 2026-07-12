# Creator OS - Project Context

Last Updated: 2026-07-12

---

# Vision

Creator OS is a fully autonomous AI content operating system capable of:

- Researching trending topics
- Planning content strategy
- Writing scripts
- Generating images
- Generating videos
- Creating thumbnails
- Producing voiceovers
- Editing videos
- Publishing content
- Tracking analytics
- Improving future content automatically

The long-term goal is a modular, production-grade AI creator platform that can run with minimal human intervention.

---

# Tech Stack

## LLM

- Ollama
- Qwen2.5 7B (local)

## Backend

- Python
- FastAPI

## Image Generation

- ComfyUI

Models installed:

- RealVisXL V5
- JuggernautXL v9
- SDXL Turbo
- FaceDetailer
- Impact Pack
- IPAdapter Plus
- CLIP Vision ViT-H

Reference conditioning:

- ip-adapter-plus_sdxl_vit-h

---

# Project Structure

CreatorOS-003/

backend/
app/
agents/
api/
core/
pipelines/
prompt_engine/
services/
workflow_builder/
workflows/

storage/
reference_images/
niches/
video/

services/
ComfyUI/

---

# Architecture

The backend does NOT manually drive ComfyUI.

Instead:

Python
↓

Workflow Builder

↓

Workflow JSON

↓

ComfyUI HTTP API

↓

Generated Images

↓

Creator OS Pipeline

Everything should remain API-driven.

---

# Current Status

Infrastructure complete:

- Local LLM
- ComfyUI
- API communication
- SDXL checkpoints
- FaceDetailer
- Impact Pack
- IPAdapter Plus
- CLIP Vision

Current blocker resolved:

The previous CLIP Vision model was a 15-byte placeholder.

It has now been replaced with the correct 2.4 GB model.

Next task:

Verify IPAdapter workflow loads successfully.

After verification:

1. Export workflow JSON.
2. Integrate IPAdapter into workflow builder.
3. Add reference image support.
4. Add IPAdapter strength parameter.
5. Resume Creator OS automation pipeline.

---

# Development Principles

- Build reusable services.
- Never duplicate logic.
- Keep ComfyUI stateless.
- All workflows generated from code.
- Every feature callable through the backend API.
- One responsibility per module.
- Production-ready architecture over quick hacks.

---

# Preferred Workflow

The user prefers:

- Copy-pasteable terminal commands.
- One task at a time.
- Minimal explanation.
- Verify each milestone before continuing.

---

# Important Models

Image:

- RealVisXL
- JuggernautXL
- SDXL Turbo

IPAdapter:

- ip-adapter-plus_sdxl_vit-h

CLIP Vision:

- CLIP-ViT-H-14-laion2B-s32B-b79K

Face Detection:

- face_yolov8m.pt

---

# Immediate Next Step

Verify the ComfyUI IPAdapter workflow.

Only after successful image generation should backend integration continue.
