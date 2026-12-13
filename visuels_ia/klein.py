# Usage: klein.py jobs.json  -> jobs: [{"out":..,"prompt":..,"w":768,"h":1344,"seed":1,"ref":[paths]}]
import sys, json, gc, time, torch
from diffusers import Flux2KleinPipeline, Flux2Transformer2DModel
from PIL import Image
torch.set_num_threads(4)
M="/tmp/klein"; jobs=json.load(open(sys.argv[1]))
pipe=Flux2KleinPipeline.from_pretrained(M, transformer=None, torch_dtype=torch.bfloat16)
embs=[]
with torch.no_grad():
    for j in jobs:
        pe,_=pipe.encode_prompt(prompt=j["prompt"], device="cpu"); embs.append(pe)
del pipe.text_encoder; pipe.text_encoder=None; gc.collect()
pipe.transformer=Flux2Transformer2DModel.from_pretrained(M, subfolder="transformer", torch_dtype=torch.bfloat16)
for j,pe in zip(jobs,embs):
    t=time.time()
    refs=[Image.open(p).convert("RGB") for p in j.get("ref",[])] or None
    img=pipe(image=refs, prompt_embeds=pe, width=j.get("w",768), height=j.get("h",1344),
             num_inference_steps=j.get("steps",4), generator=torch.Generator().manual_seed(j.get("seed",1))).images[0]
    img.save(j["out"]); print(j["out"], round(time.time()-t), "s", flush=True)
