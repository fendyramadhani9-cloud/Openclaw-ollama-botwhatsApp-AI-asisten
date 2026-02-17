
⚙️ Setup Guide — OpenClaw WhatsApp Bot + Ollama Local AI
This guide explains how to install and configure OpenClaw with Ollama Local LLM to create a WhatsApp AI bot that runs fully offline.

✅ Requirements
Hardware (Recommended)


CPU: Ryzen 5 / i5 Gen 8+ (or better)
RAM: 16GB minimum
Storage: 10GB free space
OS: Windows 10/11
Software
PowerShell / CMD
Internet (only for downloading models/tools)
WhatsApp Business (linked device)



📥 1. Install Ollama
Run this command in PowerShell:
irm https://ollama.com/install.ps1 | iex

Verify installation:
ollama --version


📦 2. Download AI Model
Pull Qwen model:
ollama pull qwen2.5:7b

Check installed models:
ollama list


🚀 3. Run Ollama Server
Start Ollama server:
ollama serve

Default API URL:
http://127.0.0.1:11434

Test API:
curl http://127.0.0.1:11434/api/tags


🧠 4. Create 16K Context Model (Optional but Recommended)
Create a file named Modelfile:
FROM qwen2.5:7b
PARAMETER num_ctx 16384

Then create model:
ollama create qwen2.5-ctx16k -f Modelfile

Verify:
ollama show qwen2.5-ctx16k

Expected output should include:


context length: 32768


num_ctx: 16384



🦞 5. Install OpenClaw
Install OpenClaw (if not installed):
npm install -g openclaw

Check version:
openclaw --version


🏗️ 6. Setup OpenClaw Workspace
Initialize configuration:
openclaw setup

This creates:
C:\Users\<user>\.openclaw\


🌐 7. Configure Gateway Mode
Set gateway to local mode:
openclaw config set gateway.mode local

Run gateway:
openclaw gateway

Gateway default websocket:
ws://127.0.0.1:18789


🔌 8. Configure Ollama as OpenAI-Compatible Provider
Open OpenClaw config wizard:
openclaw config

Select:


Model


Custom Provider


Then fill:
API Base URL
http://127.0.0.1:11434/v1

Endpoint compatibility
OpenAI-compatible

Model ID
qwen2.5-ctx16k

API Key
Leave blank (Ollama doesn't need key)
Save configuration.

🤖 9. Set Default Model for Agents
Ensure openclaw.json includes:
"agents": {
  "defaults": {
    "model": {
      "primary": "custom-127-0-0-1-11434/qwen2.5-ctx16k"
    }
  }
}


📲 10. Enable WhatsApp Channel
Run:
openclaw channels status

If WhatsApp is not linked, link it:
openclaw channels whatsapp link

Then scan QR from WhatsApp Business.

🔐 11. Allow DM / Group Reply Policy
Example settings:
openclaw config set channels.whatsapp.dmPolicy open
openclaw config set channels.whatsapp.groupPolicy allowlist

Allow everyone to DM:
openclaw config set channels.whatsapp.allowFrom "*"

Or allow specific numbers:
openclaw config set channels.whatsapp.allowFrom "+628xxxxxxxxxxx"


🧪 12. Test Bot Reply
Send a message to the WhatsApp bot number.
Monitor logs:
openclaw logs --follow


🛠️ Troubleshooting
❌ Ollama serve error: port already in use
This means Ollama is already running.
Check API:
curl http://127.0.0.1:11434/api/tags


❌ OpenClaw gateway unauthorized: device token mismatch
Reset token by regenerating config:
openclaw setup

Then restart gateway:
openclaw gateway


❌ Model context too small (4096 tokens)
You need custom model context (16k):
ollama create qwen2.5-ctx16k -f Modelfile


📌 Notes


This bot can run fully offline after setup.


Ollama handles LLM inference locally.


OpenClaw acts as orchestrator + WhatsApp connector.



🧾 Author
Fendy Ramadhani
TJKT Student — AI & Automation Enthusiast