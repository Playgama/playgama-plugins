#!/usr/bin/env python3
"""For maintainers: checks a package folder of Playgama's plugin for OpenAI's directory (ChatGPT and Codex) and zips it.

    python3 -I .github/editions/pack_openai.py <a checkout of openai-directory> --out playgama-for-developers-<version>.zip

The folder is the package as OpenAI takes it (Agent Plugins format): plugin.json and mcp.json at the root, assets/, and
skills/<name>/SKILL.md with their scripts/ and references/. Refuses what the directory refuses (hooks, app files) and what
our OpenAI listing must not carry: other manifests, traffic, bonus, referral, payout or in-app wording, other AI
products' names, secrets. Checks the card's limits, the keywords (at most 25), the 5+3 review cases (against the JSON block of --cases when given)
and each SKILL.md against Codex's limits (8,000 bytes read with the frontmatter, a 1,024-character description).
Writes <folder>.zip beside the folder: plugin.json and mcp.json first, then the rest sorted, every entry dated --date
12:00, so the same folder always gives the same bytes. Prints each file, the ZIP's size and its sha256.
"""
import argparse
import datetime
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('folder')
ap.add_argument('--cases', help='a Markdown file whose ```json block under "## For the package" holds review.test_cases')
ap.add_argument('--name', default='playgama-for-developers', help="plugin.json's name: the plugin's id in the portal")
ap.add_argument('--mcp-url', default='https://developer.playgama.com/api/mcp/openai')
ap.add_argument('--date', default=datetime.date.today().isoformat(), help='the date every ZIP entry carries')
ap.add_argument('--out', help='the ZIP to write (default: <folder>.zip)')
args = ap.parse_args()

root = Path(args.folder).resolve()
errors, warnings = [], []
err, warn = errors.append, warnings.append

JUNK = re.compile(r'(^|/)(\.DS_Store|Thumbs\.db|__MACOSX|\.git|node_modules)(/|$)')
REFUSED = re.compile(r'(^|/)(hooks|\.codex-plugin|\.claude-plugin|\.agents|\.antigravity-plugin)(/|$)|(^|/)(\.app\.json|\.mcp\.json|mcp_config\.json|codex-mcp\.json|\.env[^/]*)$')
TEXT = {'.json', '.md', '.mjs', '.js', '.txt', '.html', '.css', '.svg', '.py', '.sh'}
WORDS = re.compile(r'traffic|referral|bonus|payout|in-app|inapp|price|purchase|payment|\bboost|claude|anthropic|antigravity|gemini|playgama-game-video|film\.mjs', re.I)
SECRETS = re.compile(r'sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|(api[_-]?key|secret|token)\s*[:=]\s*["\'][^"\']{12,}', re.I)

files = sorted(p for p in root.rglob('*') if p.is_file())
rel = {p: p.relative_to(root).as_posix() for p in files}
packed = []
for p in files:
    r = rel[p]
    if r == '.git' or r.startswith('.git/'):
        continue
    if JUNK.search(r):
        warn(f'left out of the ZIP: {r}')
        continue
    if REFUSED.search(r):
        err(f'not allowed in the package: {r}')
    if p.stat().st_size > 10 * 1024 * 1024:
        err(f'over 10 MB: {r}')
    packed.append(p)


def load_json(name):
    try:
        return json.loads((root / name).read_text(encoding='utf-8'))
    except FileNotFoundError:
        err(f'{name} is missing')
    except json.JSONDecodeError as e:
        err(f'{name} is not valid JSON: {e}')
    return {}


manifest = load_json('plugin.json')
mcp = load_json('mcp.json')

# plugin.json
if manifest.get('$schema') != 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json':
    err('plugin.json: $schema is not agent-plugins.org 1.0.0')
if manifest.get('name') != args.name:
    err(f'plugin.json: name is {manifest.get("name")!r}, the portal knows this plugin as {args.name!r}')
if not re.fullmatch(r'\d+\.\d+\.\d+', str(manifest.get('version', ''))):
    err('plugin.json: version is not an explicit semantic version')
if not 0 < len(manifest.get('description', '')) <= 1024:
    err('plugin.json: description empty or over 1,024 characters (Codex cuts it)')
keywords = manifest.get('keywords', [])
if not isinstance(keywords, list) or any(not isinstance(k, str) or not k.strip() for k in keywords):
    err('plugin.json: keywords must be a list of non-empty strings')
elif len(keywords) > 25:
    err(f'plugin.json: {len(keywords)} keywords, the directory takes at most 25')
elif len({k.strip().lower() for k in keywords}) != len(keywords):
    err('plugin.json: a keyword repeats')
oa = manifest.get('extensions', {}).get('com.openai', {})
ui = oa.get('interface', {})
for field, limit in (('displayName', 30), ('shortDescription', 30), ('longDescription', 4000)):
    if not 0 < len(ui.get(field, '')) <= limit:
        err(f'interface.{field}: empty or over {limit} characters ({len(ui.get(field, ""))})')
for field in ('developerName', 'category'):
    if not ui.get(field):
        err(f'interface.{field} is missing')
caps = ui.get('capabilities', [])
if not 0 < len(caps) <= 20:
    err(f'interface.capabilities: {len(caps)}, the directory takes 1 to 20')
