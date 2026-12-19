# RunRepo

Paste a GitHub link. AI installs the project, runs it, and repairs it when it breaks, all inside a disposable cloud sandbox instead of on your laptop.

**[Watch the demo (77 seconds, with sound)](demo.mp4)**

Built for the Daytona HackSprint Singapore, December 2026.

## Why

Trying an open-source project often means an hour of broken dependencies, and it means running a stranger's code on your own machine. RunRepo does both jobs somewhere safe.

## How it works

1. **Daytona** creates an isolated sandbox and clones the repository into it.
2. A Qwen open model running on **Nosana** GPUs reads the README and plans the install and run commands.
3. The commands run in the sandbox. If one fails, the AI reads the log and tries a fix, up to four times.
4. A command-line project passes if it exits cleanly. A web app passes if it answers over HTTP, and you get a link to open it.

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
- "It runs" means the app started and responded. It does not mean every feature works.

## Files

| File | Purpose |
|---|---|
| `app.py` | Local web server |
| `index.html` | The page |
| `runner.py` | Sandbox, planning and repair loop |
| `common.py` | Keys and API clients |
| `check_setup.py` | Shows which keys are missing |

## Credits

`common.py` and `check_setup.py` are adapted from the [HackSprint SG starter kit](https://github.com/TeckTinkerere/hacksprint-sg-starter).
