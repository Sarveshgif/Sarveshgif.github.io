"""
Extra interpretability views of GPT-2 Small for the tunnel background.
Writes public/data/interp_views.json.

1. Embedding galaxy  : ~8,000 word tokens from GPT-2's token-embedding matrix,
                       projected to 3D with PCA (top 3 principal components).
2. Logit lens        : for each prompt pair and each layer, the residual stream at
                       the final position is passed through the final layer norm and
                       unembedding; we record the top predicted token, its probability,
                       and P(correct name).
3. Attention arcs    : attention weights of selected heads. Heads in the indirect-object
                       circuit described by Wang et al. (2022) read from the final
                       position (name movers, S-inhibition) or from the second subject
                       mention (duplicate-token / induction heads).

Same prompt pairs and template as head_patching.py.
Run:  experiments/.venv/bin/python experiments/interp_views.py
"""

from __future__ import annotations

import datetime as dt
import json
import re
from importlib.metadata import version as _version
from pathlib import Path

import torch
from transformer_lens.model_bridge import TransformerBridge

from head_patching import MODEL, PAIRS, TEMPLATE

OUT = Path(__file__).resolve().parent.parent / "public" / "data" / "interp_views.json"
N_GALAXY = 8000
# (layer, head, role, query) – role labels follow Wang et al. (2022); query = which position reads
HEADS = [
    (0, 1, "duplicate token", "s2"), (3, 0, "duplicate token", "s2"),
    (5, 5, "induction", "s2"), (6, 9, "induction", "s2"),
    (7, 3, "S-inhibition", "end"), (7, 9, "S-inhibition", "end"),
    (8, 6, "S-inhibition", "end"), (8, 10, "S-inhibition", "end"),
    (9, 6, "name mover", "end"), (9, 9, "name mover", "end"), (10, 0, "name mover", "end"),
    (10, 7, "negative name mover", "end"), (11, 10, "negative name mover", "end"),
]


def main() -> None:
    torch.set_grad_enabled(False)
    torch.manual_seed(0)
    model = TransformerBridge.boot_transformers(MODEL, device="cpu")
    model.enable_compatibility_mode(disable_warnings=True)
    model.eval()
    W_U, b_U = model.W_U, model.b_U

    # ---------- 1. embedding galaxy ----------
    vocab = [model.tokenizer.decode([i]) for i in range(model.cfg.d_vocab)]
    words = [i for i, s in enumerate(vocab) if re.fullmatch(r" [A-Za-z]{3,12}", s)]
    prompt_ids = set()
    for A, B in PAIRS:
        prompt_ids.update(model.to_tokens(TEMPLATE.format(A=A, B=B, S=B))[0].tolist())
    g = torch.Generator().manual_seed(0)
    pick = torch.tensor(words)[torch.randperm(len(words), generator=g)[: N_GALAXY - len(prompt_ids)]].tolist()
    ids = sorted(set(pick) | prompt_ids)
    E = model.W_E[ids].float()
    E = E - E.mean(0)
    _, _, V = torch.pca_lowrank(E, q=3, center=False)
    X = E @ V[:, :3]
    X = X / X.abs().quantile(0.98, dim=0)  # roughly [-1, 1] per axis
    galaxy = {
        "method": "PCA (top 3 components) of GPT-2 token embeddings W_E",
        "tokens": [vocab[i] for i in ids],
        "xyz": [round(float(v), 3) for v in X.flatten()],
        "prompt": [int(i in prompt_ids) for i in ids],
    }

    # ---------- 2 + 3. per prompt pair ----------
    runs = []
    for A, B in PAIRS:
        try:
            a, b = model.to_single_token(" " + A), model.to_single_token(" " + B)
        except Exception:
            continue
        tokens = model.to_tokens(TEMPLATE.format(A=A, B=B, S=B))
        _, cache = model.run_with_cache(tokens)
        str_toks = model.to_str_tokens(tokens)
        s2 = max(i for i, t in enumerate(str_toks) if t == " " + B)

        acc = cache.accumulated_resid(layer=-1, incl_mid=False, apply_ln=True, pos_slice=-1)  # [13, 1, d]
        logits = acc[:, 0] @ W_U + b_U
        probs = logits.softmax(-1)
        lens = []
        for li in range(1, logits.shape[0]):  # after layer 0 … after layer 11
            top = int(logits[li].argmax())
            lens.append({
                "top": vocab[top],
                "p_top": round(float(probs[li, top]), 3),
                "p_correct": round(float(probs[li, a]), 3),
                "logit_diff": round(float(logits[li, a] - logits[li, b]), 3),
            })

        attn = []
        for layer, head, role, q in HEADS:
            pat = cache[f"blocks.{layer}.attn.hook_pattern"][0, head]
            qpos = len(str_toks) - 1 if q == "end" else s2
            attn.append({"l": layer, "h": head, "role": role, "q": qpos, "w": [round(float(x), 3) for x in pat[qpos]]})
        runs.append({"names": [A, B], "lens": lens, "attn": attn})
        print(f"{A}/{B}: final top '{lens[-1]['top']}' p={lens[-1]['p_top']:.2f}", flush=True)

    data = {
        "model": "openai-community/gpt2 (GPT-2 Small)",
        "template": TEMPLATE,
        "galaxy": galaxy,
        "lens_method": "Logit lens: final layer norm + unembedding applied to the residual stream after each layer, final position",
        "attention_note": "Head role labels from Wang et al. (2022), 'Interpretability in the Wild'.",
        "runs": runs,
        "provenance": {
            "script": "experiments/interp_views.py",
            "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "torch": torch.__version__,
            "transformer_lens": _version("transformer-lens"),
        },
    }
    OUT.write_text(json.dumps(data, separators=(",", ":")))
    print(f"galaxy {len(ids)} tokens, {len(runs)} runs -> {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
