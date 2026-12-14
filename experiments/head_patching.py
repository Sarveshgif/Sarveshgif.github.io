"""
Head-level activation patching on GPT-2 Small across several indirect-object
prompt pairs. Writes public/data/patching_heads.json for the tunnel hero.

For each name pair (A, B) the template is
  clean     : "After A and B went to the store, B gave a bottle of milk to"   -> " A"
  corrupted : "After A and B went to the store, A gave a bottle of milk to"   -> " B"
metric      : logit(A) - logit(B) at the final position, normalized as
              (patched - corrupted) / (clean - corrupted)

Measured for every pair:
  heads : output of each attention head (layer x position x head), via
          patching.get_act_patch_attn_head_out_by_pos
  block : resid_pre / attn_out / mlp_out (component x layer x position), via
          patching.get_act_patch_block_every

Run:  experiments/.venv/bin/python experiments/head_patching.py
"""

from __future__ import annotations

import datetime as dt
import json
import platform
import time
from importlib.metadata import version as _version
from pathlib import Path

import torch
from transformer_lens import patching
from transformer_lens.model_bridge import TransformerBridge

MODEL = "gpt2"
TEMPLATE = "After {A} and {B} went to the store, {S} gave a bottle of milk to"
PAIRS = [
    ("John", "Mary"), ("Tom", "James"), ("Mary", "John"), ("Dan", "Sarah"),
    ("Paul", "Emma"), ("Mark", "Lisa"), ("Kate", "Mike"), ("David", "Anna"),
]
OUT = Path(__file__).resolve().parent.parent / "public" / "data" / "patching_heads.json"


def r3(t: torch.Tensor) -> list[float]:
    return [round(float(x), 3) for x in t.flatten()]


def main() -> None:
    torch.set_grad_enabled(False)
    model = TransformerBridge.boot_transformers(MODEL, device="cpu")
    model.enable_compatibility_mode(disable_warnings=True)
    model.eval()

    runs = []
    shape_ref = None
    for A, B in PAIRS:
        try:
            a, b = model.to_single_token(" " + A), model.to_single_token(" " + B)
        except Exception:
            print(f"skip {A}/{B}: not single tokens")
            continue
        clean = TEMPLATE.format(A=A, B=B, S=B)
        corrupt = TEMPLATE.format(A=A, B=B, S=A)
        ct, xt = model.to_tokens(clean), model.to_tokens(corrupt)
        if ct.shape != xt.shape or (shape_ref and ct.shape != shape_ref):
            print(f"skip {A}/{B}: token lengths differ")
            continue
        shape_ref = ct.shape

        def ld(logits: torch.Tensor) -> torch.Tensor:
            return logits[0, -1, a] - logits[0, -1, b]

        t0 = time.time()
        clean_logits, cache = model.run_with_cache(ct)
        c_ld, x_ld = ld(clean_logits).item(), ld(model(xt)).item()
        norm = lambda raw: (raw - x_ld) / (c_ld - x_ld)
        heads = norm(patching.get_act_patch_attn_head_out_by_pos(model, xt, cache, ld))  # [layer, pos, head]
        block = norm(patching.get_act_patch_block_every(model, xt, cache, ld))            # [3, layer, pos]
        runs.append({
            "names": [A, B],
            "clean_prompt": clean,
            "corrupted_prompt": corrupt,
            "tokens": model.to_str_tokens(ct),
            "clean_logit_diff": round(c_ld, 4),
            "corrupted_logit_diff": round(x_ld, 4),
            "heads": r3(heads),
            "block": r3(block),
        })
        print(f"{A}/{B}: clean {c_ld:.2f} corrupt {x_ld:.2f}  ({time.time() - t0:.0f}s)", flush=True)

    cfg = model.cfg
    data = {
        "model": "openai-community/gpt2 (GPT-2 Small, 124M parameters)",
        "experiment": "Activation patching, indirect-object identification",
        "template": TEMPLATE,
        "metric": "logit(correct name) - logit(other name) at the final position",
        "normalization": "(patched - corrupted) / (clean - corrupted)",
        "method": (
            "For each location, the corrupted prompt is run while that single activation is replaced "
            "with its value from the clean run (TransformerLens activation patching)."
        ),
        "layout": {
            "heads": "flattened [layer][position][head]",
            "block": "flattened [component][layer][position], components resid_pre, attn_out, mlp_out",
        },
        "n_layers": cfg.n_layers,
        "n_heads": cfg.n_heads,
        "n_positions": int(shape_ref[1]),
        "components": ["resid_pre", "attn_out", "mlp_out"],
        "runs": runs,
        "provenance": {
            "script": "experiments/head_patching.py",
            "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "torch": torch.__version__,
            "transformer_lens": _version("transformer-lens"),
            "python": platform.python_version(),
            "device": "cpu",
        },
    }
    OUT.write_text(json.dumps(data, separators=(",", ":")))
    print(f"wrote {len(runs)} runs -> {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
