# did_provider.py
"""
Photoreal talking-head avatar via the D-ID API (Route B).

Designed to avoid the "timed out waiting to render" failure: instead of one
blocking call that gives up, the work is split so the app can create a job once
and then poll it across reruns.

  create_talk(...)  -> POST /talks, returns a talk_id (fast, no waiting)
  fetch_talk(...)   -> GET /talks/{id}, returns one status snapshot (no waiting)
  generate_talk_video(...) -> convenience blocking wrapper (used by scripts)

You supply your own key in .env as DID_API_KEY. This module never stores or
prints your key. Auth: D-ID Studio keys are used directly as the HTTP Basic
token; if you were given an "email:apikey" pair it is base64-encoded for you.
"""

import base64
import time
from urllib.parse import urlparse

import requests

DID_API_URL = "https://api.d-id.com"

# en-GB Microsoft neural voices, matched to the patient's gender.
VOICE_BY_GENDER = {
    "female": "en-GB-SoniaNeural",
    "male": "en-GB-RyanNeural",
}


def _basic_token(api_key: str) -> str:
    if ":" in api_key:
        try:
            return base64.b64encode(api_key.encode("utf-8")).decode("utf-8")
        except Exception:
            return api_key
    return api_key


def _headers(api_key: str) -> dict:
    return {
        "Authorization": f"Basic {_basic_token(api_key)}",
        "Content-Type": "application/json",
        "accept": "application/json",
    }


def create_talk(
    text: str,
    source_url: str,
    api_key: str,
    gender: str = "female",
    voice_id: str | None = None,
    stitch: bool = True,
) -> str:
    """Create a talk job and return its talk_id. Raises RuntimeError on failure."""
    if not api_key:
        raise RuntimeError("DID_API_KEY is not set in your .env.")
    if not text or not text.strip():
        raise RuntimeError("No text to speak.")
    if not source_url:
        raise RuntimeError("No source face image URL configured (DID_SOURCE_IMAGE_*).")

    # D-ID requires a DIRECT image file URL ending in .jpg/.jpeg/.png. A live/generated
    # URL (e.g. Pollinations, ending in ?...&model=flux) is rejected with a 400. Catch
    # it here with a clear instruction instead of the raw validation error.
    _path = urlparse(source_url).path.lower()
    if not _path.endswith((".jpg", ".jpeg", ".png")):
        raise RuntimeError(
            "Face URL isn't a direct image file (D-ID needs one ending in .jpg/.jpeg/.png). "
            "Run 'python fetch_faces.py' to upload the faces to D-ID, or host them and set "
            "FACES_BASE_URL."
        )

    voice = voice_id or VOICE_BY_GENDER.get(str(gender).lower(), "en-GB-SoniaNeural")
    payload = {
        "source_url": source_url,
        "script": {
            "type": "text",
            "input": text.strip(),
            "provider": {"type": "microsoft", "voice_id": voice},
        },
        # stitch blends the head back onto the full frame (better quality, a bit
        # slower). Set stitch=False if renders are slow.
        "config": {"stitch": bool(stitch)},
    }

    try:
        r = requests.post(
            f"{DID_API_URL}/talks", json=payload, headers=_headers(api_key), timeout=30
        )
    except requests.RequestException as e:
        raise RuntimeError(f"Network error contacting D-ID: {e}")

    if r.status_code == 402:
        raise RuntimeError("D-ID: out of credits (402). Top up or disable the photoreal avatar.")
    if r.status_code in (401, 403):
        raise RuntimeError(f"D-ID auth error ({r.status_code}). Check DID_API_KEY.")
    if r.status_code == 451:
        raise RuntimeError(
            "D-ID rejected the source image (moderation / recognised as a real "
            "celebrity). Use a synthetic or licensed face."
        )
    if r.status_code not in (200, 201):
        raise RuntimeError(f"D-ID create failed: {r.status_code} {r.text[:200]}")

    talk_id = (r.json() or {}).get("id")
    if not talk_id:
        raise RuntimeError("D-ID: no talk id returned.")
    return talk_id


def upload_image(local_path: str, api_key: str, filename: str | None = None) -> str:
    """Upload a local image to D-ID (/images) and return the hosted URL.

    The returned URL is accepted by /talks. Note: D-ID stores uploaded images for
    ~24-48h, so re-run before a demo, or host the files yourself (e.g. GitHub raw)
    and use FACES_BASE_URL for permanence.
    """
    if not api_key:
        raise RuntimeError("DID_API_KEY is not set.")
    fname = filename or local_path.replace("\\", "/").split("/")[-1]
    with open(local_path, "rb") as fh:
        files = {"image": (fname, fh, "image/jpeg")}
        headers = {
            "Authorization": f"Basic {_basic_token(api_key)}",
            "accept": "application/json",
        }
        try:
            r = requests.post(
                f"{DID_API_URL}/images", headers=headers, files=files, timeout=60
            )
        except requests.RequestException as e:
            raise RuntimeError(f"Network error uploading to D-ID: {e}")
    if r.status_code not in (200, 201):
        raise RuntimeError(f"D-ID image upload failed: {r.status_code} {r.text[:200]}")
    url = (r.json() or {}).get("url")
    if not url:
        raise RuntimeError("D-ID upload returned no url.")
    return url


def fetch_talk(talk_id: str, api_key: str) -> dict:
    """One status snapshot for a talk. Returns {status, result_url, error, raw}."""
    if not talk_id:
        raise RuntimeError("No talk_id to fetch.")
    try:
        g = requests.get(
            f"{DID_API_URL}/talks/{talk_id}", headers=_headers(api_key), timeout=30
        )
    except requests.RequestException as e:
        raise RuntimeError(f"Network error while polling D-ID: {e}")

    if g.status_code != 200:
        raise RuntimeError(f"D-ID poll failed: {g.status_code} {g.text[:200]}")

    data = g.json() or {}
    return {
        "status": data.get("status"),
        "result_url": data.get("result_url"),
        "error": data.get("error") or (data.get("result") or {}).get("error"),
        "raw": data,
    }


def generate_talk_video(
    text: str,
    source_url: str,
    api_key: str,
    gender: str = "female",
    voice_id: str | None = None,
    stitch: bool = True,
    poll_timeout: int = 180,
    poll_interval: float = 2.0,
) -> str:
    """Blocking convenience wrapper: create + poll until done. Returns the MP4 URL."""
    talk_id = create_talk(
        text=text, source_url=source_url, api_key=api_key,
        gender=gender, voice_id=voice_id, stitch=stitch,
    )
    deadline = time.time() + poll_timeout
    last_status = None
    while time.time() < deadline:
        info = fetch_talk(talk_id, api_key)
        last_status = info["status"]
        if info["result_url"]:
            return info["result_url"]
        if last_status in ("error", "rejected"):
            raise RuntimeError(f"D-ID generation {last_status}: {info['error'] or info['raw']}")
        time.sleep(poll_interval)

    raise RuntimeError(
        f"D-ID: timed out after {poll_timeout}s (last status: {last_status or 'unknown'}). "
        "If 'started', the render is just slow (raise poll_timeout or set stitch=False). "
        "If 'created', the job is queued — check trial limits. Also verify the source "
        "face URL is publicly reachable."
    )