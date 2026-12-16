#!/usr/bin/env python3
"""Checks a directory edition of the plugin before it goes to its directory.

    python3 -I .github/editions/check.py claude-directory <a checkout of claude-directory>
    python3 -I .github/editions/check.py openai-directory <a checkout of openai-directory>

Both: the folder holds exactly the files .github/editions/<edition>.files lists, so nothing main added comes along
unseen; no file names the playgama-ad plugin, no skill or README names playgama-game-video, and no Markdown link
points at a file the edition doesn't hold. claude-directory: its marketplace lists only this plugin, no picture or
font path in code in any Markdown file, no web address and no "install" in a skill, and `claude plugin validate`
passes, plain and with the directory profile (skipped with a warning when the claude CLI is missing). openai-directory: pack_openai.py's checks pass (words, limits, manifest, review cases).
Exits 1 on any error.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = ('claude-directory', 'openai-directory')
PICTURE = re.compile(r'[\w./-]+\.(?:png|jpe?g|gif|webp|svg|ico|woff2?|ttf|otf)\b', re.I)
ADDRESS = re.compile(r'https?://|www\.', re.I)
INSTALL = re.compile(r'\binstall', re.I)
OTHER_PLUGIN = re.compile(r'playgama[- ]ad\b', re.I)
VIDEO_SKILL = re.compile(r'playgama-game-video', re.I)
LINK = re.compile(r'\]\(([^)#\s]+)')

if len(sys.argv) != 3 or sys.argv[1] not in EDITIONS:
    sys.exit(__doc__)
edition, root = sys.argv[1], Path(sys.argv[2]).resolve()
errors, warnings = [], []

files = sorted(p.relative_to(root).as_posix() for p in root.rglob('*')
               if p.is_file() and p.relative_to(root).parts[0] != '.git')
listed = [line.strip() for line in (HERE / f'{edition}.files').read_text(encoding='utf-8').splitlines() if line.strip()]
for rel in sorted(set(files) - set(listed)):
    errors.append(f'{rel}: not in {edition}.files (main added it? remove it, or list it on purpose)')
for rel in sorted(set(listed) - set(files)):
    errors.append(f'{rel}: listed in {edition}.files but missing')


def lines(rel):
    return enumerate((root / rel).read_text(encoding='utf-8').splitlines(), 1)


for rel in files:
    if not rel.endswith(('.md', '.json', '.mjs')):
        continue
    for n, line in lines(rel):
        if OTHER_PLUGIN.search(line):
            errors.append(f'{rel}:{n}: names the playgama-ad plugin, which no edition carries')
        if VIDEO_SKILL.search(line) and (rel.startswith('skills/') or rel == 'README.md'):
            errors.append(f'{rel}:{n}: names playgama-game-video, which no edition carries')
        if rel.endswith('.md'):
            for target in LINK.findall(line):
                if '://' not in target and not target.startswith('mailto:') \
                        and not (root / rel).parent.joinpath(target).resolve().exists():
                    errors.append(f'{rel}:{n}: links to {target}, which is not in the edition')


if edition == 'claude-directory':
    for rel in files:
        if not rel.endswith('.md'):
            continue
        fence = False
        for n, line in lines(rel):
            if line.lstrip().startswith('```'):
                fence = not fence
                continue
            spans = [line] if fence else re.findall(r'`([^`]+)`', line)
            if any(PICTURE.search(s) for s in spans):
                errors.append(f'{rel}:{n}: a picture or font path in code; describe it in words')
            if rel.startswith('skills/'):
                if ADDRESS.search(line):
                    errors.append(f'{rel}:{n}: a web address in a skill')
                if INSTALL.search(line):
                    errors.append(f'{rel}:{n}: "install" in a skill')
    try:
        plugins = json.loads((root / '.claude-plugin/marketplace.json').read_text(encoding='utf-8')).get('plugins', [])
    except (FileNotFoundError, json.JSONDecodeError) as e:
        plugins = None
        errors.append(f'.claude-plugin/marketplace.json: {e}')
    if plugins is not None and [(x.get('name'), x.get('source')) for x in plugins] != [('playgama-developer-cabinet', './')]:
        errors.append('.claude-plugin/marketplace.json: must list only playgama-developer-cabinet, source ./')
    claude = shutil.which('claude')
    if not claude:
        warnings.append('the claude CLI is not here: plugin validate skipped')
    else:
        for flags in (['--strict'], ['--profile', 'directory', '--strict']):
            r = subprocess.run([claude, 'plugin', 'validate', *flags, str(root)], capture_output=True, text=True)
            if r.returncode:
                errors.append(f'claude plugin validate {" ".join(flags)} fails:\n{(r.stdout + r.stderr).strip()}')
else:
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([sys.executable, '-I', str(HERE / 'pack_openai.py'), str(root), '--out', f'{tmp}/edition.zip'],
                           capture_output=True, text=True)
    report = [line for line in (r.stdout + r.stderr).splitlines() if line.startswith(('error:', 'warning:'))]
    warnings += [line[len('warning: '):] for line in report if line.startswith('warning:')]
    if r.returncode:
        errors += [line[len('error: '):] for line in report if line.startswith('error:')] or [(r.stdout + r.stderr).strip()]

for w in warnings:
    print(f'warning: {w}')
for e in errors:
    print(f'error: {e}')
print(f'{edition}: {len(files)} files, {len(errors)} error(s), {len(warnings)} warning(s)')
sys.exit(1 if errors else 0)
