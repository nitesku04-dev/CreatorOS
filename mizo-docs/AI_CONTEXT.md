# Creator OS - AI Context

Last Updated: 2026-07-12

---

# Vision

Creator OS is a modular AI content operating system that automates the complete creator workflow:

Research
→ Planning
→ Script Writing
→ Image Generation
→ Video Generation
→ Voiceover
→ Editing
→ Publishing
→ Analytics
→ Continuous Improvement

The system should remain modular, configurable, and production-ready.

---

# Current Status

## Backend

Status: Working

FastAPI successfully communicates with ComfyUI through the HTTP API.

Verified:

✔ API endpoint
✔ Workflow loading
✔ Prompt injection
✔ Seed injection
✔ Image generation
✔ Image retrieval

Example endpoint:

GET /image/?prompt=...

Returns:

{
    "status": "queued",
    "result": "../storage/images/CreatorOS_xxxxx.png"
}

---

# Current Image Pipeline

FastAPI

↓

image_agent.py

↓

Load Workflow JSON

↓

Inject runtime values

- positive prompt
- negative prompt
- random seed

↓

queue_prompt()

↓

ComfyUI HTTP API

↓

wait_for_image()

↓

storage/images

---

# Existing Configuration System

Configuration lives in:

backend/storage/config/

Current configs:

- workflow.json
- model.json
- generation.json
- project.json
- lora.json
- reference_image.json

Additional assets:

storage/

- cameras/
- characters/
- niches/

---

# Important Observation

The configuration system exists but is only partially integrated.

Current image_agent.py directly loads:

app/workflows/creatoros_realvisxl_v3_api.json

and manually edits node values.

It currently ignores:

- workflow.json
- model.json
- generation.json
- lora.json
- reference_image.json

These configs are intended for the future architecture.

---

# Workflow Architecture Goal

Target architecture:

API

↓

Image Agent

↓

Config Loader

↓

Workflow Builder

↓

Workflow JSON

↓

ComfyUI

↓

Generated Image

The backend should never manually construct images.

It should only generate workflow JSON and submit it to ComfyUI.

---

# Workflow Builder

Two versions currently exist.

Old:

Simple builder with hardcoded node IDs.

New:

Generic WorkflowBuilder supporting:

- load workflow
- set input
- connect nodes
- add nodes
- remove nodes
- save workflow

Future work should extend the generic builder instead of creating additional builders.

---

# Current Models

Installed checkpoints:

- RealVisXL V5
- JuggernautXL v9
- SDXL Turbo

Installed nodes:

- FaceDetailer
- Impact Pack
- IPAdapter Plus

Installed CLIP Vision:

CLIP-ViT-H-14-laion2B-s32B-b79K

Installed IPAdapter:

ip-adapter-plus_sdxl_vit-h

---

# Current Configuration

Workflow:

creatoros_realvisxl_v2

Checkpoint:

RealVisXL_V5.0_fp16.safetensors

Sampler:

dpmpp_2m

Scheduler:

karras

Steps:

30

CFG:

6.5

Reference Image:

Disabled

LoRA:

Disabled

---

# Design Principles

Always:

- keep ComfyUI stateless
- keep backend modular
- configuration over hardcoding
- reusable services
- one responsibility per module
- API-first architecture
- production-ready design

Avoid:

- duplicated workflow logic
- hardcoded configuration
- business logic inside API routes

---

# Development Workflow

Preferred workflow:

1. One task at a time
2. Verify every milestone
3. Use copy-paste terminal commands
4. Make small reversible changes
5. Test after every change

---

# Next Major Refactor

Refactor image generation so that ImageAgent loads configuration from:

workflow.json

↓

model.json

↓

generation.json

↓

lora.json

↓

reference_image.json

↓

WorkflowBuilder

↓

Workflow JSON

↓

ComfyUI

This removes hardcoded workflow paths and node configuration from ImageAgent.

---

# Long-Term Goal

Every image workflow (RealVisXL, IPAdapter, FaceDetailer, LoRA, future SDXL workflows) should be interchangeable through configuration only, without modifying Python business logic.