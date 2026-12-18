# Variabili del fit, SSWW a due leptoni.
#
# I bordi seguono la selezione: mjj da 200, i jet da 30 GeV. Gli osservabili
# della rete stanno in [0, 6): la parte interna e' la cella (LL/TL/TT x
# confidenza), la frazione e' la CDF congelata nel file dei pesi, quindi n bin
# uniformi per cella sono gli n quantili di quella cella. Solo multipli di 6.


def dnn_bins(bins_per_cell):
    """Bordi di un osservabile srotolato, con un numero di bin per cella."""
    edges = [c + k / float(n) for c, n in enumerate(bins_per_cell)
             for k in range(n)]
    return edges + [float(len(bins_per_cell))]


variables['events'] = {
    'name' : '1',
    'range': (1, 0, 2),
    'xaxis': 'events',
    'fold' : 3,
}

variables['mjj'] = {
    'name' : 'mjj',
    'range': [200, 300, 400, 500, 700, 1000, 1500, 3000],
    'xaxis': 'm_{jj} [GeV]',
    'fold' : 3,
}

variables['mll'] = {
    'name' : 'mll',
    'range': (10, 20, 320),
    'xaxis': 'm_{ll} [GeV]',
    'fold' : 3,
}

variables['ptl1'] = {
    'name' : 'Lepton_pt.size() > 0 ? Lepton_pt[0] : -9999.',
    'range': (10, 25, 225),
    'xaxis': 'p_{T}^{l1} [GeV]',
    'fold' : 3,
}

variables['ptl2'] = {
    'name' : 'Lepton_pt.size() > 1 ? Lepton_pt[1] : -9999.',
    'range': (10, 20, 120),
    'xaxis': 'p_{T}^{l2} [GeV]',
    'fold' : 3,
}

variables['etal1'] = {
    'name' : 'Lepton_pt.size() > 0 ? Lepton_eta[0] : -9999.',
    'range': (10, -2.5, 2.5),
    'xaxis': '#eta^{l1}',
    'fold' : 3,
}

variables['etal2'] = {
    'name' : 'Lepton_pt.size() > 1 ? Lepton_eta[1] : -9999.',
    'range': (10, -2.5, 2.5),
    'xaxis': '#eta^{l2}',
    'fold' : 3,
}

variables['ptj1'] = {
    'name' : 'CleanJet_pt.size() > 0 ? CleanJet_pt[0] : -9999.',
    'range': (10, 30, 330),
    'xaxis': 'p_{T}^{j1} [GeV]',
    'fold' : 3,
}

variables['ptj2'] = {
    'name' : 'CleanJet_pt.size() > 1 ? CleanJet_pt[1] : -9999.',
    'range': (10, 30, 230),
    'xaxis': 'p_{T}^{j2} [GeV]',
    'fold' : 3,
}

variables['etaj1'] = {
    'name' : 'CleanJet_pt.size() > 0 ? CleanJet_eta[0] : -9999.',
    'range': (10, -5, 5),
    'xaxis': '#eta^{j1}',
    'fold' : 3,
}

variables['etaj2'] = {
    'name' : 'CleanJet_pt.size() > 1 ? CleanJet_eta[1] : -9999.',
    'range': (10, -5, 5),
    'xaxis': '#eta^{j2}',
    'fold' : 3,
}

variables['dnn2s_flat4'] = {
    'name' : 'dnn2s_unrolled',
    'range': (24, 0, 6),
    'xaxis': 'DNN a due stadi (4 bin per cella)',
    'fold' : 0,
}

variables['dnn2s_flat5'] = {
    'name' : 'dnn2s_unrolled',
    'range': (30, 0, 6),
    'xaxis': 'DNN a due stadi (5 bin per cella)',
    'fold' : 0,
}

variables['dnn2s_tuned'] = {
    'name' : 'dnn2s_unrolled',
    'range': dnn_bins([4, 6, 3, 4, 3, 4]),
    'xaxis': 'DNN a due stadi (binning per cella)',
    'fold' : 0,
}

variables['dnn2s_cell'] = {
    'name' : 'dnn2s_cell',
    'range': (6, 0, 6),
    'xaxis': 'cella (LL/TL/TT x confidenza)',
    'fold' : 0,
}
