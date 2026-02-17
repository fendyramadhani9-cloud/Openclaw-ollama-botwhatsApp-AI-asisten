🦞 OpenClaw WhatsApp AI Bot (Ollama + Qwen2.5) — NeuroAI / Nerobot

A personal automation project that turns WhatsApp into an AI assistant, powered by OpenClaw Gateway and Ollama (Qwen2.5 model).

This bot can automatically reply to WhatsApp messages, assist with daily productivity, text processing, coding help, and basic AI workflows — running locally on Windows.

🚀 Features

✅ WhatsApp AI auto-reply (Personal Account / WhatsApp Business)
✅ Local LLM integration via Ollama
✅ Uses Qwen2.5 model (custom context config 16K)
✅ OpenAI-compatible endpoint support (/v1/chat/completions)
✅ Custom agent identity (NeuroAI / Nerobot)
✅ Workspace + session memory system
✅ Built-in tools scripts (text & audio utilities)
✅ Modular documentation included (Docs/)

🧠 AI Model Setup

This project uses:

Ollama

Qwen2.5 model

Custom Modelfile to increase context window

Example:

FROM qwen2.5:7b
PARAMETER num_ctx 16384


Model created with:

ollama create qwen2.5-ctx16k -f Modelfile

🛠️ Tech Stack

OpenClaw CLI + Gateway

Ollama

Qwen2.5

Windows PowerShell / CMD

WhatsApp Web Automation

JSON Config-based Routing

Local WebSocket Gateway

## Project Structure

```bash
.openclaw/
├── agents/
│   └── main/
│       ├── agent/
│       │   ├── auth-profiles.json
│       │   ├── auth.json
│       │   └── sessions/
│       │       ├── sessions.json
│       │       └── <session-files>.json
├── canvas/
│   └── index.html
├── completions/
│   ├── openclaw.ps1
│   ├── openclaw.zsh
│   ├── openclaw.fish
│   └── openclaw.bash
├── credentials/
│   └── whatsapp/
│       └── default/
├── cron/
│   └── runs/
│       ├── jobs.json
│       └── jobs.json.bak
├── delivery-queue/
│   └── failed/
├── devices/
│   ├── paired.json
│   └── pending.json
├── identity/
│   ├── device-auth.json
│   └── device.json
├── logs/
│   └── config-audit.jsonl
└── media/
    └── inbound/

⚙️ Installation & Setup
1️⃣ Install Ollama

Download Ollama:
https://ollama.com

Verify:

ollama --version


Pull model:

ollama pull qwen2.5:7b

2️⃣ Create Custom Model (Context 16K)

Create file Modelfile:

FROM qwen2.5:7b
PARAMETER num_ctx 16384


Run:

ollama create qwen2.5-ctx16k -f Modelfile


Check:

ollama show qwen2.5-ctx16k

3️⃣ Run Ollama Server
ollama serve


Test endpoint:

curl http://127.0.0.1:11434/api/tags

4️⃣ Install OpenClaw

Install using npm:

npm install -g openclaw


Verify:

openclaw --version

5️⃣ Configure OpenClaw Model Provider

Set custom provider:

Base URL:

http://127.0.0.1:11434/v1


Endpoint compatibility:

OpenAI-compatible


Model ID:

qwen2.5-ctx16k

6️⃣ Run OpenClaw Gateway
openclaw config set gateway.mode local
openclaw gateway

7️⃣ Enable WhatsApp Channel

Run WhatsApp plugin:

openclaw channels status


If not linked, OpenClaw will open WhatsApp Web login.

🔑 Auth Profiles (Important)

Create file:

auth-profiles.json

Example:

{
  "providers": {
    "custom-127-0-0-1-11434": {
      "apiKey": "ollama"
    }
  }
}


Even though Ollama does not require an API key, OpenClaw expects a placeholder.

📸 Screenshots

Included in /Screenshots folder:

OpenClaw gateway running

WhatsApp connected & auto reply working

Model configuration success

🧪 Example Usage

Send WhatsApp message:

halo bot


Bot response example:

Yo bro 👋 gue di sini. Mau ngapain?

🧩 Built-in Tools

Located in /tools:

📝 edit_formal.py

Converts text into formal / CV / professional writing.

🎙 transcribe_audio.py

Converts voice/audio into text transcript.

📌 Notes

This project is designed for local use.

Works best with a laptop/PC running 24/7.

Model performance depends on RAM and CPU/GPU.

Recommended context: 16K minimum.

⚠️ Disclaimer

This repository is a personal setup project built on top of OpenClaw and Ollama.

It does not claim ownership of OpenClaw or Qwen models.
This repo only contains configuration files, documentation, and personal scripts used to integrate OpenClaw + WhatsApp + Ollama.

👤 Author

Fendy Ramadhani
Student (TJKT) | SysAdmin & AI Automation Enthusiast
GitHub: fendyramadhani9-cloud

📜 License

This repository is licensed under the MIT License.

Note: The MIT License in this repository applies only to the configuration/scripts/docs created here.
OpenClaw and Qwen2.5 remain under their original respective licenses.