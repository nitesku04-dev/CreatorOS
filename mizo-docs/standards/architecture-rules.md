# Architecture Rules

Backend owns orchestration.

Workflow JSON is the interface to ComfyUI.

ComfyUI never contains business logic.

Business logic belongs in Python.

Configuration belongs in backend/storage/config.

Agents coordinate.

Services perform reusable work.

WorkflowBuilder generates workflows.

Exported workflows are temporary references, not permanent architecture.
