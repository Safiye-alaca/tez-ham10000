import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold

SEED = 42
meta = pd.read_csv("HAM10000_metadata.csv")   # image_id, lesion_id, dx, age, sex, localization
SINIFLAR = sorted(meta["dx"].unique())         # akiec, bcc, bkl, df, mel, nv, vasc
meta["etiket"] = meta["dx"].map({s: i for i, s in enumerate(SINIFLAR)})

# 1) Test kümesi: lezyonların ~%15'i. Aynı lezyonun tüm görüntüleri tek kümede kalır.
sgkf = StratifiedGroupKFold(n_splits=7, shuffle=True, random_state=SEED)
gel_idx, test_idx = next(sgkf.split(meta, meta["etiket"], groups=meta["lesion_id"]))
gelistirme, test = meta.iloc[gel_idx], meta.iloc[test_idx]

# 2) Doğrulama kümesi: kalan verinin ~1/6'sı, yine lezyon bazlı
sgkf = StratifiedGroupKFold(n_splits=6, shuffle=True, random_state=SEED)
egt_idx, dog_idx = next(sgkf.split(gelistirme, gelistirme["etiket"], groups=gelistirme["lesion_id"]))
egitim, dogrulama = gelistirme.iloc[egt_idx], gelistirme.iloc[dog_idx]

# Sızıntı kontrolü: hiçbir lezyon iki kümede birden olmamalı
assert not set(egitim.lesion_id) & set(test.lesion_id)
assert not set(dogrulama.lesion_id) & set(test.lesion_id)
assert not set(egitim.lesion_id) & set(dogrulama.lesion_id)
for ad, k in [("egitim", egitim), ("dogrulama", dogrulama), ("test", test)]:
    k.to_csv(f"bolme_{ad}.csv", index=False)
