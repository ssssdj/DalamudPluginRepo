import json
import re
from pathlib import Path
from urllib.parse import urlsplit


def validate(entries):
    if not isinstance(entries, list):
        raise ValueError("Expected a JSON array")
    seen = set()
    for item in entries:
        for key in ("Author Name InternalName AssemblyVersion ApplicableVersion Punchline "
                    "Description RepoUrl DownloadLinkInstall DownloadLinkUpdate").split():
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise ValueError(f"Missing or invalid {key}")
        name = item["InternalName"].casefold()
        if name in seen:
            raise ValueError(f"Duplicate InternalName: {name}")
        seen.add(name)
        if not re.fullmatch(r"(0|[1-9][0-9]*)(\.(0|[1-9][0-9]*)){3}", item["AssemblyVersion"]):
            raise ValueError("Expected a.b.c.d")
        if type(item.get("DalamudApiLevel")) is not int or item["DalamudApiLevel"] != 15:
            raise ValueError("Expected API 15")
        if type(item.get("LastUpdate")) is not int or not 0 < item["LastUpdate"] < 10**11:
            raise ValueError("Expected Unix seconds")
        for key in ("RepoUrl", "DownloadLinkInstall", "DownloadLinkUpdate"):
            url = urlsplit(item[key])
            if (url.scheme != "https" or not url.hostname or url.username or
                    re.search(r"\s", item[key]) or url.port == 0):
                raise ValueError(f"Invalid {key}")
            if key != "RepoUrl" and not url.path.lower().endswith(".zip"):
                raise ValueError(f"Expected ZIP for {key}")


if __name__ == "__main__":
    validate(json.loads(Path("repo.json").read_text(encoding="utf-8")))
    print("Index OK")
