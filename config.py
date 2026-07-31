import os
from dotenv import load_dotenv

load_dotenv()
# faces.env is the authoritative source for the DID_FACE_* URLs (override=True so a
# freshly populated faces.env always wins, even over stale shell env vars).
load_dotenv("faces.env", override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

MAX_QUESTIONS = 30
WHISPER_MODEL = "tiny"

# ---- D-ID photoreal talking-head avatar (Route B) ----
# Get a key from D-ID Studio. Leave DID_API_KEY empty to run without the avatar.
DID_API_KEY = os.getenv("DID_API_KEY", "")

# Source face(s) the avatar speaks with. Use SYNTHETIC or properly licensed faces
# only — never a real person's photo without consent (D-ID also rejects celebrities).
# The default below is D-ID's public sample image; override per gender in .env.
DID_SOURCE_IMAGE = os.getenv(
    "DID_SOURCE_IMAGE",
    "https://d-id-public-bucket.s3.us-west-2.amazonaws.com/alice.jpg",
)
DID_SOURCE_IMAGE_FEMALE = os.getenv("DID_SOURCE_IMAGE_FEMALE", DID_SOURCE_IMAGE)
DID_SOURCE_IMAGE_MALE = os.getenv("DID_SOURCE_IMAGE_MALE", DID_SOURCE_IMAGE)

# Auto-generate a distinct photoreal face per (gender, age band) via Pollinations.ai
# (no API key, no hosting). Set USE_GENERATED_FACES=false to fall back to the
# gender/global default images instead.
USE_GENERATED_FACES = os.getenv("USE_GENERATED_FACES", "true").lower() in ("1", "true", "yes")
# Optional: a Pollinations token (free, from auth.pollinations.ai) removes the
# free-tier watermark. Leave blank to use the anonymous tier.
POLLINATIONS_TOKEN = os.getenv("POLLINATIONS_TOKEN", "")

# Optional: base URL where you've hosted the pre-downloaded ./faces images
# (e.g. a GitHub raw path). If set, these are used instead of live generation —
# most reliable for demos. Files must be named like female_18-30.jpg, male_70plus.jpg.
FACES_BASE_URL = os.getenv("FACES_BASE_URL", "")