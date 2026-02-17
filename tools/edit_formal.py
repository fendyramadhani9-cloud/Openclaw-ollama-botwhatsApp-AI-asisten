import os, base64
from pathlib import Path
from openai import OpenAI

infile = Path(r"C:\Users\fghjk\.openclaw\media\inbound\63c99989-1298-4eef-b566-8ae66e191838.jpg")
outdir = Path(r"C:\Users\fghjk\.openclaw\workspace\out")
outdir.mkdir(parents=True, exist_ok=True)
outfile = outdir / "formal-jas-2.png"

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
prompt = (
    "Edit this photo into a formal portrait. Keep the exact same face, identity, skin tone, age, and facial features unchanged. "
    "Only change clothing into a neat dark formal suit with white shirt and tie. "
    "Adjust orientation to upright portrait while preserving facial likeness. "
    "Set a simple studio background with professional lighting. "
    "Preserve realism, no face retouching, no makeup changes, no facial structure changes."
)

with open(infile, "rb") as f:
    res = client.images.edit(
        model="gpt-image-1",
        image=[f],
        prompt=prompt,
        size="1024x1536",
    )

img_b64 = res.data[0].b64_json
outfile.write_bytes(base64.b64decode(img_b64))
print(outfile)
