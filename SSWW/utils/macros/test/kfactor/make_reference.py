#!/usr/bin/env python
"""Scrive kf_ref.json: la curva del k-factor e N eventi veri con la loro mjj
generata e il loro peso, calcolati con uproot+numpy. E' il riferimento contro
cui test_kfactor.cc verifica la macro.

    /opt/anaconda3/envs/hep/bin/python make_reference.py \
        --kfactor <.../VV_NLO_LO_CMS_mjj.root> \
        --snapshot <.../nanoLatino_snapshot____VBS_SSWW_WWCM_LL_*_0.root>

Serve uno snapshot (o un nanoAOD) che abbia i rami LHEPart_*.
"""
import argparse, json
import awkward as ak, numpy as np, uproot

ap = argparse.ArgumentParser()
ap.add_argument('--kfactor', required=True)
ap.add_argument('--snapshot', required=True)
ap.add_argument('--histogram', default='hWW13p6_KF_CMS')
ap.add_argument('--events', type=int, default=3000)
ap.add_argument('--out', default='kf_ref.json')
a = ap.parse_args()

h = uproot.open(a.kfactor)[a.histogram]
edges, values = h.axis().edges().tolist(), h.values().tolist()

cols = ['LHEPart_pt', 'LHEPart_eta', 'LHEPart_phi', 'LHEPart_mass',
        'LHEPart_pdgId', 'LHEPart_status']
t = uproot.open(a.snapshot)['Events'].arrays(cols, entry_stop=a.events)
events = [{k.replace('LHEPart_', ''): ak.to_list(t[k][i]) for k in cols}
          for i in range(len(t))]

m = (t.LHEPart_status == 1) & (abs(t.LHEPart_pdgId) <= 6)
pt, eta = ak.to_numpy(t.LHEPart_pt[m]), ak.to_numpy(t.LHEPart_eta[m])
phi, mass = ak.to_numpy(t.LHEPart_phi[m]), ak.to_numpy(t.LHEPart_mass[m])
px, py, pz = pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)
e = np.sqrt(px**2 + py**2 + pz**2 + mass**2)
mjj = np.sqrt(np.maximum(e.sum(1)**2 - px.sum(1)**2 - py.sum(1)**2 - pz.sum(1)**2, 0))

k = np.ones_like(mjj)
sel = mjj >= 500.
idx = np.clip(np.searchsorted(np.array(edges), mjj[sel], side='right') - 1,
              0, len(values) - 1)
k[sel] = np.array(values)[idx]

json.dump({'edges': edges, 'values': values, 'events': events,
           'mjj_ref': mjj.tolist(), 'k_ref': k.tolist()}, open(a.out, 'w'))
print('scritti %d eventi in %s' % (len(events), a.out))
