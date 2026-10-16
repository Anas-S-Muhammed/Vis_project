"""Minimal GraphSAGE-style layer."""

import torch
import torch.nn as nn
import torch.nn.functional as F


class GraphSAGE(nn.Module):
    def __init__(self, in_dim, hidden=16):
        super().__init__()
        self.lin_self = nn.Linear(in_dim, hidden)
        self.lin_neigh = nn.Linear(in_dim, hidden)

    def forward(self, x_self, x_neigh_mean):
        return F.relu(self.lin_self(x_self) + self.lin_neigh(x_neigh_mean))
EOF
echo done