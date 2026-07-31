# check_faces.py
"""
Diagnostic: shows which source face EVERY patient profile resolves to, and how
many DISTINCT faces are actually in use. If you're "seeing one avatar for all
profiles", run this — it will tell you exactly why.

    python check_faces.py              # show the resolution table
    python check_faces.py --check-urls # also HTTP-check each face URL is reachable
"""

import sys
from collections import Counter

from patient_state import get_profile_names, get_patient_state
from avatar_faces import get_face, describe_bucket


def main(check_urls: bool = False):
    profiles = get_profile_names()  # {key: label}
    rows = []
    url_counts = Counter()

    for key in profiles:
        ps = get_patient_state(key)
        gender = ps.get("gender", "")
        age = ps.get("age")
        age_group = ps.get("age_group")
        url = get_face(gender=gender, age=age, age_group=age_group)
        rows.append((ps.get("name", key), describe_bucket(gender, age, age_group), url))
        url_counts[url] += 1

    name_w = max((len(r[0]) for r in rows), default=8)
    print(f"{'PATIENT'.ljust(name_w)} | {'BUCKET'.ljust(16)} | FACE URL")
    print("-" * (name_w + 22 + 40))
    for name, bucket, url in rows:
        tail = url.split("/")[-2] + "/" + url.split("/")[-1] if "/" in url else url
        print(f"{name.ljust(name_w)} | {bucket.ljust(16)} | …/{tail}")

    print("\nSummary")
    print(f"  profiles           : {len(rows)}")
    print(f"  DISTINCT face URLs : {len(url_counts)}")
    if len(url_counts) == 1:
        print("  -> Every profile shares ONE face. Fill in per-bucket faces")
        print("     (avatar_faces.py FACE_MAP, or DID_FACE_* in .env). See AVATAR_FACES.md.")
    else:
        print("  -> Differentiation is active. Empty buckets fall back to the gender/global default.")
    print("  breakdown:")
    for url, n in url_counts.most_common():
        print(f"    {n:>3} x {url}")

    if check_urls:
        try:
            import requests
        except ImportError:
            print("\n(install 'requests' to use --check-urls)")
            return
        print("\nURL reachability (run this locally; some networks block these hosts):")
        for url in url_counts:
            try:
                r = requests.head(url, timeout=10, allow_redirects=True)
                print(f"  {r.status_code}  {url}")
            except Exception as e:
                print(f"  ERR  {url}  ({e})")


if __name__ == "__main__":
    main(check_urls=("--check-urls" in sys.argv))