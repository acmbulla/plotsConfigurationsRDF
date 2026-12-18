#
# List of aliases to be "defined"
# This list will NOT be the actual "Alias" of RDataFrame (as useless)
# but "Define" of all this math will be performed
#
# NB: mcALL and ALL are defined in samples.py
#

eleWP = 'cutBased_MediumID_tthMVA_Run3'
muWP  = 'cut_TightID_pfIsoTight_HWW_tthmva_67'



aliases['PromptGenLepMatch2l'] = {
    'expr': '(Lepton_promptgenmatched.size() > 0 ? Lepton_promptgenmatched[0] : 0.) * (Lepton_promptgenmatched.size() > 1 ? Lepton_promptgenmatched[1] : 0.)',
    'samples': mcALL
}



# -------- lepton WP
aliases['LepWPCut'] = {
    'expr': 'LepCut2l__ele_'+eleWP+'__mu_'+muWP ,
    'samples': ALL
}

aliases['LepWPLooseLooseCut'] = {
    'expr': 'Lepton_pdgId.size() > 1'
            ' && (abs(Lepton_pdgId[0]) == 11 ? Lepton_isTightElectron_' + eleWP + '[0] : Lepton_isTightMuon_' + muWP + '[0])'
            ' && !(abs(Lepton_pdgId[1]) == 11 ? Lepton_isTightElectron_' + eleWP + '[1] : Lepton_isTightMuon_' + muWP + '[1])',
    'samples': ALL
}


aliases['LepWPLooseTightCut'] = {
    'expr': 'Lepton_pdgId.size() > 1'
            ' && (abs(Lepton_pdgId[1]) == 11 ? Lepton_isTightElectron_' + eleWP + '[1] : Lepton_isTightMuon_' + muWP + '[1])'
            ' && !(abs(Lepton_pdgId[0]) == 11 ? Lepton_isTightElectron_' + eleWP + '[0] : Lepton_isTightMuon_' + muWP + '[0])',
    'samples': ALL
}


aliases['LepWPLooseLooseCut'] = {
    'expr': 'Lepton_pdgId.size() > 1'
            ' && !(abs(Lepton_pdgId[1]) == 11 ? Lepton_isTightElectron_' + eleWP + '[1] : Lepton_isTightMuon_' + muWP + '[1])'
            ' && !(abs(Lepton_pdgId[0]) == 11 ? Lepton_isTightElectron_' + eleWP + '[0] : Lepton_isTightMuon_' + muWP + '[0])',
    'samples': ALL
}



aliases['LepWPSF'] = {
    'expr': 'LepSF2l__ele_'+eleWP+'__mu_'+muWP,
    'samples': mcALL
}

aliases['tightCharge'] = {
    'expr': 'Lepton_pdgId.size() > 1'
            ' && (abs(Lepton_pdgId[0]) == 13 || Electron_tightCharge[Lepton_electronIdx[0]] == 2)'
            ' && (abs(Lepton_pdgId[1]) == 13 || Electron_tightCharge[Lepton_electronIdx[1]] == 2)',
    'samples': ALL
}

aliases['mumu'] = {
    'expr': 'abs(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) * abs(Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == 13*13',
    'samples': ALL
}

aliases['ee'] = {
    'expr': 'abs(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) * abs(Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == 11*11',
    'samples': ALL
}


aliases['emu'] = {
    'expr': '(abs(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) == 11) && (abs(Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == 13)',
    'samples': ALL
}

aliases['mue'] = {
    'expr': '(abs(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) == 13) && (abs(Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == 11)',
    'samples': ALL
}




# FIXME: b tagging SF not included (see SSWW, correctionlib based)



aliases['Top_pTrw'] = {
    'expr': '(topGenPt * antitopGenPt > 0.) * (TMath::Sqrt((0.103*TMath::Exp(-0.0118*topGenPt) - 0.000134*topGenPt + 0.973) * (0.103*TMath::Exp(-0.0118*antitopGenPt) - 0.000134*antitopGenPt + 0.973))) + (topGenPt * antitopGenPt <= 0.)',
    'samples': ['top']
}



#
# number of jets, used in cuts.py
# float, so that it can be also plotted (Histo1D<float>)
#
aliases['njet'] = {
    'expr': 'static_cast<float>(ROOT::VecOps::Sum(CleanJet_pt > 30))',
    'samples': ALL
}

