# === Open-weight model server (Task 22 only). GPU runtime; a T4 is enough for a 7-8B model. Run after 01_session. ===
OPEN_MODEL = "qwen2.5:7b-instruct"  # verified 2026-11-19 with Ollama 0.40.16; record the exact tag in the report
subprocess.run("(command -v ollama || (apt-get -qq install -y zstd > /dev/null && curl -fsSL https://ollama.com/install.sh | sh))"
               f" > {WORK}/ollama_install.log 2>&1", shell=True)
subprocess.Popen(f"OLLAMA_CONTEXT_LENGTH=8192 nohup ollama serve > {WORK}/ollama.log 2>&1 &", shell=True)
time.sleep(5)
subprocess.run(f"ollama pull {OPEN_MODEL} > {WORK}/ollama_pull.log 2>&1", shell=True, check=True)
os.environ["RC_OPENAI_BASE_URL"] = "http://localhost:11434/v1"
print(subprocess.run("ollama --version; ollama list", shell=True, capture_output=True, text=True).stdout)
