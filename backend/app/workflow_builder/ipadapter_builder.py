from app.workflow_builder.workflow_builder import WorkflowBuilder
from app.workflow_builder.ipadapter_module import add_ipadapter


builder = WorkflowBuilder(
    "app/workflows/creatoros_realvisxl_v5_ipadapter_api.json"
)

builder = add_ipadapter(builder)

builder.save(
    "app/workflows/generated_ipadapter_workflow.json"
)

print("Workflow generated successfully.")
