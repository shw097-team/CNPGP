import json
import os
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(r"C:\Projects\Agent_Workspace\CNPGP_Workspace")
TOKEN = open(r"C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt", encoding="utf-8").read().strip()
REPO = "shw097-team/CNPGP"
TAG = "v0.2.2"
API = f"https://api.github.com/repos/{REPO}"
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "cnpgp-release-v022",
}


def req(method, url, data=None, headers=None):
    h = dict(HEADERS)
    if headers:
        h.update(headers)
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=120) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        return exc.code, {"error": body[:1000]}


def upload_asset(upload_url: str, path: Path):
    name = path.name
    data = path.read_bytes()
    ctype = "application/octet-stream"
    if name.endswith(".txt") or name.endswith(".json"):
        ctype = "application/json" if name.endswith(".json") else "text/plain; charset=utf-8"
    url = upload_url.split("{")[0] + f"?name={name}"
    h = dict(HEADERS)
    h["Content-Type"] = ctype
    h["Content-Length"] = str(len(data))
    r = urllib.request.Request(url, data=data, headers=h, method="POST")
    with urllib.request.urlopen(r, timeout=300) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))


status, rel = req("GET", f"{API}/releases/tags/{TAG}")
if status != 200:
    body = json.dumps({
        "tag_name": TAG,
        "name": "CNPGP v0.2.2 — Main Primary Release",
        "body": (ROOT / "RELEASE-v0.2.2.md").read_text(encoding="utf-8"),
        "draft": False,
        "prerelease": False,
    }).encode("utf-8")
    status, rel = req("POST", f"{API}/releases", data=body, headers={"Content-Type": "application/json"})
if status not in (200, 201):
    raise SystemExit(f"release create failed {status}: {rel}")

release_id = rel["id"]
upload_url = rel["upload_url"]
assets = [
    ROOT / "dist/wheel/cnpgp-0.2.2-py3-none-any.whl",
    ROOT / "dist/cnpgp-0.2.2-plugin.zip",
    ROOT / "dist/cnpgp-0.2.2-full.zip",
    ROOT / "dist/SHA256SUMS.txt",
    ROOT / "dist/ARTIFACTS.json",
    ROOT / "DELIVERY-MANIFEST.json",
]

existing = {}
s2, al = req("GET", f"{API}/releases/{release_id}/assets")
if s2 == 200 and isinstance(al, list):
    existing = {a["name"]: a for a in al}

uploaded = []
for a in assets:
    if a.name in existing:
        uploaded.append(existing[a.name])
        continue
    st, up = upload_asset(upload_url, a)
    if st not in (200, 201):
        raise SystemExit(f"upload failed {a.name}: {st} {up}")
    uploaded.append(up)

out = {
    "id": release_id,
    "tag_name": rel.get("tag_name"),
    "html_url": rel.get("html_url"),
    "published_at": rel.get("published_at"),
    "created_at": rel.get("created_at"),
    "assets": [
        {"name": u.get("name"), "size": u.get("size"), "state": u.get("state"), "browser_download_url": u.get("browser_download_url")}
        for u in uploaded
    ],
}
(ROOT / ".tmp/release_api_out.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=2)[:2000])
