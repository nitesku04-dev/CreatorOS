class WorkflowModules:

    def __init__(self, builder):
        self.builder = builder

    def enable_lora(self):
        print("LoRA module ready")

    def enable_ipadapter(self):
        print("IPAdapter module ready")

    def enable_face_detailer(self):
        print("FaceDetailer module ready")

    def enable_upscaler(self):
        print("Upscaler module ready")

    def enable_hires_fix(self):
        print("HiRes Fix module ready")
