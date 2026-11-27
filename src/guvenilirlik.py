import numpy as np
import torch
import torch.nn.functional as F

def ece(olasiliklar, etiketler, n_kutu=15):
    """Beklenen kalibrasyon hatası: güven ile gerçek doğruluk arasındaki ağırlıklı fark."""
    guven, tahmin = olasiliklar.max(1), olasiliklar.argmax(1)
    dogru = (tahmin == etiketler).astype(float)
    sinirlar, toplam = np.linspace(0, 1, n_kutu + 1), 0.0
    for a, b in zip(sinirlar[:-1], sinirlar[1:]):
        m = (guven > a) & (guven <= b)
        if m.any():
            toplam += m.mean() * abs(dogru[m].mean() - guven[m].mean())
    return toplam

def sicaklik_bul(logitler, etiketler):
    """Doğrulama kümesinde tek parametreli sıcaklık ölçekleme (Guo vd., 2017)."""
    log_T = torch.zeros(1, requires_grad=True)
    opt = torch.optim.LBFGS([log_T], lr=0.05, max_iter=200)
    def kapanis():
        opt.zero_grad()
        kayip = F.cross_entropy(logitler / log_T.exp(), etiketler)
        kayip.backward()
        return kayip
    opt.step(kapanis)
    return log_T.exp().item()

@torch.no_grad()
def mc_dropout_tahmin(model, x, n_gecis=20):
    """Test sırasında dropout açık bırakılarak 20 ileri geçiş; entropi = belirsizlik skoru."""
    model.eval()
    for m in model.modules():
        if isinstance(m, torch.nn.Dropout):
            m.train()
    p = torch.stack([F.softmax(model(x), dim=1) for _ in range(n_gecis)])
    ort = p.mean(0)
    entropi = -(ort * ort.clamp_min(1e-12).log()).sum(1)
    return ort, entropi
