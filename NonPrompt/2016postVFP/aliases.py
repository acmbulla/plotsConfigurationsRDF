#
# List of aliases to be "defined"
# This list will NOT be the actual "Alias" of RDataFrame (as useless)
# but "Define" of all this math will be performed
#
# NB: mcALL and ALL are defined in samples.py
#

eleWP='mvaFall17V2Iso_WP90_tthmva_70'
muWP='cut_Tight80x_tthmva_80'



aliases['PromptGenLepMatch2l'] = {
    'expr': '(Lepton_promptgenmatched.size() > 0 ? Lepton_promptgenmatched[0] : 0.) * (Lepton_promptgenmatched.size() > 1 ? Lepton_promptgenmatched[1] : 0.)',
    'samples': mcALL
}



# -------- lepton WP
aliases['LepWPCut'] = {
    'expr': 'LepCut2l__ele_'+eleWP+'__mu_'+muWP ,
    'samples': ALL
}

aliases['LepWPSF'] = {
    'expr': 'LepSF2l__ele_'+eleWP+'__mu_'+muWP,
    'samples': mcALL
}



# ---------------------------- btagging
#
# b tagging WPs: https://twiki.cern.ch/twiki/bin/view/CMS/BtagRecommendation106XUL16postVFP
# bWP_medium_deepB = '0.5847'
#

aliases['bVeto'] = {
    'expr' : 'ROOT::VecOps::Sum(Take(Jet_btagDeepB,CleanJet_jetIdx)[CleanJet_pt > 20 && abs(CleanJet_eta) < 2.5] > 0.5847) == 0',
    'samples': ALL
}

aliases['bReq'] = {
    'expr' : 'ROOT::VecOps::Sum(Take(Jet_btagDeepB,CleanJet_jetIdx)[CleanJet_pt > 20 && abs(CleanJet_eta) < 2.5] > 0.5847) >= 1',
    'samples': ALL
}

aliases['bVetoSF'] = {
    'expr' : 'ROOT::VecOps::Product(Take(Jet_btagSF_deepcsv_shape,CleanJet_jetIdx)[CleanJet_pt > 20 && abs(CleanJet_eta) < 2.5])',
    'samples': mcALL
}

aliases['bReqSF'] = {
    'expr' : 'ROOT::VecOps::Product(Take(Jet_btagSF_deepcsv_shape,CleanJet_jetIdx)[CleanJet_pt > 30 && abs(CleanJet_eta) < 2.5])',
    'samples': mcALL
}

aliases['btagSF'] = {
    'expr': 'bVeto*bVetoSF + bReq*bReqSF',
    'samples': mcALL
}



# --------------------------- PU weights
aliases['Jet_PUIDSF'] = {
  'expr' : 'ROOT::VecOps::Product(Jet_PUIDSF_loose[Jet_jetId>=2])',
  'samples': mcALL
}



aliases['Top_pTrw'] = {
  'expr': '(topGenPt * antitopGenPt > 0.) * (TMath::Sqrt(TMath::Exp(0.0615 - 0.0005 * topGenPt) * TMath::Exp(0.0615 - 0.0005 * antitopGenPt))) + (topGenPt * antitopGenPt <= 0.)',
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

