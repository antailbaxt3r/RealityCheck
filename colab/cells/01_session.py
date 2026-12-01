# === RealityCheck session: run first on every fresh runtime (secrets, repo, dependencies, tests, helpers) ===
import datetime, os, subprocess, threading, time

REPO = "github.com/OWNER/realitycheck.git"  # Task 1 Step 4 replaces OWNER with the GitHub account that owns the repo
RC, WORK = "/content/rc", "/content/work"
os.makedirs(WORK, exist_ok=True)


def secret(name, timeout=30):
    """Read a Colab Secret on a thread, so a remotely driven notebook never hangs on the access prompt."""
    box = {}

    def get():
        try:
            from google.colab import userdata
            box["v"] = userdata.get(name)
        except Exception as e:
            box["e"] = e

    t = threading.Thread(target=get, daemon=True)
    t.start()
    t.join(timeout)
    return (box.get("v") or "").strip()


os.environ["ANTHROPIC_API_KEY"] = secret("ANTHROPIC_API_KEY")
os.environ["RC_CACHE"] = f"{RC}/cache"  # committed to git: the whole team shares it and reruns cost nothing
if not os.path.exists(RC):
    subprocess.run(f"git clone -q https://{secret('GH_TOKEN')}@{REPO} {RC}", shell=True, check=True)


def sh(cmd):
    """Run a command in the repo; print the last 6000 characters of output; return the exit code."""
    r = subprocess.run(cmd, shell=True, cwd=RC, capture_output=True, text=True)
    print((r.stdout + r.stderr)[-6000:])
    return r.returncode


def bg(cmd, log):
    """Start a long job in the background (log in /content/work/<log>.log); follow it with poll(log). Never re-run a launch cell.
    The command goes into a script file, so shell variables in it ($s in a for loop) are not expanded too early."""
    with open(f"{WORK}/{log}.sh", "w") as f:
        f.write(f"cd {RC}\n{cmd}\necho JOB_DONE\n")
    open(f"{WORK}/{log}.log", "w").close()  # exists at once, so poll() never races the job's first write
    subprocess.Popen(f"nohup sh {WORK}/{log}.sh > {WORK}/{log}.log 2>&1 &", shell=True)


def save(msg):
    """Commit everything new (cache, data, results) and push. Call after every job: the runtime dies when the laptop sleeps.
    Code is edited on the laptop, never on Colab, so this never commits half-edited code."""
    sh(f'git add -A && git commit -qm "{msg}"; git pull -q --rebase --autostash && git push -q')


def poll(log, wait_min=10):
    """Wait up to wait_min minutes (max 15) for JOB_DONE, checkpoint to git, then show the end of the log."""
    path, t0 = f"{WORK}/{log}.log", time.time()
    while time.time() - t0 < min(wait_min, 15) * 60:
        if os.path.exists(path) and "JOB_DONE" in open(path).read():
            break
        time.sleep(20)
    save(f"checkpoint: {log}")
    print(datetime.datetime.now(datetime.UTC).strftime("%H:%M UTC"), "|", log)
    print("".join(open(path).readlines()[-15:]) if os.path.exists(path) else "no log yet")


sh('git config user.name "RealityCheck Colab" && git config user.email "realitycheck-colab@users.noreply.github.com"')
sh("git pull -q && pip install -q -r requirements.txt && python -m pytest -q -p no:cacheprovider | tail -2")
print("API key set:", bool(os.environ["ANTHROPIC_API_KEY"]), "| GPU:",
      subprocess.run("nvidia-smi -L", shell=True, capture_output=True, text=True).stdout.strip() or "none (CPU runtime)")
