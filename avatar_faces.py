# avatar_faces.py
"""
Chooses which face the avatar uses, based on the patient's GENDER and AGE BAND.

By default each (gender, age band) bucket gets its OWN photoreal face generated
on-the-fly by Pollinations.ai — the image URL itself renders the face, so there
is nothing to host and no API key needed. Faces are deterministic (fixed seed per
bucket) so a given demographic always looks the same.

Resolution order for a given (gender, age):
  1. Environment override for that bucket   (e.g. DID_FACE_FEMALE_61_70)
  2. FACE_MAP entry for that bucket          (edit the dict below)
  3. Generated Pollinations face for the bucket   (default; USE_GENERATED_FACES)
  4. Gender default / global default         (DID_SOURCE_IMAGE_*)

To pin a nicer/age-accurate face for a bucket, set its DID_FACE_* env var or a
FACE_MAP entry to a D-ID Studio portrait URL — that overrides the generated one.
"""

import os
from urllib.parse import quote

from config import (
    DID_SOURCE_IMAGE,
    DID_SOURCE_IMAGE_FEMALE,
    DID_SOURCE_IMAGE_MALE,
    USE_GENERATED_FACES,
    POLLINATIONS_TOKEN,
    FACES_BASE_URL,
)

AGE_BANDS = ["18-30", "31-40", "41-50", "51-60", "61-70", "70+"]

_AGE_PHRASE = {
    "18-30": "in their early 20s",
    "31-40": "in their mid 30s",
    "41-50": "in their mid 40s",
    "51-60": "in their mid 50s",
    "61-70": "in their mid 60s",
    "70+": "in their late 70s",
}

# Fixed seed per bucket -> a stable, distinct generated face for each demographic.
# Change a seed if a particular face looks off; the URL (and face) will change.
FACE_SEEDS = {
    ("female", "18-30"): 1101, ("male", "18-30"): 2101,
    ("female", "31-40"): 1102, ("male", "31-40"): 2102,
    ("female", "41-50"): 1103, ("male", "41-50"): 2103,
    ("female", "51-60"): 1104, ("male", "51-60"): 2104,
    ("female", "61-70"): 1105, ("male", "61-70"): 2105,
    ("female", "70+"):   1106, ("male", "70+"):   2106,
}


def age_to_band(age):
    try:
        a = int(age)
    except (TypeError, ValueError):
        return None
    if a <= 30:
        return "18-30"
    if a <= 40:
        return "31-40"
    if a <= 50:
        return "41-50"
    if a <= 60:
        return "51-60"
    if a <= 70:
        return "61-70"
    return "70+"


def normalize_band(age_group, age):
    if age_group in AGE_BANDS:
        return age_group
    return age_to_band(age)


def _band_slug(band):
    """Filesystem/URL-safe band name, e.g. '70+' -> '70plus'."""
    return band.replace("+", "plus")


def pollinations_face_url(gender, band, seed=None):
    """Build a deterministic Pollinations image URL for one (gender, band)."""
    who = "woman" if str(gender).lower() == "female" else "man"
    phrase = _AGE_PHRASE.get(band, "")
    prompt = (
        f"realistic head and shoulders portrait photograph of a {who} {phrase}, "
        "neutral friendly expression, plain light grey background, soft studio "
        "lighting, looking straight at the camera, centered, passport style, "
        "photorealistic, high detail"
    )
    if seed is None:
        seed = FACE_SEEDS.get((str(gender).lower(), band), 1)
    url = (
        "https://image.pollinations.ai/prompt/"
        + quote(prompt)
        + f"?width=512&height=512&seed={seed}&model=flux&nologo=true"
    )
    if POLLINATIONS_TOKEN:
        url += f"&token={POLLINATIONS_TOKEN}"
    return url


def _env_key(gender, band):
    suffix = band.replace("-", "_").replace("+", "P")
    return "DID_FACE_%s_%s" % (gender.upper(), suffix)


def get_face(gender="female", age=None, age_group=None):
    """Return the best source-face URL for this patient's gender + age band.

    Guaranteed to return a URL D-ID will accept (ends .jpg/.jpeg/.png). If the
    resolved candidate isn't a direct image file (e.g. a live-generated URL that
    hasn't been uploaded to D-ID yet), this falls back to the safe default instead
    of returning something that will fail at render time.
    """
    g = str(gender).lower()
    if g not in ("male", "female"):
        g = "female"

    band = normalize_band(age_group, age)
    gender_default = DID_SOURCE_IMAGE_MALE if g == "male" else DID_SOURCE_IMAGE_FEMALE
    fallback = gender_default or DID_SOURCE_IMAGE

    candidate = None
    if band:
        # 1) explicit env override for the exact bucket
        candidate = os.getenv(_env_key(g, band))
        # 2) explicit code map for the exact bucket
        if not candidate:
            candidate = FACE_MAP.get(g, {}).get(band)
        # 3) pre-downloaded faces hosted at FACES_BASE_URL (most reliable)
        if not candidate and FACES_BASE_URL:
            candidate = f"{FACES_BASE_URL.rstrip('/')}/{g}_{_band_slug(band)}.jpg"
        # 4) generated, demographic-specific face
        if not candidate and USE_GENERATED_FACES:
            candidate = pollinations_face_url(g, band)

    if candidate and _is_valid_image_url(candidate):
        return candidate
    return fallback


def _is_valid_image_url(url):
    """D-ID only accepts source URLs ending in .jpg/.jpeg/.png."""
    try:
        from urllib.parse import urlparse
        return urlparse(url).path.lower().endswith((".jpg", ".jpeg", ".png"))
    except Exception:
        return False


def describe_bucket(gender, age=None, age_group=None):
    g = "Male" if str(gender).lower() == "male" else "Female"
    band = normalize_band(age_group, age)
    return ("%s · %s" % (g, band)) if band else g


# Explicit per-bucket overrides. Leave "" to use the generated face.
# Put a D-ID Studio portrait URL here (or in DID_FACE_* env) to pin a bucket.
FACE_MAP = {
    "female": {b: "" for b in AGE_BANDS},
    "male": {b: "" for b in AGE_BANDS},
}