# Releasing

This repository ships the plugin in three editions:

| Branch | Who installs it | MCP server | Version |
|---|---|---|---|
| main | Claude Code, Codex and Antigravity, from GitHub. It also holds the playgama-ad plugin. | /api/mcp | 1.x in the three manifests |
| claude-directory | Anthropic's plugin directory, which reads this branch | /api/mcp | The same numbers as main |
| openai-directory | OpenAI's directory, as a ZIP the owner of the OpenAI organization uploads (plugin id playgama-for-developers) | /api/mcp/openai | Its own, 1.1.x |

The editions are main cut down. claude-directory carries only Markdown, JSON, the license files and one icon: no
scripts, no playgama-game-video, and its skills name no web address or install step. openai-directory carries exactly
the package OpenAI takes: nothing about traffic, bonuses, referrals, payouts or in-app prices, and no other AI
product's name. Neither carries playgama-ad. Each one's files are listed in .github/editions/claude-directory.files
and openai-directory.files.

## main

Pull requests merge into main as they are ready. A release bumps the version in .claude-plugin/plugin.json,
.codex-plugin/plugin.json and .antigravity-plugin/plugin.json and adds a CHANGELOG.md entry; playgama-ad keeps its
own version in its own three manifests. A version number claude-directory took for a fix of its own is skipped by
main's next release.

## The editions: once a month, by hand

A developer ports main to both editions once a month. To see what is waiting, run the `directory editions` workflow
from the Actions tab: its summary lists, for each edition, the commits on main it hasn't merged and its check.

Port at once, without waiting for the month, when the Playgama MCP renames a tool the skills call or changes how one
behaves: the editions' skills would call tools the agent no longer has.

In a clean checkout of the edition's branch:

```
bash <a checkout of main>/.github/editions/port.sh claude-directory
```

It merges main without committing, removes every file the edition doesn't list, and prints the edition's files main
changed and any conflicts. Port each of those changes by hand in the edition's own words, then:

```
python3 -I <a checkout of main>/.github/editions/check.py claude-directory .
```

Bump the edition's version: for claude-directory the version in .claude-plugin/plugin.json and a CHANGELOG.md section
"the Claude directory edition"; for openai-directory `version` and `publication.release_notes` in plugin.json. Commit
with the main version you ported from in the message, and push. Do the same for openai-directory, then:

- claude-directory: press "Submit latest version" in Anthropic's portal.
- openai-directory: `python3 -I .github/editions/pack_openai.py . --out playgama-for-developers-<version>.zip` in the
  checkout, and hand the ZIP to the organization's owner.

A new file an edition should carry goes into its list on main first; otherwise
port.sh removes it and check.py refuses it.
