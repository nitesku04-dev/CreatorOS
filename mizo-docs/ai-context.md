# CreatorOS AI Context

Last Updated: 2026-07-12

## Vision

Local-first autonomous AI content operating system.

Pipeline

Research
→ Script
→ Scene Planning
→ Prompt Enhancement
→ Image Generation
→ Video
→ Publishing
→ Analytics

---

## Architecture

FastAPI
↓
Agents
↓
Project Pipeline
↓
Workflow JSON
↓
ComfyUI HTTP API
↓
Generated Assets

ComfyUI is stateless.

Python owns orchestration.

Workflow JSON is currently the interface between backend and ComfyUI.

---

## Current Status

Working

✓ Research
✓ Script
✓ Scene Planner
✓ Image Generation
✓ Manifest
✓ Project Pipeline

Current image workflow

creatoros_realvisxl_v3_api.json

Current image agent

backend/app/agents/image_agent.py

Current model

RealVisXL V5

---

## Important Rules

• Configuration over hardcoded values.

• Never hardcode ComfyUI node ids without verifying exported workflow.

• Manifest must support partial project generation.

• Verify every milestone end-to-end.

• Prefer reusable modules over workflow-specific hacks.

---

## Current Priority

Restore WorkflowBuilder as the source of truth for workflow generation, then integrate IPAdapter, FaceDetailer, LoRA, and Reference Images.
