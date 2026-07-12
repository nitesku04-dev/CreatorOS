IMAGE_WIDTH = 1024
IMAGE_HEIGHT = 1792

SCENE_COUNT = 6
REEL_DURATION = 45

MODEL_NAME = "RealVisXL_V5.0_fp16.safetensors"

STEPS = 30
CFG = 7

SAMPLER = "dpmpp_2m"
SCHEDULER = "karras"

OUTPUT_PREFIX = "CreatorOS"

QUALITY_PROMPT = """
masterpiece,
best quality,
ultra realistic,
8k,
ultra detailed,
sharp focus,
professional photography,
premium commercial,
cinematic composition,
cinematic lighting,
natural skin texture,
realistic human anatomy,
35mm lens,
HDR,
perfect exposure,
color graded,
volumetric lighting
"""

NEGATIVE_PROMPT = """
worst quality,
low quality,
blurry,
low resolution,
cartoon,
anime,
cgi,
3d,
painting,
illustration,
text,
logo,
watermark,
ui,
extra fingers,
missing fingers,
fused fingers,
deformed fingers,
mutated hands,
bad hands,
poorly drawn hands,
multiple hands,
extra arms,
extra legs,
extra limbs,
bad anatomy,
deformed anatomy,
long neck,
twisted body,
duplicate person,
multiple people,
cropped body,
nude,
naked,
lingerie,
underwear,
nsfw
"""

SAFETY_PROMPT = """
fully clothed,
modest everyday clothing,
family friendly,
single person,
realistic human,
natural posture,
correct human anatomy,
realistic body proportions,
normal torso length,
normal leg length,
natural human silhouette
"""

