import torch
from torch.utils.data import Dataset, DataLoader
import torch.nn as nn
from torch.nn.utils import clip_grad_norm_

class SynthDataset(Dataset):
    def __init__(self):
        self.x = torch.randn(200, 16)
        self.y = torch.randint(0, 3, (200,))

    def __len__(self):
        return len(self.x)

    def __getitem__(self, index):
        return self.x[index], self.y[index]

dataset = SynthDataset()
loader = DataLoader(dataset, batch_size=32, shuffle=True)

class SimpleMLP(nn.Module):
    def __init__(self):
        super().__init__()
        self.model=nn.Sequential(
            nn.Linear(16, 64),
            nn.ReLU(),
            nn.Linear(64, 3)
        )
    def forward(self, x):
        return self.model(x)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = SimpleMLP().to(device)
optimizer=torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-2)
loss_fn = nn.CrossEntropyLoss()

for epoch in range(5):
    print(f"Epoch {epoch}")
    model.train()
    for x, y in loader:
        x = x.to(device)
        y = y.to(device)

        optimizer.zero_grad(set_to_none=True)
        logits = model(x)
        loss = loss_fn(logits, y)
        loss.backward()
        clip_grad_norm_(model.parameters(), max_norm=1.0)
        optimizer.step()

        print(f"Loss: {loss.item()}")

    model.eval()
    with torch.inference_mode(True):
        for x, y in loader:
            x = x.to(device)
            y = y.to(device)
            logits = model(x)
            loss = loss_fn(logits, y)
            print(f"Val Loss: {loss.item()}")

ckpt = {
    'model': model.state_dict(),
    'optim': optimizer.state_dict(),
}
torch.save(ckpt, './ckpt.pt')

ckpt = torch.load('./ckpt.pt', map_location=device, weights_only=False)
model.load_state_dict(ckpt['model'])
optimizer.load_state_dict(ckpt['optim'])