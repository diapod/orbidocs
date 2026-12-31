"""MkDocs hook for the multilingual Material 9 site. No downloads at build time."""

import hashlib
import json
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
WORKER = re.compile(r'("search"\s*:\s*"[^"]*?assets/javascripts/workers/)(search\.[\w.-]+\.js)"')
NOTICES = {"pl": "pl-NOTICE.txt", "cs": "cs-NOTICE.md"}


def verified_data():
    manifest = json.loads((DATA / "manifest.json").read_bytes())
    expected = {"pl.json", "cs.json", "sources.json", *NOTICES.values()}
    if (manifest["format"] != "orbidocs.inflection-groups.v1"
            or manifest["licenses"] != {"pl.json": "BSD-2-Clause", "cs.json": "CC-BY-SA-4.0"}
            or set(manifest["sha256"]) != expected):
        raise ValueError("Unexpected search dictionary manifest")
    for name in expected:
        data = (DATA / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != manifest["sha256"][name]:
            raise ValueError(f"Search dictionary checksum mismatch for {name}")
        if name in {"sources.json", "cs-NOTICE.md"} and data != (HERE / name).read_bytes():
            raise ValueError(f"Regenerate search dictionaries after changing {name}")


def wrapper(locale, original):
    groups = json.loads((DATA / f"{locale}.json").read_bytes())
    if not groups or any(
        not isinstance(group, list) or len(group) < 2 or group != sorted(set(group))
        or not all(word.isalpha() and word.islower() for word in group)
        for group in groups
    ):
        raise ValueError(f"Invalid {locale} inflection groups")
    code = (HERE / "worker.js").read_text(encoding="utf-8")
    payload = json.dumps(groups, ensure_ascii=False, separators=(",", ":"))
    script = (f"// See ../../../search/inflection/{NOTICES[locale]}\n"
              f"{code}\ninstallInflections({payload}, "
              f'() => importScripts("./{original}"))\n').encode("utf-8")
    name = f"inflection.{locale}.{hashlib.sha256(script).hexdigest()[:16]}.js"
    return name, script


def on_env(env, *, config, files):
    # The i18n plugin renders each locale separately. Let Material select the
    # actual relative URL and fingerprint, then change just the worker basename.
    verified_data()
    site = Path(config.site_dir)
    workers = site / "assets/javascripts/workers"
    notices = site / "search/inflection"
    notices.mkdir(parents=True, exist_ok=True)
    for name in (*NOTICES.values(), "sources.json", "manifest.json", "cs.json", "pl.json"):
        shutil.copyfile(DATA / name, notices / name)
    installed = {}

    def localize(settings, locale):
        if locale not in NOTICES:
            return settings
        match, = WORKER.finditer(settings)
        original = match[2]
        if (locale, original) not in installed:
            name, script = wrapper(locale, original)
            workers.mkdir(parents=True, exist_ok=True)
            (workers / name).write_bytes(script)
            installed[locale, original] = name
        return settings.replace(match[0], match[1] + installed[locale, original] + '"')

    env.globals["localize_search"] = localize
    return env
