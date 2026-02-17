import os
from pathlib import Path
from openai import OpenAI

infile = Path(r"C:\Users\fghjk\.openclaw\media\inbound\e8397a8b-9a09-426e-8569-8947bdfeef43.ogg")
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

with open(infile, "rb") as f:
    tr = client.audio.transcriptions.create(
        model="whisper-1",
        file=f,
    )

print(tr.text)
