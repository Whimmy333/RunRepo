# RunRepo

Paste a GitHub link. AI installs the project, runs it, and repairs it when it breaks, on three Python versions at once. Everything happens in disposable cloud sandboxes instead of on your laptop.

**[Watch the hackathon demo (77 seconds, with sound)](demo.mp4)**

The video shows the hackathon version, which ran one sandbox at a time.

Built for the Daytona HackSprint Singapore, December 2026.

## Why

Trying an open-source project often means an hour of broken dependencies, and it means running a stranger's code on your own machine. RunRepo does both jobs somewhere safe.

## How it works

1. **Daytona** starts three isolated sandboxes in parallel, for Python 3.10, 3.12 and 3.14, and clones the repository into each.
2. In each one, a Qwen open model running on **Nosana** GPUs reads the README and the code's real function names, then plans the install and run commands.
3. The commands run in the sandbox. If one fails, the AI reads the log and tries a fix, up to four times.
4. A command-line project passes if it exits cleanly. A web app passes if it answers over HTTP.
5. A second AI check looks at the evidence. It can reject a success but never approve a failure, and the page says so if it did not run.
6. The first version that works gives you a screenshot, a short explanation in English and Chinese, the result of 50 simultaneous requests, the commands that worked, the fix as a patch, and a link to the running app. The other versions finish, so you can see which versions work, then their sandboxes are deleted.

## Run it

You need Python 3.10 or newer, plus Daytona and Nosana API keys.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # paste your keys
python check_setup.py
python app.py             # open http://localhost:8000
```

Or use the command line: `python runner.py https://github.com/heroku/python-getting-started`

## Limits

- Public, small Python repositories only. Projects that need Docker, external databases or their own API keys will usually fail.
- The preview link lasts 15 minutes. The sandbox stops after 15 idle minutes and is then deleted.
- Each run uses three sandboxes at once, so it needs three free CPUs in your Daytona account.
- Screenshots are taken inside the sandbox. It blocks some outside sites, so pages that load styles from elsewhere can look plain.
- "It runs" means the app started and responded. It does not mean every feature works.

## Files

| File | Purpose |
|---|---|
| `app.py` | Local web server |
| `index.html` | The page |
| `runner.py` | Sandbox, planning and repair loop |
| `common.py` | Keys and API clients |
| `check_setup.py` | Shows which keys are missing |
| `tests/` | `python -m unittest discover tests`, no keys needed |

## Credits

`common.py` and `check_setup.py` are adapted from the [HackSprint SG starter kit](https://github.com/TeckTinkerere/hacksprint-sg-starter).

Some ideas came from other HackSprint teams: visual evidence from [ClickCrew](https://github.com/Collaboration95/ClickCrew), the one-way second opinion and bilingual explanation from [KenaCheck](https://github.com/evanyap7/kenacheck), and simultaneous requests from [Doom](https://github.com/Brendan-Lim/Doom). No code was copied.
