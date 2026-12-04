# ------------------------------------------------
# Supercut: loose preselection applied to all events
# - at least 2 leptons above 10 GeV (nLepSel), fewer than 5 in the collection
#   (the >= 5 veto stays on the full collection: it stands in for the AN's veto
#   on five or more *loose* leptons)
# - leading lepton pT > 25; the subleading > 10 is implied by nLepSel > 1
# - at least 2 jets with pT > 30 and |eta| < 5
# ------------------------------------------------
supercut = (
    '  nLepSel > 1'
    ' && Lepton_pt.size() < 5'
    ' && (Lepton_pt.size() > 0 ? Lepton_pt[0] : -99) > 25'
    ' && CleanJet_pt.size() > 1'
    ' && (CleanJet_pt.size() > 0 ? CleanJet_pt[0] : -99) > 30'
    ' && (CleanJet_pt.size() > 1 ? CleanJet_pt[1] : -99) > 30'
    ' && (CleanJet_pt.size() > 0 ? abs(CleanJet_eta[0]) : 99) < 5.0'
    ' && (CleanJet_pt.size() > 1 ? abs(CleanJet_eta[1]) : 99) < 5.0'
)
# ------------------------------------------------
# WW e VR: due leptoni di stesso segno, la stessa selezione di base, divise
# dal b-tag.
#
# Due voci di `cuts` invece di una sola con quattro categorie: la SR esce come
# istogramma suo e si usa direttamente, senza sommare categorie. Il prezzo e'
# che nanoAOD si legge due volte invece di una, perche' mkShapes srotola le
# categorie sullo stesso nodo RDataFrame ma le regioni no.
#
# Le due categorie in mjj sono DISGIUNTE (< 500 e > 500): l'inclusiva mjj > 200
# e' la loro somma, mentre categorie sovrapposte metterebbero gli stessi eventi
# due volte nella likelihood e il fit le leggerebbe come canali indipendenti.
#
# Niente taglio in detajj, da nessuna parte: la separazione VBS la fa la rete,
# e detajj e' uno dei suoi ingressi. Il taglio lo sprecherebbe due volte,
# togliendo eventi di segnale e togliendo alla rete la coda che usa.
# ------------------------------------------------
cuts['WW_joint'] = {
    'expr': (
        'nLepSel == 2'
        ' && Lepton_pt[1] > 20'
        ' && (ee && !(abs(mll - 91.2) < 15) || mumu || emu)'          # same-sign in base region
        ' && mll > 20'
        ' && PuppiMET_pt > 30'
        ' && zstar_VV < 0.75'
        ' && mjj > 200'
    ),
    'categories': {
        # Il segnale: b-veto, diviso in mjj. La categoria alta e' quella che
        # porta il segnale, la bassa vincola il fondo QCD con la stessa
        # selezione leptonica.
        'SR_lowmjj'  : 'bVeto && mjj < 500',
        'SR'         : 'bVeto && mjj > 500',
    }
}

cuts['VR_joint'] = {
    'expr': (
        'nLepSel == 2'
        ' && Lepton_pt[1] > 20'
        ' && (ee && !(abs(mll - 91.2) < 15) || mumu || emu)'          # same-sign in base region
        ' && mll > 20'
        ' && PuppiMET_pt > 30'
        ' && zstar_VV < 0.75'
        ' && mjj > 200'
    ),
    'categories': {
        # Le due VR: identiche alle SR ma con il b-tag richiesto, cioe' il
        # fondo di top e il nonprompt arricchiti nella stessa cinematica.
        'VR_lowmjj'  : 'bReq && mjj < 500',
        'VR'         : 'bReq && mjj > 500',
    }
}

# ------------------------------------------------
# Le regioni a 3 e 4 leptoni, commentate: questa passata e' a due leptoni
# soltanto. Restano qui perche' le WZ/ZZ VR servono di nuovo appena si torna a
# controllare quei fondi, e riscriverle a memoria e' come perderle.
# ------------------------------------------------
# cuts['WZ_SR'] = {
#     'expr': (
#         'nLepSel == 3'
#         ' && pt_Z1 > 25'
#         ' && pt_Z2 > 10'
#         ' && pt_W > 20'
#         ' && abs(mll_Z - 91.2) < 15'
#         ' && mlll > 100'
#         ' && PuppiMET_pt > 30'
#         ' && bVeto'
#         ' && zstar_max < 1.0'
#         ' && mjj > 500'
#         ' && detajj > 2.5'
#         ' && (eee || eem || mme || mmm)'
#     ),
#     # 'categories': {
#     #     'eee' : 'eee',
#     #     'eem' : 'eem',
#     #     'mme' : 'mme',
#     #     'mmm' : 'mmm',
#     # }
# }

# ------------------------------------------------
# Nonprompt CR (WW SR with b-tag required)
# ------------------------------------------------
# cuts['nonprompt_CR'] = {
#     'expr': (
#         'nLepSel == 2'
#         ' && Lepton_pt[1] > 20'
#         ' && (ee && !(abs(mll - 91.2) < 15) || mumu || emu)'
#         ' && mll > 20'
#         ' && PuppiMET_pt > 30'
#         ' && bReq'
#         ' && zstar_max < 0.75'
#         ' && mjj > 500'
#         ' && detajj > 2.5'
#     ),
#     # 'categories': {
#     #     'ee'   : 'ee && !(abs(mll - 91.2) < 15)',
#     #     'mumu' : 'mumu',
#     #     'emu'  : 'emu',
#     # }
# }

