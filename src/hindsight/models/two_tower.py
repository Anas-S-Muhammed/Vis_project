"""Two-tower contrastive link scorer (toy-scale)."""

import torch
import torch.nn as nn
import torch.nn.functional as F


class TwoTower(nn.Module):
    def __init__(self, vocab=1000, dim=32):
        super().__init__()
        self.src = nn.Embedding(vocab, dim)
        self.dst = nn.Embedding(vocab, dim)

    def forward(self, s_ids, t_ids):
        a = F.normalize(self.src(s_ids), dim=-1)
        b = F.normalize(self.dst(t_ids), dim=-1)
        return (a * b).sum(-1)

    def encode(self, ids, side="src"):
        m = self.src if side == "src" else self.dst
        return F.normalize(m(ids), dim=-1)
