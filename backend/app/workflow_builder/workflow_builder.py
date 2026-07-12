import json
from copy import deepcopy


class WorkflowBuilder:

    def __init__(self, workflow_path):
        with open(workflow_path, "r") as f:
            self.workflow = json.load(f)

    def get(self):
        return self.workflow

    def save(self, output_path):
        with open(output_path, "w") as f:
            json.dump(
                self.workflow,
                f,
                indent=2,
            )

    def add_node(self, node_id, class_type, inputs):
        self.workflow[str(node_id)] = {
            "class_type": class_type,
            "inputs": deepcopy(inputs),
        }

    def set_input(self, node_id, key, value):
        self.workflow[str(node_id)]["inputs"][key] = value

    def connect(self, node_id, input_name, source_node, output_index=0):
        self.workflow[str(node_id)]["inputs"][input_name] = [
            str(source_node),
            output_index,
        ]

    def next_node_id(self):
        return max(int(k) for k in self.workflow.keys()) + 1

    def remove_node(self, node_id):
        self.workflow.pop(str(node_id), None)