prompts = ui.get('defaultPrompt', [])
if len(prompts) > 3 or any(len(x) > 128 for x in prompts):
    err('interface.defaultPrompt: Codex takes up to 3 prompts of up to 128 characters')
for field in ('websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL'):
    if not str(ui.get(field, '')).startswith('https://'):
        err(f'interface.{field}: missing or not HTTPS')
for field in ('logo', 'composerIcon'):
    if not ui.get(field) or not (root / ui[field]).is_file():
        err(f'interface.{field}: {ui.get(field)!r} is not a file in the package')

review = oa.get('review', {})
cases = review.get('test_cases', {})
pos, neg = cases.get('positive', []), cases.get('negative', [])
if len(pos) != 5 or len(neg) != 3:
    err(f'review.test_cases: {len(pos)} positive and {len(neg)} negative, OpenAI wants exactly 5 and 3')
for i, c in enumerate(pos, 1):
    missing = [k for k in ('description', 'prompt', 'tools_triggered', 'expected_behavior') if not c.get(k)]
    if missing:
        err(f'positive case {i}: missing {", ".join(missing)}')
for i, c in enumerate(neg, 1):
    missing = [k for k in ('description', 'prompt') if not c.get(k)]
    if missing:
        err(f'negative case {i}: missing {", ".join(missing)}')
if args.cases:
    text = Path(args.cases).read_text(encoding='utf-8')
    block = re.search(r'## For the package.*?```json\n(.*?)\n```', text, re.S)
    if not block:
        err(f'{args.cases}: no ```json block under "## For the package"')
    elif json.loads(block.group(1)) != cases:
        err(f'review.test_cases differ from the JSON in {args.cases}')
if review.get('commerce') is not False or not review.get('commerce_description'):
    err('review: commerce must be false, with commerce_description')
if not oa.get('publication', {}).get('release_notes'):
    err('publication.release_notes is missing')

# mcp.json
servers = mcp.get('mcpServers', {})
server = servers.get('playgama', {})
if list(servers) != ['playgama'] or server.get('type') != 'streamable-http' or server.get('url') != args.mcp_url:
    err(f'mcp.json: expected only `playgama`, streamable-http, {args.mcp_url}')

# skills
skills = sorted(p for p in (root / 'skills').glob('*') if p.is_dir()) if (root / 'skills').is_dir() else []
for d in skills:
    sk = d / 'SKILL.md'
    if not sk.is_file():
        err(f'skills/{d.name}: no SKILL.md')
        continue
    raw = sk.read_bytes()
    body = raw.decode('utf-8')
    front = re.match(r'---\n(.*?)\n---\n', body, re.S)
    meta = dict(re.findall(r'^([a-z-]+):\s*(.*)$', front.group(1), re.M)) if front else {}
    if meta.get('name') != d.name:
        err(f'skills/{d.name}/SKILL.md: frontmatter name is {meta.get("name")!r}')
    if not 0 < len(meta.get('description', '')) <= 1024:
        err(f'skills/{d.name}/SKILL.md: description empty or over 1,024 characters')
    if len(raw) > 8000:
        err(f'skills/{d.name}/SKILL.md: {len(raw)} bytes, Codex reads only the first 8,000')
    elif len(raw) > 7800:
        warn(f'skills/{d.name}/SKILL.md: {len(raw)} bytes, close to the 8,000 Codex reads')
    for md in [sk, *sorted((d / 'references').glob('*.md'))]:
        for ref in sorted(set(re.findall(r'`(?:node )?((?:references|scripts)/[\w.-]+)', md.read_text(encoding='utf-8')))):
            if not (d / ref).is_file():
                err(f'skills/{d.name}: {md.name} names {ref}, which is not in the skill')
    node = shutil.which('node')
    for js in sorted(d.glob('scripts/*.mjs')):
        if node and subprocess.run([node, '--check', str(js)], capture_output=True).returncode:
            err(f'skills/{d.name}/scripts/{js.name}: node --check fails')

# words and secrets in every text file
for p in packed:
    if p.suffix.lower() not in TEXT:
        continue
    text = p.read_text(encoding='utf-8')
    if rel[p] == 'plugin.json':
        text = text.replace(review.get('commerce_description', '') or '\0', '')
    for n, line in enumerate(text.splitlines(), 1):
        for m in WORDS.finditer(line):
            err(f'{rel[p]}:{n}: "{m.group(0)}" ({line.strip()[:100]})')
        if SECRETS.search(line):
            err(f'{rel[p]}:{n}: looks like a secret')

for w in warnings:
    print('warning:', w)
if errors:
    for e in errors:
        print('error:', e)
    sys.exit(f'{len(errors)} error(s): no ZIP written')

first = [p for name in ('plugin.json', 'mcp.json') for p in packed if rel[p] == name]
order = first + sorted((p for p in packed if p not in first), key=lambda p: rel[p])
stamp = tuple(int(x) for x in args.date.split('-')) + (12, 0, 0)
out = Path(args.out) if args.out else root.parent / f'{root.name}.zip'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in order:
        info = zipfile.ZipInfo(rel[p], date_time=stamp)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        info.create_system = 3
        z.writestr(info, p.read_bytes())
        print(f'{p.stat().st_size:>8}  {rel[p]}')
data = out.read_bytes()
print(f'{manifest["name"]} {manifest["version"]}: {len(order)} files, {len(skills)} skill(s) -> {out}')
print(f'{len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()}')
