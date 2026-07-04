# OpenClaw WhatsApp AI Assistant (Ollama + Qwen2.5)

A personal project that integrates OpenClaw Gateway with Ollama to build a locally hosted AI-powered WhatsApp assistant.

The assistant can automatically respond to WhatsApp messages, assist with productivity tasks, process text, provide coding assistance, and perform basic AI workflows using a local Large Language Model (LLM).

---

## Features

- WhatsApp AI auto-reply
- Local LLM integration using Ollama
- Qwen2.5 language model
- Custom context window (16K tokens)
- OpenAI-compatible API endpoint
- Custom AI agent identity
- Session and workspace memory
- Modular documentation
- Utility scripts for text and audio processing

---

## Technology Stack

- OpenClaw Gateway
- Ollama
- Qwen2.5
- Python
- Node.js
- WhatsApp Web
- JSON Configuration
- WebSocket

---

## Project Structure

```
.
├── Docs/
├── Examples/
├── Screenshots/
├── tools/
├── LICENSE
├── Modelfile
├── README.md
└── setup.md
```

---

## Runtime Structure

OpenClaw generates the following runtime directories after configuration.

```
.openclaw/
├── agents/
├── credentials/
├── cron/
├── delivery-queue/
├── devices/
├── identity/
├── logs/
└── media/
```

---

## Installation

### 1. Install Ollama

Download Ollama from:

https://ollama.com

Verify the installation:

```bash
ollama --version
```

Download the model:

```bash
ollama pull qwen2.5:7b
```

---

### 2. Create a Custom Model

Create a file named `Modelfile`.

```Dockerfile
FROM qwen2.5:7b
PARAMETER num_ctx 16384
```

Build the custom model.

```bash
ollama create qwen2.5-ctx16k -f Modelfile
```

Verify:

```bash
ollama show qwen2.5-ctx16k
```

---

### 3. Start Ollama

```bash
ollama serve
```

Test the API:

```bash
curl http://127.0.0.1:11434/api/tags
```

---

### 4. Install OpenClaw

```bash
npm install -g openclaw
```

Verify:

```bash
openclaw --version
```

---

### 5. Configure the Model Provider

Base URL

```
http://127.0.0.1:11434/v1
```

Model

```
qwen2.5-ctx16k
```

OpenClaw communicates with Ollama through the OpenAI-compatible API.

---

### 6. Start OpenClaw Gateway

```bash
openclaw config set gateway.mode local

openclaw gateway
```

---

### 7. Connect WhatsApp

Check channel status.

```bash
openclaw channels status
```

If the account is not connected, OpenClaw will prompt a WhatsApp Web login.

---

## Authentication

Create an `auth-profiles.json` file.

```json
{
  "providers": {
    "custom-127-0-0-1-11434": {
      "apiKey": "ollama"
    }
  }
}
```

Although Ollama does not require an API key, OpenClaw expects a placeholder value.

---

## Utility Scripts

The repository includes several helper scripts.

| Script | Description |
|---------|-------------|
| edit_formal.py | Convert informal text into formal writing |
| transcribe_audio.py | Convert audio or voice messages into text |

---

## Screenshots

Example screenshots are available in the `Screenshots/` directory.

- OpenClaw Gateway
- WhatsApp connected
- Ollama model configuration
- AI response example

---

## Example

Input

```
halo bot
```

Output

```
Yo bro, gue di sini. Mau ngapain?
```

---

## Notes

- Designed for local deployment.
- Intended for personal automation.
- Performance depends on available CPU, RAM, and GPU resources.
- A 16K context window is recommended.

---

## Disclaimer

This repository is a personal integration project built on top of OpenClaw and Ollama.

It does not claim ownership of OpenClaw, Ollama, or the Qwen models.

Only the configuration files, documentation, and utility scripts included in this repository are authored by the repository owner.

---

## License

This project is licensed under the MIT License.

The MIT License applies only to the documentation, configuration files, and scripts contained in this repository.

OpenClaw, Ollama, and Qwen remain subject to their respective licenses.

---

## Author

**Fendy Ramadhani**

TJKT Student • Cloud & AI Enthusiast

GitHub   : https://github.com/fendyramadhani9-cloud
Email    : fendyramadhani9@gmail.com
Linkedln : https://www.linkedin.com/in/fendy-ramadhani9
