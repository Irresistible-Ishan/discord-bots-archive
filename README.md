# discord-bots-archive

Discord bots and automation scripts I wrote between January 2023 and May 2026, kept as they were.

They are here because of what they had to work around. Almost every one of them got something for
nothing: a Discord role used as game state instead of a database, an in-memory image buffer instead
of a temp file, a second account used as an API, a free Hugging Face Space instead of a GPU. The
code is not good, but the workarounds are the interesting part.

Each file is a copy of the original, with credentials replaced by placeholders and word lists replaced
by `REDACTED_WORD`. Nothing else was edited — including the two files that don't parse, which are in
`unfinished/` exactly as they were left.

```
2023/        11 files
2024/        3 files + 2 data files
2025/        2 files
2026/        1 file
unfinished/  drafts and skeletons
```

## 2023

| File | Date | What it does | The idea |
| --- | --- | --- | --- |
| `mathbot.py` | 01-23 | Deletes one fixed message in one fixed channel on every message. | Not a math bot at all. One API call keeps a pinned slot clean instead of a purge command. |
| `w.py` | 03-17 | The big one (948 lines): wiki lookups, NASA APOD, matplotlib plots, fractal trees, divisibility, a JSON key-value store, role admin, and two games. | Discord roles as a state machine (`Current Shooter`, `Observer/Dead`), plots rendered into a `BytesIO` and never written to disk, long replies split at 2000 chars. |
| `a47.py` | 03-22 | One slash command, `/hello`. | The two-line smoke test that proves a token still works. |
| `botcodeprompt.py` | 03-28 | Draft of `autonom.py` before the on/off switches. | — |
| `autonom.py` | 03-28 | Mention it and it greets you, then keeps replying for 120 seconds before signing off. | A conversation with an expiry timer, toggled at runtime with `/on` and `/off`. |
| `error.py` | 07-08 | Personality bot: scores every message against word lists and answers in character. | `talk()` is a generator, so one message can yield several replies; presence updates every 10s with the local time. The word lists are placeholders in this copy. |
| `self.py` | 08-22 | Runs on my own account. `ask` forwards a question to a private channel where another bot answers, and the answer is relayed back. | An LLM in a bot without an API key: two accounts and a channel used as a queue. Also scrapes images with BeautifulSoup and animates a progress bar by editing one message. |
| `aternos.py` | 11-18 | Starts and stops a free Aternos Minecraft server from chat, and reports latency and online players. | Driving a web panel that has no API, and `mcstatus.query()` for the player list. |
| `inhumane.py` | 12-12 | One command handler, five bot identities. | Swap the token, change which bot speaks. Cheaper than five repos. |

## 2024

| File | Date | What it does | The idea |
| --- | --- | --- | --- |
| `teacher.py` | 04-01 | Command-line Python tutor: asks a question, keeps `progress.txt`, and grades its own next question against what the student already knows. | A second model call to check the first one, with a text file as memory. |
| `master.py` | 06-04 | Farming-economy bot: pickled user database, `shop.txt` as store state, animated farm, hybrid commands, and an LLM persona. | `shop.txt` is a five-integer database; the farm animation is one message being edited six times. |
| `instagram_diffusers.py` | 06-30 | Local SD 1.5 + LoRA + Compel, four images, auto-posted to Instagram with a caption. | Prompt weighting through Compel instead of hand-tuned brackets. Needs CUDA, which is why the 2026 version exists. |

## 2025

| File | Date | What it does | The idea |
| --- | --- | --- | --- |
| `sd1.5discordclaire.py` | 05-21 | `.gen prompt \| negative \| width \| height \| steps` against a local AUTOMATIC1111 server. | Discord as the UI for a local model, with the checkpoint swapped per request. |
| `characterAIbot.py` | 05-31 | Bridges a Character.AI chat into Discord and uploads the reply as audio. | `generate_speech` on the returned turn, so the character talks back. |

## 2026

| File | Date | What it does | The idea |
| --- | --- | --- | --- |
| `autoPostInsta.py` | 05-08 | No GPU: an LLM writes the image prompt, a Hugging Face Space renders it, a vision model writes the caption, `instagrapi` posts it. | The whole pipeline on free tiers, in one script. |

## unfinished/

Left exactly as found. They are here for honesty, not for use.

| File | Date | State |
| --- | --- | --- |
| `wUnbot28.py` | 2023-01-29 | Earlier draft of `w.py`. Does not parse — several imports ended up on one line. |
| `PYTHAGORAS.py` | 2023-08-22 | Skeleton. `on_ready` was never filled in, so it raises `IndentationError`. |
| `multi.py` | 2023-12-12 | Class-based rewrite of `inhumane.py` meant to run several bots at once. It calls `run()` twice, so only the first bot ever starts. |

## What was changed

Credentials and word lists only. No logic was rewritten.

- Discord tokens, Google API keys, the Character.AI token, the Aternos session and the Instagram logins are now `YOUR_...` placeholders.
- `self.py`: the restricted category list, its fetch branch and the matching help section were removed. The safe path is unchanged.
- `error.py`: every word list is now `["REDACTED_WORD"]`. The scoring and reply logic is untouched, so the bot still runs; it just has nothing to match.
- `w.py`, `wUnbot28.py`: the `/say` guard list is `["REDACTED_WORD"]`, and two message strings were rewritten in plain English.
- `master.py`: the persona is written as a team lead instead of an owner, and one safety category was dropped from the `BLOCK_NONE` list.

Everything else, including the bugs, is the original.

`shop.txt` and `database.dat` are live state from `master.py`. Delete `database.dat` and it is rebuilt on startup.

## Running one

Each script is standalone. They were written for whatever version of `discord.py` existed that year,
so most need pinning, and several use libraries that have since been abandoned (`discord_slash`,
`PyCharacterAI`, `python_aternos`). Set a token, run the file.

```bash
pip install discord.py requests wikipedia
python 2023/w.py
```

Most of these point at channels and roles from servers that no longer exist. Treat them as reading
material.

## Licence

MIT.