# ------------------------------------------------
# WZb CR (WZ SR with b-tag required)
# ------------------------------------------------
# cuts['WZb_CR'] = {
#     'expr': (
#         'nLepSel == 3'
#         ' && pt_Z1 > 25'
#         ' && pt_Z2 > 10'
#         ' && pt_W > 20'
#         ' && abs(mll_Z - 91.2) < 15'
#         ' && mlll > 100'
#         ' && PuppiMET_pt > 30'
#         ' && bReq'
#         ' && zstar_max < 1.0'
#         ' && mjj > 500'
#         ' && detajj > 2.5'
#         ' && (eee || eem || mme || mmm)'
#     ),
#     # 'categories': {
#     #     'eee' : 'eee',
#     #     'eem' : 'eem',
#     #     'mme' : 'mme',
#     #     'mmm' : 'mmm',
#     # }
# }

# ------------------------------------------------
# QCD WW Validation Regions (200 < mjj < 500, no detajj cut)
# ------------------------------------------------
# cuts['WW_VR_bveto'] = {
#     'expr': (
#         'nLepSel == 2'
#         ' && Lepton_pt[1] > 20'
#         ' && (ee && !(abs(mll - 91.2) < 15) || mumu || emu)'
#         ' && mll > 20'
#         ' && PuppiMET_pt > 30'
#         ' && bVeto'
#         ' && zstar_max < 0.75'
#         ' && mjj > 200 && mjj < 500'
#     ),
#     # 'categories': {
#     #     'ee'   : 'ee && !(abs(mll - 91.2) < 15)',
#     #     'mumu' : 'mumu',
#     #     'emu'  : 'emu',
#     # }
# }

# cuts['WW_VR_btag'] = {
#     'expr': (
#         'nLepSel == 2'
#         ' && Lepton_pt[1] > 20'
#         ' && (ee && !(abs(mll - 91.2) < 15) || mumu || emu)'
#         ' && mll > 20'
#         ' && PuppiMET_pt > 30'
#         ' && bReq'
#         ' && zstar_max < 0.75'
#         ' && mjj > 200 && mjj < 500'
#     ),
#     # 'categories': {
#     #     'ee'   : 'ee && !(abs(mll - 91.2) < 15)',
#     #     'mumu' : 'mumu',
#     #     'emu'  : 'emu',
#     # }
# }

# ------------------------------------------------
# QCD WZ Validation Regions (200 < mjj < 500, no detajj cut)
# ------------------------------------------------
# cuts['WZ_VR_bveto'] = {
#     'expr': (
#         'nLepSel == 3'
#         ' && pt_Z1 > 25'
#         ' && pt_Z2 > 10'
#         ' && pt_W > 20'
#         ' && abs(mll_Z - 91.2) < 15'
#         ' && mlll > 100'
#         ' && PuppiMET_pt > 30'
#         ' && bVeto'
#         ' && zstar_max < 1.0'
#         ' && mjj > 200 && mjj < 500'
#         ' && (eee || eem || mme || mmm)'
#     ),
#     # 'categories': {
#     #     'eee' : 'eee',
#     #     'eem' : 'eem',
#     #     'mme' : 'mme',
#     #     'mmm' : 'mmm',
#     # }
# }

# cuts['WZ_VR_btag'] = {
#     'expr': (
#         'nLepSel == 3'
#         ' && pt_Z1 > 25'
#         ' && pt_Z2 > 10'
#         ' && pt_W > 20'
#         ' && abs(mll_Z - 91.2) < 15'
#         ' && mlll > 100'
#         ' && PuppiMET_pt > 30'
#         ' && bReq'
#         ' && zstar_max < 1.0'
#         ' && mjj > 200 && mjj < 500'
#         ' && (eee || eem || mme || mmm)'
#     ),
#     # 'categories': {
#     #     'eee' : 'eee',
#     #     'eem' : 'eem',
#     #     'mme' : 'mme',
#     #     'mmm' : 'mmm',
#     # }
# }

# ------------------------------------------------
# ZZ Validation Region (4 leptons)
# AN Table 14 asks pT > 25/20/10/10. The 25 and the 20 are explicit below; the
# two 10s need no cut, because nLepSel == 4 already means four leptons above
# 10 GeV (and the supercut caps the collection at 4, so there are no others).
# Both SFOS pairs in the Z window, mjj > 500, detajj > 2.5, no MET cut, no bveto
# ------------------------------------------------
# cuts['ZZ_VR'] = {
#     'expr': (
#         'nLepSel == 4'
#         ' && pt_4l_1 > 25'
#         ' && pt_4l_2 > 20'
#         ' && abs(mll_Z1 - 91.2) < 15'
#         ' && abs(mll_Z2 - 91.2) < 15'
#         ' && mjj > 500'
#         ' && detajj > 2.5'
#         ' && zstar_max < 0.75'
#         ' && (eeee || eemm || mmmm)'
#     ),
#     # 'categories': {
#     #     'eeee' : 'eeee',
#     #     'eemm' : 'eemm',
#     #     'mmmm' : 'mmmm',
#     # }
# }


##########################################################################
# Regione di dump per l'ntupla di allenamento (solo 2022EE)
#
# Non e' una regione dell'analisi: la usa snapshot.py per scrivere le colonne
# `dnn_*` con una selezione volutamente larga. Resta qui perche' togliendola si
# rompe la produzione dell'ntupla; non entra in nessun datacard.
##########################################################################
cuts['DNN_dump'] = {
    'expr': (
        'mjj > 200'
        ' && ('
        '      (nLepSel == 2 && Lepton_pt[1] > 20 && (ee || mumu || emu) && mll > 20)'
        ' )'
    ),
}