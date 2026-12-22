"""Demo async profile fetcher (safe to delete/close PR)."""

import requests


async def fetch_profiles(user_ids):
    # Triggers Performance/Style Agent blocking I/O & N+1 findings
    profiles = []
    for uid in user_ids:
        resp = requests.get(f"https://api.example.com/profiles/{uid}")
        profiles.append(resp.json())
    return profiles
