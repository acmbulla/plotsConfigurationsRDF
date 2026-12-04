# Test di `kfactor_reader_class.cc`

Verifica l'aritmetica della macro -- la mjj generata dai due quark uscenti del
record LHE, e la lettura della curva -- contro un riferimento numpy, **senza
ROOT**: gli header in `stub/` sono finti e servono solo a far compilare il ramo
del costruttore che legge il file, che il test non usa (costruisce il lettore
dai bordi e dai valori passati a mano).

```bash
# 1. il riferimento, da un file con i rami LHEPart_*
/opt/anaconda3/envs/hep/bin/python make_reference.py \
    --kfactor ../../data/kfactor/VV_NLO_LO_CMS_mjj.root \
    --snapshot <.../nanoLatino_snapshot____VBS_SSWW_WWCM_LL_..._0.root>

# 2. il test
c++ -std=c++17 -O2 -I stub -I ../.. -o test_kfactor test_kfactor.cc && ./test_kfactor
```

Ultimo esito, su 3000 eventi di `VBS_SSWW_WWCM_LL` (snapshot 2024):

```
curva: 121 bordi, 120 valori, [500, 4115]
3000 eventi, 432 sotto il pavimento (peso 1)
mjj: scarto relativo massimo 4.89e-06
k:   scarto assoluto massimo 2.98e-08
bordi: k(499.9) = 1.0000, k(1e9) = 0.7600 (ultimo bin 0.7600), k(NaN) = 1.0000
PASSATO
```

Lo scarto sulla mjj e' il riferimento che somma in float32 contro la macro che
somma in double; uno sfasamento di un bin darebbe >= 1e-4 su k, non 3e-8.
