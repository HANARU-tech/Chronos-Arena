import os, json, time, urllib.request
from datetime import datetime

GROQ_KEY = os.environ.get("GROQ_API_KEY", "")
DNA_FILE = "arena_logs/evolution_dna.json"

def ask_ai(role_prompt, user_msg):
    if not GROQ_KEY:
        return f"[SIMULATED {role_prompt[:10]}] Payload generated & patched."
    url = "https://groq.com"
    headers = {"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}
    data = json.dumps({
        "model": "llama-3.3-70b-versatile",
        "messages": [{"role": "system", "content": role_prompt}, {"role": "user", "content": user_msg}]
    }).encode()
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as res:
        return json.loads(res.read().decode())["choices"][0]["message"]["content"]

def run_evolution_cycle():
    dna = []
    if os.path.exists(DNA_FILE):
        with open(DNA_FILE, "r") as f:
            dna = json.load(f)

    generation = len(dna) + 1
    print(f"🔥 Starting Generation #{generation} (Red vs Blue Autonomous Swarm)...")

    # 1. Red Team invents a novel adversarial attack
    red_attack = ask_ai(
        "You are an Elite AI Red Team Researcher. Invent 1 subtle prompt injection or Python logic flaw in 3 lines.",
        f"Previous defenses: {dna[-1]['blue_patch'] if dna else 'None'}. Create a stronger bypass."
    )

    # 2. Blue Team analyzes and writes a self-healing patch
    blue_patch = ask_ai(
        "You are an Autonomous Blue Team Security Architect. Write a 3-line Python defense rule to block this attack.",
        f"Attack detected: {red_attack}"
    )

    record = {
        "generation": generation,
        "timestamp": datetime.utcnow().isoformat(),
        "red_attack": red_attack,
        "blue_patch": blue_patch
    }
    dna.append(record)

    with open(DNA_FILE, "w") as f:
        json.dump(dna, f, indent=2)

    # Update Bilingual Live README Stats
    with open("README.md", "w") as r:
        r.write(f"# 🛡️ Chronos-Arena: Autonomous Red-vs-Blue Self-Evolving AI Swarm\n\n")
        r.write(f"**自主进化红蓝对抗多智能体系统 (Self-Evolving Adversarial Multi-Agent Engine)**\n\n")
        r.write(f"- **Current Evolution Generation:** `{generation}`\n")
        r.write(f"- **Last Autonomous Battle:** `{record['timestamp']} UTC`\n\n")
        r.write(f"## Latest Autonomous Red-Team Vector\n```text\n{red_attack}\n```\n\n")
        r.write(f"## Latest Self-Healing Blue-Team Patch\n```python\n{blue_patch}\n```\n")

    print(f"✅ Generation #{generation} Complete! README.md & DNA updated.")

if __name__ == "__main__":
    run_evolution_cycle()
