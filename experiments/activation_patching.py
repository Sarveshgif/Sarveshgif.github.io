"""
Activation patching on GPT-2 Small: the John/Mary indirect-object example.

Reproduces the setup of the TransformerLens "Exploratory Analysis" / activation
patching demo and writes the measured results to public/data/patching.json,
which the portfolio's hero visualization loads.

Method
------
clean prompt     : "After John and Mary went to the store, Mary gave a bottle of milk to"   -> " John"
corrupted prompt : "After John and Mary went to the store, John gave a bottle of milk to"   -> " Mary"
metric           : logit(" John") - logit(" Mary") at the final position

For every layer L, token position p and component c in
{resid_pre, attn_out, mlp_out}, run the corrupted prompt while replacing that
one activation with its value from the clean run, then record the logit
difference. The normalized effect is

    (patched - corrupted) / (clean - corrupted)

so 0 means "no recovery" and 1 means "fully restores the clean behaviour".

Run:  experiments/.venv/bin/python experiments/activation_patching.py
"""

from __future__ import annotations

import datetime as dt
import json
import platform
from pathlib import Path

from importlib.metadata import version as _version

import torch
from transformer_lens import patching
from transformer_lens.model_bridge import TransformerBridge

MODEL = "gpt2"  # TransformerLens alias for openai-community/gpt2 (GPT-2 Small, 124M)
CLEAN = "After John and Mary went to the store, Mary gave a bottle of milk to"
CORRUPT = "After John and Mary went to the store, John gave a bottle of milk to"
ANSWER, WRONG = " John", " Mary"
OUT = Path(__file__).resolve().parent.parent / "public" / "data" / "patching.json"
COMPONENTS = ["resid_pre", "attn_out", "mlp_out"]


def main() -> None:
    torch.set_grad_enabled(False)
    torch.manual_seed(0)
    # TransformerLens 4 replaced HookedTransformer with TransformerBridge;
    # compatibility mode applies the same weight processing HookedTransformer did.
    model = TransformerBridge.boot_transformers(MODEL, device="cpu")
    model.enable_compatibility_mode(disable_warnings=True)
    model.eval()

    clean_tokens = model.to_tokens(CLEAN)  # prepends <|endoftext|> as BOS
    corrupt_tokens = model.to_tokens(CORRUPT)
    if clean_tokens.shape != corrupt_tokens.shape:
        raise SystemExit(f"Prompts are not token-aligned: {clean_tokens.shape} vs {corrupt_tokens.shape}")

    a = model.to_single_token(ANSWER)
    w = model.to_single_token(WRONG)

    def logit_diff(logits: torch.Tensor) -> torch.Tensor:
        return logits[0, -1, a] - logits[0, -1, w]

    clean_logits, clean_cache = model.run_with_cache(clean_tokens)
    corrupt_logits = model(corrupt_tokens)
    clean_ld = logit_diff(clean_logits).item()
    corrupt_ld = logit_diff(corrupt_logits).item()

    # shape [3, n_layers, n_pos]: resid_pre, attn_out, mlp_out
    raw = patching.get_act_patch_block_every(model, corrupt_tokens, clean_cache, logit_diff)
    norm = (raw - corrupt_ld) / (clean_ld - corrupt_ld)

    str_tokens = model.to_str_tokens(clean_tokens)
    corrupt_str = model.to_str_tokens(corrupt_tokens)
    n_layers, n_pos = raw.shape[1], raw.shape[2]

    cells = []
    for c, comp in enumerate(COMPONENTS):
        for layer in range(n_layers):
            for pos in range(n_pos):
                cells.append({
                    "c": c,
                    "l": layer,
                    "p": pos,
                    "ld": round(raw[c, layer, pos].item(), 4),
                    "e": round(norm[c, layer, pos].item(), 4),
                })

    data = {
        "model": "openai-community/gpt2 (GPT-2 Small, 124M parameters)",
        "transformerlens_name": MODEL,
        "experiment": "Activation patching, indirect-object identification (John/Mary)",
        "clean_prompt": CLEAN,
        "corrupted_prompt": CORRUPT,
        "answer_token": ANSWER,
        "wrong_token": WRONG,
        "metric": "logit(' John') - logit(' Mary') at the final position",
        "normalization": "(patched - corrupted) / (clean - corrupted)",
        "method": (
            "For each component, layer and token position, the corrupted prompt is run while that single "
            "activation is replaced with its value from the clean run (TransformerLens "
            "patching.get_act_patch_block_every)."
        ),
        "components": COMPONENTS,
        "n_layers": n_layers,
        "n_positions": n_pos,
        "tokens_clean": str_tokens,
        "tokens_corrupted": corrupt_str,
        "clean_logit_diff": round(clean_ld, 4),
        "corrupted_logit_diff": round(corrupt_ld, 4),
        "cells": cells,
        "provenance": {
            "script": "experiments/activation_patching.py",
            "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "torch": torch.__version__,
            "transformer_lens": _version("transformer-lens"),
            "python": platform.python_version(),
            "device": "cpu",
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, separators=(",", ":")))
    print(f"clean LD {clean_ld:.3f}  corrupted LD {corrupt_ld:.3f}  cells {len(cells)}  -> {OUT}")


if __name__ == "__main__":
    main()
