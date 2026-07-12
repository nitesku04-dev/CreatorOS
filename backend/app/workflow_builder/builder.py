import json
from pathlib import Path

BASE_WORKFLOW = Path("app/workflows/creatoros_realvisxl_v2.json")


class WorkflowBuilder:

    def __init__(self):

        self.workflow = json.loads(
            BASE_WORKFLOW.read_text()
        )

    def checkpoint(self, ckpt):

        self.workflow["1"]["inputs"]["ckpt_name"] = ckpt

        return self

    def positive(self, prompt):

        self.workflow["2"]["inputs"]["text"] = prompt

        return self

    def negative(self, prompt):

        self.workflow["3"]["inputs"]["text"] = prompt

        return self

    def seed(self, seed):

        self.workflow["5"]["inputs"]["seed"] = seed

        return self

    def steps(self, steps):

        self.workflow["5"]["inputs"]["steps"] = steps

        return self

    def cfg(self, cfg):

        self.workflow["5"]["inputs"]["cfg"] = cfg

        return self

    def sampler(self, sampler):

        self.workflow["5"]["inputs"]["sampler_name"] = sampler

        return self

    def scheduler(self, scheduler):

        self.workflow["5"]["inputs"]["scheduler"] = scheduler

        return self

    def build(self):

        return self.workflow
