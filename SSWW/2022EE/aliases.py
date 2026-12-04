#
# List of aliases to be "defined"
# This list will NOT be the actual "Alias" of RDataFrame (as useless)
# but "Define" of all this math will be performed
#
#
import re
import inspect

ALL = [skey for skey in samples]
mc = [skey for skey in samples if skey not in ('DATA', 'Fake')]
lhesamples = [skey for skey in mc if skey not in ('ggWW', 'ZZ', 'WW_DPS')]

btagmaps = 'root://eosuser.cern.ch//eos/user/a/abulla/latinoRDF/plotsConfigurationsRDF/SSWW/utils/data/btag'
macros = '/eos/user/a/abulla/latinoRDF/plotsConfigurationsRDF/SSWW/utils/macros/'
fakerates = 'root://eosuser.cern.ch//eos/user/a/abulla/latinoRDF/plotsConfigurationsRDF/SSWW/utils/data/FakeRate'


#tomas kello
# eleWP = 'cutBased_LooseID_tthMVA_Run3'
eleWP = 'cutBased_MediumID_tthMVA_Run3'
muWP  = 'cut_TightID_pfIsoTight_HWW_tthmva_67'

Tag = 'ele_'+eleWP+'_mu_'+muWP

# -------- lepton multiplicity, counted above threshold
#
# AN2025_031 Sec. 4 counts leptons with pT > 10 GeV ("two, three, or four
# isolated charged leptons with pT > 10 GeV [...] Candidate events with five or
# more charged leptons satisfying the loose identification criteria are
# rejected"), while Lepton_pt.size() counts the whole collection, which reaches
# down to ~3 GeV. An event with three good leptons plus one soft spurious one is
# a 3-lepton event, not a 4-lepton one, and must not migrate out of the WZ
# regions.
#
# This works -- and switching the weights on it is safe -- only because the
# Lepton collection is pT-ordered, so the leptons above threshold are always the
# *first* nLepSel ones (verified: 0 violations in 77k events, thresholds 10, 15
# and 20 GeV). That prefix is exactly what LepCut{N}l, LepSF{N}l, SFweight{N}l
# and Lepton_promptgenmatched[0..N-1] refer to, so the tight requirement, the
# lepton SF, the global SF and the prompt gen-matching all keep pointing at the
# selected leptons and at nothing else.
ptMinLep = 10.

aliases['nLepSel'] = {
    'expr': 'Sum(Lepton_pt > %ff)' % ptMinLep,
    'samples': ALL
}

# the selected leptons themselves, for the helpers that take the collection.
# Take(v, n) with n > 0 returns the first n entries, i.e. the prefix above.
for _c in ('pt', 'eta', 'phi', 'pdgId'):
    aliases['SelLep_' + _c] = {
        'expr': 'Take(Lepton_%s, nLepSel)' % _c,
        'samples': ALL
    }

# -------- lepton WP, per lepton multiplicity
#
# Every region pins nLepSel with '==' (see cuts.py):
#     WW_SR, nonprompt_CR, WW_VR_bveto, WW_VR_btag   -> 2
#     WZ_SR, WZb_CR, WZ_VR_bveto, WZ_VR_btag         -> 3
#     ZZ_VR                                          -> 4
# so switching on that count picks exactly the multiplicity the region requires.
# A region written with '>=' instead of '==' would silently get the weight of
# whichever multiplicity the event happens to have.
#
# These four always have to agree on N -- the tight requirement, the lepton SF,
# the global SF and the prompt gen-matching. The nanoAOD provides LepCut{N}l,
# LepSF{N}l, SFweight{N}l and Lepton_promptgenmatched for N = 2, 3, 4.
nlep = 'nLepSel'

for N in (2, 3, 4):
    aliases['LepWPCut%dl' % N] = {
        'expr': 'LepCut%dl__ele_' % N + eleWP + '__mu_' + muWP,
        'samples': ALL
    }
    aliases['LepWPSF%dl' % N] = {
        'expr': 'LepSF%dl__ele_' % N + eleWP + '__mu_' + muWP,
        'samples': mc
    }
    # prompt gen-matching of the first N leptons. GenLepMatch{N}l in the nanoAOD
    # matches to *any* gen lepton, which is not what we want: a nonprompt lepton
    # matched to a gen lepton from a b decay would pass.
    aliases['PromptGenLepMatch%dl' % N] = {
        'expr': ' * '.join(
            '(Lepton_promptgenmatched.size() > %d ? Lepton_promptgenmatched[%d] : 0.)' % (i, i)
            for i in range(N)),
        'samples': mc
    }

# region-aware versions. Exactly one term survives per event, because the
# region pinned the size; an event outside 2-4 gets 0 rather than a wrong SF.
aliases['LepWPCutN'] = {
    'expr': ' + '.join('(%s == %d) * LepWPCut%dl' % (nlep, N, N) for N in (2, 3, 4)),
    'samples': ALL
}
aliases['LepWPSFN'] = {
    'expr': ' + '.join('(%s == %d) * LepWPSF%dl' % (nlep, N, N) for N in (2, 3, 4)),
    'samples': mc
}
aliases['SFweightNl'] = {
    'expr': ' + '.join('(%s == %d) * SFweight%dl' % (nlep, N, N) for N in (2, 3, 4)),
    'samples': mc
}
aliases['PromptGenLepMatchN'] = {
    'expr': ' + '.join('(%s == %d) * PromptGenLepMatch%dl' % (nlep, N, N) for N in (2, 3, 4)),
    'samples': mc
}

# the old names keep working, so samples.py and nuisances.py need no change
aliases['LepWPCut'] = {'expr': 'LepWPCutN', 'samples': ALL}
aliases['LepWPSF']  = {'expr': 'LepWPSFN',  'samples': mc}

# ------------------------------------------------
# Same-sign 2-lepton flavour aliases (WW SR)
# product is positive for same-sign pairs
# ------------------------------------------------
aliases['ee'] = {
    'expr': '(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) * (Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == 11*11',
    'samples': ALL
}
 
aliases['mumu'] = {
    'expr': '(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) * (Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == 13*13',
    'samples': ALL
}
 
aliases['emu'] = {
    'expr': '(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) * (Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == 11*13',
    'samples': ALL
}

# ------------------------------------------------
# Zeppenfeld variable: max over all leptons
# z*_l = |eta_l - (eta_j1+eta_j2)/2| / delta_eta_jj
# ------------------------------------------------
aliases['zstar_max'] = {
    'function' : 'computeZstar',
    'variables': ['SelLep_eta', 'CleanJet_eta'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}

# ------------------------------------------------
# Zeppenfeld del sistema di bosoni
# z*_VV = |eta_VV - (eta_j1+eta_j2)/2| / delta_eta_jj
# con VV = l1 + l2 + MET, e la MET presa come 4-vettore di massa nulla e
# momento longitudinale nullo (il sistema VV non e' ricostruibile, due
# neutrini). E' questo il taglio delle regioni; zstar_max resta definito
# perche' e' uno degli ingressi della rete.
# ------------------------------------------------
aliases['zstar_VV'] = {
    'function' : 'computeZstarVV',
    'variables': ['SelLep_pt', 'SelLep_eta', 'SelLep_phi',
                  '(float)PuppiMET_pt', '(float)PuppiMET_phi',
                  'CleanJet_eta'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}

# ------------------------------------------------
# WZ variables (3 leptons, exactly)
# computeWZvars returns:
#   [0] mll_Z   [1] mlll   [2] idx_W   [3] category
#   [4] pt_W    [5] pt_Z1  [6] pt_Z2   [7] proxyW_W
# Returns -9999 if not exactly 3 leptons or no SFOS pair found
# ------------------------------------------------
aliases['WZ_vars'] = {
    'function' : 'computeWZvars',
    'variables': ['SelLep_pt', 'SelLep_eta', 'SelLep_phi', 'SelLep_pdgId',
                  'PuppiMET_pt', 'PuppiMET_phi'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['mll_Z']    = { 'expr': 'WZ_vars[0]', 'samples': ALL }
aliases['mlll']     = { 'expr': 'WZ_vars[1]', 'samples': ALL }
aliases['idx_W']    = { 'expr': 'WZ_vars[2]', 'samples': ALL }
aliases['WZ_flav']  = { 'expr': 'WZ_vars[3]', 'samples': ALL }
aliases['pt_W']     = { 'expr': 'WZ_vars[4]', 'samples': ALL }
aliases['pt_Z1']    = { 'expr': 'WZ_vars[5]', 'samples': ALL }  # leading Z lepton pT
aliases['pt_Z2']    = { 'expr': 'WZ_vars[6]', 'samples': ALL }  # trailing Z lepton pT
aliases['proxyW_W'] = { 'expr': 'WZ_vars[7]', 'samples': ALL }  # mT(lW, MET)

# WZ flavour categories (Z_flav*100 + W_flav, 11=e, 13=mu)
aliases['eee'] = { 'expr': 'WZ_flav == 1111', 'samples': ALL }  # Z->ee,  W->e
aliases['eem'] = { 'expr': 'WZ_flav == 1113', 'samples': ALL }  # Z->ee,  W->mu
aliases['mme'] = { 'expr': 'WZ_flav == 1311', 'samples': ALL }  # Z->mumu, W->e
aliases['mmm'] = { 'expr': 'WZ_flav == 1313', 'samples': ALL }  # Z->mumu, W->mu

# ------------------------------------------------
# ZZ variables (4 leptons, exactly)
# computeZZvars returns:
#   [0] mll_Z1  [1] mll_Z2  [2] mllll  [3] category
#   [4] pt_4l_1 [5] pt_4l_2
# Returns -9999 if not exactly 4 leptons or fewer than 2 SFOS pairs
# ------------------------------------------------
aliases['ZZ_vars'] = {
    'function' : 'computeZZvars',
    'variables': ['SelLep_pt', 'SelLep_eta', 'SelLep_phi', 'SelLep_pdgId'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['mll_Z1']  = { 'expr': 'ZZ_vars[0]', 'samples': ALL }
aliases['mll_Z2']  = { 'expr': 'ZZ_vars[1]', 'samples': ALL }
aliases['mllll']   = { 'expr': 'ZZ_vars[2]', 'samples': ALL }
aliases['ZZ_flav'] = { 'expr': 'ZZ_vars[3]', 'samples': ALL }
aliases['pt_4l_1'] = { 'expr': 'ZZ_vars[4]', 'samples': ALL }  # leading lepton pT
aliases['pt_4l_2'] = { 'expr': 'ZZ_vars[5]', 'samples': ALL }  # subleading lepton pT

# ZZ flavour categories
aliases['eeee'] = { 'expr': 'ZZ_flav == 1111', 'samples': ALL }
aliases['eemm'] = { 'expr': 'ZZ_flav == 1113', 'samples': ALL }
aliases['mmmm'] = { 'expr': 'ZZ_flav == 1313', 'samples': ALL }

# ------------------------------------------------
# DeltaR between leptons and jets
# dr_lj[0]=dr(l1,j1), [1]=dr(l1,j2), [2]=dr(l2,j1), [3]=dr(l2,j2)
# Returns -9999 if fewer than 2 leptons or 2 jets
# ------------------------------------------------
aliases['dr_lj'] = {
    'function' : 'dr_lj',
    'variables': ['CleanJet_eta', 'CleanJet_phi', 'Lepton_eta', 'Lepton_phi'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['dr_l1j1'] = { 'expr': 'dr_lj[0]', 'samples': ALL }
aliases['dr_l1j2'] = { 'expr': 'dr_lj[1]', 'samples': ALL }
aliases['dr_l2j1'] = { 'expr': 'dr_lj[2]', 'samples': ALL }
aliases['dr_l2j2'] = { 'expr': 'dr_lj[3]', 'samples': ALL }

# ------------------------------------------------
# Invariant mass between leptons and jets
# m_lj[0]=m(l1,j1), [1]=m(l1,j2), [2]=m(l2,j1), [3]=m(l2,j2)
# Returns -9999 if fewer than 2 leptons or 2 jets
# ------------------------------------------------
aliases['m_lj'] = {
    'function' : 'm_lj',
    'variables': ['CleanJet_pt', 'CleanJet_eta', 'CleanJet_phi', 'CleanJet_jetIdx',
                  'Jet_mass', 'Lepton_pt', 'Lepton_eta', 'Lepton_phi'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['m_l1j1'] = { 'expr': 'm_lj[0]', 'samples': ALL }
aliases['m_l1j2'] = { 'expr': 'm_lj[1]', 'samples': ALL }
aliases['m_l2j1'] = { 'expr': 'm_lj[2]', 'samples': ALL }
aliases['m_l2j2'] = { 'expr': 'm_lj[3]', 'samples': ALL }

# ------------------------------------------------
# proxyW: mT(lepton + MET) for each lepton
# Only meaningful for exactly 2 leptons (WW), returns -9999 otherwise
# ------------------------------------------------
aliases['proxyW'] = {
    'function' : 'proxyW',
    'variables': ['Lepton_pt', 'Lepton_eta', 'Lepton_phi', 'PuppiMET_pt', 'PuppiMET_phi'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['proxyW_l1'] = { 'expr': 'proxyW[0]', 'samples': ALL }
aliases['proxyW_l2'] = { 'expr': 'proxyW[1]', 'samples': ALL }

# ------------------------------------------------
# mT2: analytic Cheng-Han mT2 (massless invisible)
# Only meaningful for exactly 2 leptons (WW), returns -9999 otherwise
# ------------------------------------------------
aliases['mT2'] = {
    'function' : 'mT2',
    'variables': ['Lepton_pt', 'Lepton_eta', 'Lepton_phi', 'PuppiMET_pt', 'PuppiMET_phi'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}


# Jet bins
# using Alt(CleanJet_pt, n, 0) instead of Sum(CleanJet_pt >= 30) because jet pt ordering is not strictly followed in JES-varied samples

# No jet with pt > 30 GeV
aliases['zeroJet'] = {
    'expr': 'CleanJet_pt.size() == 0 || CleanJet_pt[0] < 30.',
    'samples': ALL
}

aliases['oneJet'] = {
    'expr': 'CleanJet_pt.size() > 0 && CleanJet_pt[0] > 30.',
    'samples': ALL
}

aliases['multiJet'] = {
    'expr': 'CleanJet_pt.size() > 1 && CleanJet_pt[1] > 30.',
    'samples': ALL
}

aliases['noJetInHorn'] = {
    'expr' : 'Sum(CleanJet_pt > 30 && CleanJet_pt < 50 && abs(CleanJet_eta) > 2.5 && abs(CleanJet_eta) < 3.0) == 0',
    'samples' : ALL
}

# The fake-rate reader guards on Lepton_pt.size() == nLeptons_, so it has to be
# fed the selected leptons too. Fed the full collection while the regions pin
# nLepSel, the instances stop being mutually exclusive: in a 2-lepton region an
# event whose third lepton is below threshold has size() == 3, so the 3l
# instance fires and looks the fake rate up below the lowest pT bin of the map,
# which comes back NaN and poisons the whole histogram.
for _c, _e in (
        ('isTightMuon',     f'ROOT::VecOps::RVec<int>(Lepton_isTightMuon_{muWP})'),
        ('isTightElectron', f'ROOT::VecOps::RVec<int>(Lepton_isTightElectron_{eleWP})'),
        ('muonIdx',         'ROOT::VecOps::RVec<int>(Lepton_muonIdx)')):
    aliases['SelLep_' + _c] = {
        'expr'   : f'Take({_e}, nLepSel)',
        'samples': ['Fake'],
    }

for kind, label in [
    ('nominal',     ''),
    ('EleUp',       'EleUp'),
    ('EleDown',     'EleDown'),
    ('MuUp',        'MuUp'),
    ('MuDown',      'MuDown'),
    ('StatEleUp',   'StatEleUp'),
    ('StatEleDown', 'StatEleDown'),
    ('StatMuUp',    'StatMuUp'),
    ('StatMuDown',  'StatMuDown'),
]:
    # One instance per variation AND per multiplicity. The class handles
    # nLeptons 2 and 3 only, and its isTight_ array holds 3, so there is
    # deliberately no 4-lepton instance: in ZZ_VR the fake estimate is 0.
    # Each instance returns 0 unless the event has exactly its own lepton
    # count, so the two can simply be summed.
    for N in (2, 3):
        aliases['fakeW%dl' % N + label] = {
            # the class is compiled into the generated .cpp, not declared at runtime
            'external'     : f'{macros}fake_rate_reader_class.cc',
            # one global instance per variation, built before main()
            'linesToGlobal': [
                f'fake_rate_reader fr_reader_{N}l_{label or "nominal"}'
                f'("{eleWP}", "{muWP}", "{kind}", {N}, "std", '
                f'"{fakerates}", "2022EE_v12_pt");'
            ],
            'function'     : f'fr_reader_{N}l_{label or "nominal"}',
            # The typed Define() matches column types exactly and never converts,
            # unlike the JIT-compiled 'expr' this replaces, so each column is cast
            # to exactly what operator() declares. nCleanJet is Int_t, which
            # already matches the int parameter; pt/eta are float and Lepton_pdgId
            # is int, as VBS_functions.cpp already relies on.
            'variables'    : ['SelLep_pdgId', 'SelLep_pt', 'SelLep_eta',
                              'SelLep_isTightMuon',
                              'SelLep_isTightElectron',
                              'SelLep_muonIdx',
                              'CleanJet_pt', '(int)nCleanJet'],
            'samples'      : ['Fake'],
        }

    aliases['fakeW' + label] = {
        'expr'   : 'fakeW2l%s + fakeW3l%s' % (label, label),
        'samples': ['Fake'],
    }

#Top pT reweighting
aliases['Top_pTrw'] = {
    'expr': '(topGenPt * antitopGenPt > 0.) * (TMath::Sqrt((0.103*TMath::Exp(-0.0118*topGenPt) - 0.000134*topGenPt + 0.973) * (0.103*TMath::Exp(-0.0118*antitopGenPt) - 0.000134*antitopGenPt + 0.973))) + (topGenPt * antitopGenPt <= 0.)',
    'samples': ['top']
}


##########################################################################
# B-Tagging WP: https://btv-wiki.docs.cern.ch/ScaleFactors/Run3Summer23/
##########################################################################

# Algo / WP / WP cut
btagging_WPs = {
    "DeepFlavB" : {"loose" : "0.0614", "medium" : "0.3196", "tight" : "0.73", "xtight" : "0.8184", "xxtight" : "0.9542"},
    "RobustParTAK4B" : {"loose" : "0.0897", "medium" : "0.451", "tight" : "0.8604", "xtight" : "0.9234", "xxtight" : "0.9893"},
    "PNetB" : {"loose" : "0.0499", "medium" : "0.2605", "tight" : "0.6915", "xtight" : "0.8033", "xxtight" : "0.9664"}
}

# Algo / SF name
btagging_SFs = {
    "DeepFlavB"      : "deepjet",
    "RobustParTAK4B" : "partTransformer",
    "PNetB"          : "partNet",
}

# Algorithm and WP selection
# Il b-tag di questo anno: PNetB medium. Gli anni 2024/2025/2026 usano
# UParT medium; qui UParT non c'e' (il tagger e' quello prodotto
# nell'anno), e le mappe di efficienza esistono per 2022EE.
bAlgo = 'PNetB'
WP    = 'medium'    # ['loose','medium','tight','xtight','xxtight']

# Access information from dictionaries
bWP   = btagging_WPs[bAlgo][WP]
bSF   = btagging_SFs[bAlgo]

WP_eval = 'M' # ['L', 'M', 'T', 'XT', 'XXT']
tagger = 'particleNet'

#################
### B-tagging ###
#################

# Fixed BTV wp

# btagging MC efficiencies and SFs are read through the btagSF{flavour} object:
# - the first argument is the MC btagging efficiency root file
# - the second argument is the year from which SFs are retrieved from the POG/BTV json-pog correctionlib directory; 
#   allowed options are = ['Run3-22CDSep23-Summer22-NanoAODv12', 'Run3-22EFGSep23-Summer22EE-NanoAODv12, 'Run3-23CSep23-Summer23-NanoAODv12', 'Run3-23DSep23-Summer23BPix-NanoAODv12', 'Run3-24CDEReprocessingFGHIPrompt-Summer24-NanoAODv15']
# The btagSF{flavour}_{shift} constructor executes the actual computation
# In this you specify the WP for the computation and the tagger using the WP_eval and tagger strings.

# We assume that you heve the efficiency maps root files in your configuration, as well as the evaluation macros
# If this is not the case, swap configurations with the proper path

# path = "your/path"

eff_map_year = '2022EE' #['2022', '2022EE', '2023', '2023BPix', '2024]
year = 'Run3-22EFGSep23-Summer22EE-NanoAODv12' # ['Run3-22CDSep23-Summer22-NanoAODv12', 'Run3-22EFGSep23-Summer22EE-NanoAODv12, 'Run3-23CSep23-Summer23-NanoAODv12', 'Run3-23DSep23-Summer23BPix-NanoAODv12', 'Run3-24CDEReprocessingFGHIPrompt-Summer24-NanoAODv15']
eff_map_path = f"{btagmaps}/{eff_map_year}/bTagEff_{eff_map_year}_ttbar_{bAlgo}_{WP}.root"
# shifts_per_flavour = {
#     'bc'   : ['central', 'down', 'down_bfragmentation', 'down_correlated', 'down_fsrdef', 'down_hdamp', 'down_isrdef', 'down_jer', 'down_jes', 'down_muf', 'down_mur', 'down_pdfas', 'down_pileup', 'down_statistic', 'down_topmass', 'down_type3', 'down_uncorrelated', 'up', 'up_bfragmentation', 'up_correlated', 'up_fsrdef', 'up_hdamp', 'up_isrdef', 'up_jer', 'up_jes', 'up_muf', 'up_mur', 'up_pdfas', 'up_pileup', 'up_statistic', 'up_topmass', 'up_type3', 'up_uncorrelated'],    
#     'light': ['central', 'down', 'down_correlated', 'down_uncorrelated', 'up', 'up_correlated', 'up_uncorrelated'],
# }

# only the shifts actually used in nuisances
shifts_needed = {
    'bc'   : ['central', 'up_correlated', 'down_correlated', 'up_uncorrelated', 'down_uncorrelated'],
    'light': ['central', 'up_correlated', 'down_correlated', 'up_uncorrelated', 'down_uncorrelated'],
}

# One instance per (flavour, shift): the configuration lives in the constructor,
# so operator() takes only columns and can be used by the typed Define().
for flavour in ['bc', 'light']:
    for shift in shifts_needed[flavour]:
        btagsf = 'btagSF' + flavour + ('' if shift == 'central' else '_' + shift)
        aliases[btagsf] = {
            'external'     : f'{macros}evaluate_btagSF{flavour}.cc',
            'linesToGlobal': [
                f'btagSF{flavour} {btagsf}_inst("{eff_map_path}", "{year}", '
                f'"{WP_eval}", "{shift}", "{tagger}", "{eff_map_year}");'
            ],
            'function'     : f'{btagsf}_inst',
            # The typed Define() matches column types exactly and never converts,
            # unlike the JIT-compiled 'expr' this replaces, so every column whose
            # branch type differs from the operator() parameter is cast here:
            #   nCleanJet          is Int_t, operator() takes unsigned int
            #   Jet_hadronFlavour  is UChar_t from NanoAODv12 on, declared RVecI
            # CleanJet_pt/eta are float and CleanJet_jetIdx really is ULong64_t,
            # as VBS_functions.cpp already relies on.
            'variables'    : ['CleanJet_pt', 'CleanJet_eta', 'CleanJet_jetIdx',
                              '(unsigned int)nCleanJet',
                              'ROOT::VecOps::RVec<int>(Jet_hadronFlavour)',
                              f'Jet_btag{bAlgo}'],
            'samples'      : mc,
        }

# B tagging selections and scale factors
aliases['bVeto'] = {
    'expr': f'Sum(CleanJet_pt > 20. && abs(CleanJet_eta) < 2.5 && Take(Jet_btag{bAlgo}, CleanJet_jetIdx, -999.f) > {bWP}) == 0',
    'samples': ALL
}

aliases['bReq'] = { 
    'expr': f'Sum(CleanJet_pt > 30. && abs(CleanJet_eta) < 2.5 && Take(Jet_btag{bAlgo}, CleanJet_jetIdx, -999.f) > {bWP}) >= 1',
    'samples': ALL
}


aliases['LHEScaleWeight_vec'] = {'expr': 'ROOT::VecOps::RVec<double>(LHEScaleWeight)', 'samples': lhesamples}
aliases['LHEPdfWeight_vec']   = {'expr': 'ROOT::VecOps::RVec<double>(LHEPdfWeight)',   'samples': lhesamples}

# --------------------------- PU weights
# aliases['Jet_PUIDSF'] = {
#   'expr' : 'ROOT::VecOps::Product(Jet_PUIDSF_loose[Jet_jetId>=2])',
#   'samples': mcALL
# }
#
# aliases['Jet_PUIDSF_up'] = {
#   'expr' : 'ROOT::VecOps::Product(Jet_PUIDSF_loose_up[Jet_jetId>=2])',
#   'samples': mcALL
# }
#
# aliases['Jet_PUIDSF_down'] = {
#   'expr' : 'ROOT::VecOps::Product(Jet_PUIDSF_loose_down[Jet_jetId>=2])',
#   'samples': mcALL
# }


# see:
# https://github.com/latinos/LatinoAnalysis/blob/master/NanoGardener/python/data/formulasToAdd_MC_2017.py
#


# variations
# data/MC scale factors

# Use this for the usual SF
# Each factor switches on the same pinned size, so the product is the
# single-multiplicity weight of whichever region the event belongs to.
aliases['SFweight'] = {
    'expr': ' * '.join(['SFweightNl', 'LepWPCutN', 'LepWPSFN', 'btagSFbc', 'btagSFlight']),
    'samples': mc
}

# lepton SF variations, switched on the multiplicity like the nominal above.
# NB: the nuisances using these are currently commented out in nuisances.py.
for _tag, _flav, _wp in [('Ele', 'ele', eleWP), ('Mu', 'mu', muWP)]:
    for _var in ('Up', 'Down'):
        aliases['SFweight' + _tag + _var] = {
            'expr': ' + '.join(
                '(%s == %d) * LepSF%dl__%s_%s__%s' % (nlep, N, N, _flav, _wp, _var)
                for N in (2, 3, 4)),
            'samples': mc
        }



#
# if some variables are not defined but they are needed as inputs of the TMVA, define them!
#


# aliases['myVariableBDT'] = {
#   'variables': ["pt1", "ptj1", "mll", "njet"],
#   'function' : 'TMVA',
#   'xmlfile'  : 'code/TMVAClassification_BDTG.weights.xml',
#   'samples': ALL
# }



###############################################################################
#                                                                             #
#  DNN training block (branch DNNTraining)                                    #
#                                                                             #
#  Everything below exists only to be dumped by snapshot.py into the flat      #
#  ntuple the polarisation classifier is trained on. Nothing here is used by    #
#  cuts.py, variables.py or nuisances.py, so mkShapes is unaffected: the        #
#  aliases are Define()d and never read.                                        #
#                                                                             #
#  Two rules the rest of this file already follows, repeated because they bite  #
#  hardest here:                                                                #
#                                                                             #
#  1. Aliases are emitted in *insertion order* with no topological sort         #
#     (analysisFactory._build_aliases_ordered). This block is appended last, so  #
#     it may use anything above it; inside it, order matters.                    #
#                                                                             #
#  2. An alias whose 'expr' touches a branch the sample does not have fails at   #
#     Define() time and kills the job -- it is NOT silently dropped the way a    #
#     missing *dump* column is. So every gen-level alias is restricted to `mc`   #
#     and every LHE one to `lhesamples`.                                         #
#                                                                             #
###############################################################################

# ------------------------------------------------
# Scalar lepton kinematics
#
# SelLep_* are the pT-ordered leptons above 10 GeV (see the top of this file).
# The DNN wants a fixed-width flat row, not a jagged array, so each lepton is
# unrolled into scalars (l3 and l4 further down, for the 3l and 4l branches of
# DNN_dump). The guards return a sentinel rather than reading out of range:
# DNN_dump admits 2, 3 and 4 leptons, and these aliases are defined for every
# event the supercut lets through, whether it ends up in the file or not.
# ------------------------------------------------
for _i, _l in ((0, 'l1'), (1, 'l2')):
    aliases['dnn_%s_pt' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_pt[%d] : -1.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_eta' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_eta[%d] : -99.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_phi' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_phi[%d] : -99.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_pdgId' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_pdgId[%d] : 0' % (_i, _i),
        'samples': ALL
    }

# Charge of the same-sign pair. The LL fraction is not charge symmetric at the
# LHC (W+W+ and W-W- have different parton luminosities and different
# longitudinal fractions), so this is a genuine input, not bookkeeping.
aliases['dnn_lep_charge'] = {
    'expr': 'nLepSel > 0 ? (SelLep_pdgId[0] > 0 ? -1 : 1) : 0',
    'samples': ALL
}

# ------------------------------------------------
# The dilepton system
#
# dphill and detall are the classic LL discriminants in SSWW: the longitudinal
# W pair gives leptons that are closer in the transverse plane and more
# central, because the decay of a longitudinal W pushes the charged lepton
# along the W direction rather than against it.
# ------------------------------------------------
aliases['dnn_ptll'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)sqrt(pow(SelLep_pt[0]*cos(SelLep_phi[0]) + SelLep_pt[1]*cos(SelLep_phi[1]), 2)'
             '             + pow(SelLep_pt[0]*sin(SelLep_phi[0]) + SelLep_pt[1]*sin(SelLep_phi[1]), 2))'
             ' : -1.f'),
    'samples': ALL
}
aliases['dnn_dphill'] = {
    'expr': 'nLepSel > 1 ? (float)abs(ROOT::VecOps::DeltaPhi(SelLep_phi[0], SelLep_phi[1])) : -1.f',
    'samples': ALL
}
aliases['dnn_detall'] = {
    'expr': 'nLepSel > 1 ? (float)abs(SelLep_eta[0] - SelLep_eta[1]) : -1.f',
    'samples': ALL
}
aliases['dnn_drll'] = {
    'expr': 'nLepSel > 1 ? (float)sqrt(pow(dnn_detall, 2) + pow(dnn_dphill, 2)) : -1.f',
    'samples': ALL
}
aliases['dnn_etall'] = {
    'expr': 'nLepSel > 1 ? (float)(SelLep_eta[0] + SelLep_eta[1]) / 2.f : -99.f',
    'samples': ALL
}
# pT asymmetry of the pair. For a longitudinal pair the two leptons share the
# energy more evenly than for a transverse one.
aliases['dnn_ptAsymll'] = {
    'expr': ('nLepSel > 1 && (SelLep_pt[0] + SelLep_pt[1]) > 0.f'
             ' ? (float)(SelLep_pt[0] - SelLep_pt[1]) / (SelLep_pt[0] + SelLep_pt[1])'
             ' : -9.f'),
    'samples': ALL
}

# ------------------------------------------------
# MET and the transverse WW system
#
# The two neutrinos are not separable from PuppiMET alone; the DNN gets the
# transverse projections and the full lepton kinematics and may learn whatever
# of the longitudinal information survives. Stage 3 (the neutrino solving) is
# done offline in python from exactly these branches plus dnn_l{1,2}_*, which
# is why MET is dumped as px/py as well as pt/phi -- no trigonometry needed on
# the python side and no ambiguity about the phi convention.
# ------------------------------------------------
aliases['dnn_met_px'] = {'expr': '(float)(PuppiMET_pt * cos(PuppiMET_phi))', 'samples': ALL}
aliases['dnn_met_py'] = {'expr': '(float)(PuppiMET_pt * sin(PuppiMET_phi))', 'samples': ALL}

aliases['dnn_dphi_llMET'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)abs(ROOT::VecOps::DeltaPhi('
             '     (float)atan2(SelLep_pt[0]*sin(SelLep_phi[0]) + SelLep_pt[1]*sin(SelLep_phi[1]),'
             '                  SelLep_pt[0]*cos(SelLep_phi[0]) + SelLep_pt[1]*cos(SelLep_phi[1])),'
             '     (float)PuppiMET_phi))'
             ' : -1.f'),
    'samples': ALL
}

# mT of the whole WW system, treating the dilepton as one visible object.
aliases['dnn_mTww'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)sqrt(2.f * dnn_ptll * PuppiMET_pt * (1.f - cos(dnn_dphi_llMET)))'
             ' : -1.f'),
    'samples': ALL
}

# Smallest dphi between MET and any jet above 20 GeV: separates a real
# neutrino from jet mismeasurement, which is what the nonprompt background
# looks like at low MET.
aliases['dnn_mindphi_METjet'] = {
    'expr': ('Sum(CleanJet_pt > 20.f) > 0'
             ' ? (float)ROOT::VecOps::Min('
             '     abs(ROOT::VecOps::DeltaPhi(CleanJet_phi[CleanJet_pt > 20.f], (float)PuppiMET_phi)))'
             ' : -1.f'),
    'samples': ALL
}

# ------------------------------------------------
# The VBS tagging jets
#
# CleanJet_* is pT ordered, and the supercut already requires two jets above
# 50 GeV, so j1/j2 are the tagging pair by the analysis definition. The
# *leading-mjj* pair would be a different choice; it is not made here, because
# changing it must not mean re-running the jobs -- CleanJet_* is dumped whole
# below so the alternative pairing can be built offline.
# ------------------------------------------------
for _i, _j in ((0, 'j1'), (1, 'j2'), (2, 'j3')):
    aliases['dnn_%s_pt' % _j] = {
        'expr': 'CleanJet_pt.size() > %d ? CleanJet_pt[%d] : -1.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_eta' % _j] = {
        'expr': 'CleanJet_eta.size() > %d ? CleanJet_eta[%d] : -99.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_phi' % _j] = {
        'expr': 'CleanJet_phi.size() > %d ? CleanJet_phi[%d] : -99.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_mass' % _j] = {
        'expr': ('CleanJet_pt.size() > %d'
                 ' ? Take(Jet_mass, CleanJet_jetIdx, -1.f)[%d] : -1.f' % (_i, _i)),
        'samples': ALL
    }

aliases['dnn_dphijj'] = {
    'expr': ('CleanJet_pt.size() > 1'
             ' ? (float)abs(ROOT::VecOps::DeltaPhi(CleanJet_phi[0], CleanJet_phi[1])) : -1.f'),
    'samples': ALL
}
aliases['dnn_drjj'] = {
    'expr': ('CleanJet_pt.size() > 1'
             ' ? (float)sqrt(pow(CleanJet_eta[0] - CleanJet_eta[1], 2) + pow(dnn_dphijj, 2)) : -1.f'),
    'samples': ALL
}
aliases['dnn_ptjj'] = {
    'expr': ('CleanJet_pt.size() > 1'
             ' ? (float)sqrt(pow(CleanJet_pt[0]*cos(CleanJet_phi[0]) + CleanJet_pt[1]*cos(CleanJet_phi[1]), 2)'
             '             + pow(CleanJet_pt[0]*sin(CleanJet_phi[0]) + CleanJet_pt[1]*sin(CleanJet_phi[1]), 2))'
             ' : -1.f'),
    'samples': ALL
}
# Sign of eta_j1 * eta_j2: VBS puts the two tagging jets in opposite
# hemispheres, QCD-induced production does not.
aliases['dnn_etaProdjj'] = {
    'expr': 'CleanJet_pt.size() > 1 ? (float)(CleanJet_eta[0] * CleanJet_eta[1]) : -99.f',
    'samples': ALL
}

# ------------------------------------------------
# Zeppenfeld / centrality
#
# zstar_max is already defined above (the analysis cut variable). These are the
# per-object versions the DNN can use without the max() collapsing them, plus
# the Zeppenfeld of a third jet, which is the central-jet-veto information in
# continuous form.
# ------------------------------------------------
aliases['dnn_zepp_l1'] = {
    'expr': ('nLepSel > 0 && CleanJet_pt.size() > 1 && abs(CleanJet_eta[0] - CleanJet_eta[1]) > 0.f'
             ' ? (float)abs(SelLep_eta[0] - 0.5f*(CleanJet_eta[0] + CleanJet_eta[1]))'
             '   / (float)abs(CleanJet_eta[0] - CleanJet_eta[1])'
             ' : -1.f'),
    'samples': ALL
}
aliases['dnn_zepp_l2'] = {
    'expr': ('nLepSel > 1 && CleanJet_pt.size() > 1 && abs(CleanJet_eta[0] - CleanJet_eta[1]) > 0.f'
             ' ? (float)abs(SelLep_eta[1] - 0.5f*(CleanJet_eta[0] + CleanJet_eta[1]))'
             '   / (float)abs(CleanJet_eta[0] - CleanJet_eta[1])'
             ' : -1.f'),
    'samples': ALL
}
aliases['dnn_zepp_ll'] = {
    'expr': ('nLepSel > 1 && CleanJet_pt.size() > 1 && abs(CleanJet_eta[0] - CleanJet_eta[1]) > 0.f'
             ' ? (float)abs(dnn_etall - 0.5f*(CleanJet_eta[0] + CleanJet_eta[1]))'
             '   / (float)abs(CleanJet_eta[0] - CleanJet_eta[1])'
             ' : -1.f'),
    'samples': ALL
}
aliases['dnn_zepp_j3'] = {
    'expr': ('CleanJet_pt.size() > 2 && abs(CleanJet_eta[0] - CleanJet_eta[1]) > 0.f'
             ' ? (float)abs(CleanJet_eta[2] - 0.5f*(CleanJet_eta[0] + CleanJet_eta[1]))'
             '   / (float)abs(CleanJet_eta[0] - CleanJet_eta[1])'
             ' : -1.f'),
    'samples': ALL
}
# R_pT: the standard VBS balance variable.
aliases['dnn_Rpt'] = {
    'expr': ('nLepSel > 1 && CleanJet_pt.size() > 1'
             ' ? (float)(SelLep_pt[0]*SelLep_pt[1]) / (float)(CleanJet_pt[0]*CleanJet_pt[1])'
             ' : -1.f'),
    'samples': ALL
}

# ------------------------------------------------
# Hadronic activity and b tagging
#
# bVeto / bReq are booleans above; the DNN gets the counts instead, so the
# working point stays changeable downstream.
# ------------------------------------------------
for _thr in (20, 30, 50):
    aliases['dnn_njet%d' % _thr] = {
        'expr': 'Sum(CleanJet_pt > %d.f && abs(CleanJet_eta) < 5.0)' % _thr,
        'samples': ALL
    }
aliases['dnn_ht_jets'] = {
    'expr': 'Sum(CleanJet_pt[CleanJet_pt > 20.f && abs(CleanJet_eta) < 5.0])',
    'samples': ALL
}
aliases['dnn_nbjet'] = {
    'expr': (f'Sum(CleanJet_pt > 20. && abs(CleanJet_eta) < 2.5'
             f' && Take(Jet_btag{bAlgo}, CleanJet_jetIdx, -999.f) > {bWP})'),
    'samples': ALL
}
# The largest b-tag discriminant among the central jets, so the WP itself can
# be moved offline rather than being frozen into the ntuple.
aliases['dnn_maxbtag'] = {
    'expr': (f'Sum(CleanJet_pt > 20. && abs(CleanJet_eta) < 2.5) > 0'
             f' ? (float)ROOT::VecOps::Max('
             f'     Take(Jet_btag{bAlgo}, CleanJet_jetIdx, -999.f)'
             f'     [CleanJet_pt > 20. && abs(CleanJet_eta) < 2.5])'
             f' : -1.f'),
    'samples': ALL
}

# ------------------------------------------------
# B-TAGGER SCAN -- 2022EE only
#
# The point of this year's dump is to decide which tagger and which working
# point the b veto should use. Three things are needed for that, and they are
# NOT equally cheap, which is what fixes the shape of this block:
#
# 1. THE DISCRIMINANTS ARE FREE. Jet_btagDeepFlavB, Jet_btagRobustParTAK4B and
#    Jet_btagPNetB are branches of the same input file; snapshot.py dumps all
#    three whole. With CleanJet_pt / _eta / _jetIdx, any count at any threshold
#    is then an offline one-liner, so no choice of WP is frozen into the tree.
#
# 2. THE COUNTS ARE CHEAP, SO THE COMMON ONES ARE PRE-COOKED. One count and one
#    boolean veto per (tagger, WP), three WPs each: an int and a bool per
#    combination, i.e. ~15 B/event for the nine of them. Redundant with point 1
#    on purpose -- it is the difference between a scan that is a groupby and a
#    scan that is a rewrite of the selection.
#
# 3. THE SCALE FACTORS ARE NOT REPRODUCIBLE OFFLINE, and this is the whole
#    reason the b-tag efficiency maps had to be measured for every WP first.
#    btagSF{bc,light} is the method-1a event weight
#        prod_(tagged) SF_i * prod_(untagged) (1 - eff_i*SF_i)/(1 - eff_i)
#    which needs correctionlib from cvmfs AND our own efficiency map, both of
#    which live inside the job. In a b-VETOED event the tagged product is
#    empty, so 100% of the weight comes from eff: the choice of tagger and WP
#    moves the weight through a map that only exists in C++. There is no way
#    to redo it from the tree.
#
#    So the weight is dumped per combination, nominal only: comparing taggers
#    needs the central weight, and the up/down shifts are a property of the
#    combination that gets chosen, to be dumped in a second pass once it is.
#
# WPs: loose, medium, xxtight. Not tight / xtight -- loose and medium are the
# plausible veto points, xxtight is the opposite end of the lever (b-eff 46-50%
# instead of 94%) and says how much of the top rejection is actually bought by
# tightening. The two intermediate points would interpolate between numbers we
# already have.
#
# The map file names are exactly what utils/btagEff/bTagEff.cc wrote, and all
# 15 (tagger, WP) maps for 2022EE exist. A combination whose map is missing is
# NOT a silent zero: btagSF{bc,light} aborts the job on a map it cannot open.
#
# WP_eval vs WP: the C++ helper does not use the thresholds in btagging_WPs at
# all -- it asks correctionlib for the threshold of the WP named by its
# WP_eval argument (<tagger>_wp_values). The two tables therefore have to agree
# on what "loose" means, and the single-letter codes below are the mapping.
#
# NOT VERIFIED HERE: that the 2022EE BTV json carries XT/XXT for all three
# taggers. It is on cvmfs, which this machine cannot see. If a WP is absent,
# correctionlib throws when the global instance is constructed, i.e. the job
# dies at startup with a correctionlib message naming the key -- loud, not
# silent, and cured by dropping 'xxtight' from dnn_btag_wps below.
# ------------------------------------------------
dnn_btag_algos = ['DeepFlavB', 'RobustParTAK4B', 'PNetB']
dnn_btag_wps   = ['loose', 'medium', 'xxtight']

# btagging_WPs key -> the code correctionlib uses in <tagger>_wp_values
_dnn_wp_eval = {'loose'  : 'L',  'medium': 'M', 'tight': 'T',
                'xtight' : 'XT', 'xxtight': 'XXT'}

# Jet_btag<algo> branch suffix -> the correctionlib CorrectionSet name.
# These are the three listed next to `tagger` above; btagging_SFs is a
# different naming (deepjet / partTransformer / partNet) used for nuisance
# labels, and feeding those to cset->at() would raise a missing-key.
_dnn_corr_tagger = {'DeepFlavB'      : 'deepJet',
                    'RobustParTAK4B' : 'robustParticleTransformer',
                    'PNetB'          : 'particleNet'}

for _algo in dnn_btag_algos:
    # Per-jet and maximum discriminant among the central jets, one triplet per
    # tagger. dnnJetBtag takes the discriminant array as an argument, so the
    # same compiled helper serves all three; -9999 means "no central jet",
    # which for a VBS event is information and not a defect.
    aliases['dnn_btagsum_%s' % _algo] = {
        'function' : 'dnnJetBtag',
        'variables': ['CleanJet_jetIdx', 'Jet_btag%s' % _algo,
                      'CleanJet_pt', 'CleanJet_eta'],
        'external' : '../utils/macros/VBS_functions.cpp',
        'samples'  : ALL
    }
    for _k, _n in ((0, 'j1'), (1, 'j2'), (2, 'max')):
        aliases['dnn_btag_%s_%s' % (_n, _algo)] = {
            'expr': 'dnn_btagsum_%s[%d]' % (_algo, _k),
            'samples': ALL
        }

    for _wp in dnn_btag_wps:
        _thr = btagging_WPs[_algo][_wp]
        aliases['dnn_nbjet_%s_%s' % (_algo, _wp)] = {
            'expr': ('Sum(CleanJet_pt > 20. && abs(CleanJet_eta) < 2.5'
                     ' && Take(Jet_btag%s, CleanJet_jetIdx, -999.f) > %s)'
                     % (_algo, _thr)),
            'samples': ALL
        }
        aliases['dnn_bveto_%s_%s' % (_algo, _wp)] = {
            'expr': 'dnn_nbjet_%s_%s == 0' % (_algo, _wp),
            'samples': ALL
        }

# The scale factors. One global instance per (flavour, tagger, WP): every
# configuration argument is a constructor argument, so operator() takes only
# columns and the typed Define() can be used -- the same pattern as the
# analysis btagSF above, and the reason none of these can be an 'expr'.
#
# The (DeepFlavB, loose) pair duplicates the analysis btagSFbc / btagSFlight
# on purpose: the scan is uniform, the duplicate costs one more map read at
# startup, and having it under the same naming as the other eight means the
# comparison offline is a loop and not a special case.
for _algo in dnn_btag_algos:
    for _wp in dnn_btag_wps:
        _map = (f'{btagmaps}/{eff_map_year}/bTagEff_{eff_map_year}'
                f'_ttbar_{_algo}_{_wp}.root')
        for _flavour in ('bc', 'light'):
            _name = f'dnn_btagSF{_flavour}_{_algo}_{_wp}'
            aliases[_name] = {
                'external'     : f'{macros}evaluate_btagSF{_flavour}.cc',
                'linesToGlobal': [
                    f'btagSF{_flavour} {_name}_inst("{_map}", "{year}", '
                    f'"{_dnn_wp_eval[_wp]}", "central", '
                    f'"{_dnn_corr_tagger[_algo]}", "{eff_map_year}");'
                ],
                'function'     : f'{_name}_inst',
                # Same casts as the analysis instance: nCleanJet is Int_t and
                # Jet_hadronFlavour is UChar_t, and the typed Define() never
                # converts on its own.
                'variables'    : ['CleanJet_pt', 'CleanJet_eta',
                                  'CleanJet_jetIdx',
                                  '(unsigned int)nCleanJet',
                                  'ROOT::VecOps::RVec<int>(Jet_hadronFlavour)',
                                  f'Jet_btag{_algo}'],
                'samples'      : mc,
            }

# ------------------------------------------------
# Lepton-jet geometry
#
# dr_lj / m_lj above give the four (lepton, jet) combinations as arrays; these
# are the two that matter for the nonprompt background, as scalars.
# ------------------------------------------------
aliases['dnn_drl1j_min'] = {
    'expr': 'nLepSel > 0 && CleanJet_pt.size() > 1 ? (float)std::min(dr_lj[0], dr_lj[1]) : -1.f',
    'samples': ALL
}
aliases['dnn_drl2j_min'] = {
    'expr': 'nLepSel > 1 && CleanJet_pt.size() > 1 ? (float)std::min(dr_lj[2], dr_lj[3]) : -1.f',
    'samples': ALL
}

# ------------------------------------------------
# Weight decomposition -- the INFERNO ingredients
#
# my_sample_weight (added automatically by mkSnapshot) is the product of
# everything. INFERNO needs the *factors* separately, because the loss has to
# re-weight an event under a shifted nuisance without re-running the jobs: a
# single collapsed number cannot be un-multiplied. Each factor below is dumped
# as its own branch so the varied weight is
#     w_shifted = my_sample_weight / f_nominal * f_shifted
# computed in python.
#
# The btagSF*_{up,down}_{correlated,uncorrelated} aliases already exist above,
# built from `shifts_needed`; they are simply listed in snapshot.py. If a
# nuisance is wanted that is not in `shifts_needed`, add the shift there first
# or the alias will not exist and the column will be silently dropped from the
# dump (see snapshot.py).
# ------------------------------------------------
aliases['dnn_w_xs']     = {'expr': 'XSWeight',    'samples': mc}
aliases['dnn_w_sf']     = {'expr': 'SFweight',    'samples': mc}
aliases['dnn_w_lepsf']  = {'expr': 'LepWPSFN',    'samples': mc}
aliases['dnn_w_lepcut'] = {'expr': 'LepWPCutN',   'samples': ALL}
aliases['dnn_w_glob']   = {'expr': 'SFweightNl',  'samples': mc}
aliases['dnn_w_match']  = {'expr': 'PromptGenLepMatchN', 'samples': mc}

# ------------------------------------------------
# Gen-level truth for the polarisation target
#
# Stages 0 and 1 do not need any of this: the LL / TL / TT label is the *sample*
# the event came from (VBS_SSWW_WWCM_LL / _TL / _TT), and the sample name is in
# the output file name, not in the tree -- see snapshot.py.
#
# Stage 3 does need it: reconstructing the W decay and checking the
# reconstruction against truth requires the gen W bosons and the gen leptons.
# LHEPart_* is the cheapest handle (a handful of entries, the hard-process
# final state) and is enough to build both W four-momenta and cos(theta*).
#
# UNVERIFIED: no file was opened to confirm these branches survive the latino
# skim. Check before submitting -- see the recipe at the bottom of snapshot.py.
# A missing branch here is harmless (the dump drops unknown columns silently)
# but it means stage 3 has no truth, which you would only find out much later.
# ------------------------------------------------
# No alias is defined over LHEPart_*: an alias touching a branch that is not
# there is a crash, while a *dump column* that is not there is silently
# dropped. So the LHE block is listed as raw branch names in snapshot.py,
# which fails soft, and the four-vector algebra is done offline in python.

# ------------------------------------------------
# Third and fourth lepton, as scalars
#
# The dump region DNN_dump is the union of the 2l, 3l and 4l branches, so the
# flat row has to be wide enough for four leptons. Events with fewer get the
# sentinel, which is what tells the loader to mask these columns rather than
# treat -1 as a measurement.
# ------------------------------------------------
for _i, _l in ((2, 'l3'), (3, 'l4')):
    aliases['dnn_%s_pt' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_pt[%d] : -1.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_eta' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_eta[%d] : -99.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_phi' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_phi[%d] : -99.f' % (_i, _i),
        'samples': ALL
    }
    aliases['dnn_%s_pdgId' % _l] = {
        'expr': 'nLepSel > %d ? SelLep_pdgId[%d] : 0' % (_i, _i),
        'samples': ALL
    }

# ------------------------------------------------
# Angular variables
#
# The observable the measurement is defined by is cos(theta*), the polar
# angle of the charged lepton in its own W rest frame against the W flight
# direction. It is NOT here, and not by oversight: two neutrinos are six
# unknowns, MET and the two m(l nu) = m_W give four constraints, so what is
# left is a two-parameter family and not a discrete ambiguity. Closing it is
# a prescription; the prescription stays offline, where changing it costs a
# re-read and not a resubmission, and the ingredients (both leptons, MET as
# px/py) are dumped for it.
#
# This is also what the field does. The ATLAS same-sign WW polarisation
# analysis, arXiv:2503.11317, reconstructs no neutrino and uses no
# cos(theta*): its DNN inputs are transverse masses, dphi, deta, dR, dy, the
# Zeppenfeld variables and the jet/lepton kinematics. Everything in their
# Table 2 is in this file, and the three they have that were missing --
# dphi(j, l1), dphi(MET, l), the projected mTo and the rapidity gap dyjj --
# are added below.
#
# cosThetaCS and cosThetaHel are ONE number each, for the pair, not one per
# lepton: in the rest frame of (l1 + l2) the two momenta are exactly back to
# back, so the subleading lepton gives exactly minus the leading one and a
# second branch would carry no information. Take |cos| if an ordering-
# independent variable is wanted.
# ------------------------------------------------
aliases['lep_angles'] = {
    'function' : 'computeLeptonAngles',
    'variables': ['SelLep_pt', 'SelLep_eta', 'SelLep_phi', 'SelLep_pdgId'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['dnn_cosThetaCS']  = {'expr': 'lep_angles[0]', 'samples': ALL}
aliases['dnn_cosThetaHel'] = {'expr': 'lep_angles[1]', 'samples': ALL}

# Rapidity gap of the tagging jets. detajj (pseudorapidity) is what the
# analysis regions cut on and it stays; this is what the ATLAS DNN uses, and
# for a massive jet the two are not the same.
aliases['dnn_dyjj'] = {
    'function' : 'deltaYjj',
    'variables': ['CleanJet_pt', 'CleanJet_eta',
                  'Take(Jet_mass, CleanJet_jetIdx, 0.f)'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}

# dphi between each tagging jet and the leading lepton, and between MET and
# each lepton. ATLAS Table 2 keeps these separately from the dR and the
# Zeppenfeld variables because they carry the azimuthal correlation that the
# rapidity-based ones integrate over.
for _n, _i in (('j1', 0), ('j2', 1)):
    aliases['dnn_dphi_%sl1' % _n] = {
        'expr': ('CleanJet_pt.size() > %d && nLepSel > 0'
                 ' ? (float)abs(ROOT::VecOps::DeltaPhi(CleanJet_phi[%d], SelLep_phi[0]))'
                 ' : -1.f' % (_i, _i)),
        'samples': ALL
    }
for _n, _i in (('l1', 0), ('l2', 1)):
    aliases['dnn_dphi_MET%s' % _n] = {
        'expr': ('nLepSel > %d'
                 ' ? (float)abs(ROOT::VecOps::DeltaPhi(SelLep_phi[%d], (float)PuppiMET_phi))'
                 ' : -1.f' % (_i, _i)),
        'samples': ALL
    }

# Smallest dR between any selected lepton and any jet above 30 GeV. The
# per-lepton versions (dnn_drl1j_min, dnn_drl2j_min) are over the two tagging
# jets only; this one is over the whole jet collection, which is what catches
# a lepton sitting inside a soft jet -- the nonprompt signature.
aliases['dnn_drlj_min'] = {
    'function' : 'minDeltaRLepJet',
    'variables': ['SelLep_eta', 'SelLep_phi',
                  'CleanJet_pt', 'CleanJet_eta', 'CleanJet_phi'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}

# Projected / total transverse mass, ATLAS Table 2:
#   mTo = sqrt( (ptl1 + ptl2 + MET)^2 - |ptvec_l1 + ptvec_l2 + METvec|^2 )
# Distinct from dnn_mTww, which treats the dilepton as one visible object;
# this one keeps the two leptons separate in the scalar term, so it responds
# differently to a configuration where the leptons are back to back.
aliases['dnn_vsum_px'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)(SelLep_pt[0]*cos(SelLep_phi[0]) + SelLep_pt[1]*cos(SelLep_phi[1])'
             '           + PuppiMET_pt*cos(PuppiMET_phi))'
             ' : -9999.f'),
    'samples': ALL
}
aliases['dnn_vsum_py'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)(SelLep_pt[0]*sin(SelLep_phi[0]) + SelLep_pt[1]*sin(SelLep_phi[1])'
             '           + PuppiMET_pt*sin(PuppiMET_phi))'
             ' : -9999.f'),
    'samples': ALL
}
aliases['dnn_mTo'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)sqrt(std::max(0.,'
             '     pow((double)(SelLep_pt[0] + SelLep_pt[1] + PuppiMET_pt), 2)'
             '   - pow((double)dnn_vsum_px, 2) - pow((double)dnn_vsum_py, 2)))'
             ' : -1.f'),
    'samples': ALL
}

###############################################################################
#                                                                             #
#  is_<region> -- analysis-region membership, as branches                      #
#                                                                             #
#  mkSnapshot filters on ONE region per run (cut_to_dump), so DNN_dump is the   #
#  union of everything in cuts.py and the regions themselves have to travel     #
#  with the event. Each becomes a boolean column, so the signal region, the     #
#  control regions and the validation regions are all carved out of the same    #
#  files offline:                                                               #
#                                                                             #
#      sr = df[df.is_WW_SR]                                                     #
#      cr = df[df.is_nonprompt_CR]                                              #
#                                                                             #
#  That is what stage 4 needs: a nuisance-aware likelihood has to hold the      #
#  control regions that constrain its nuisances, and they must come from the    #
#  same event sample as the signal region or the correlations are wrong.        #
#                                                                             #
#  The expressions are READ FROM `cuts`, not copied. load_config_files()        #
#  exec's cuts.py before aliases.py and injects the resulting dict here         #
#  (analysisFactory.py:61-63), so a region edited in cuts.py changes its flag    #
#  with it and the two cannot drift apart. The same loop also unrolls           #
#  'categories' into is_<region>_<category>, matching what mkShapes does to      #
#  the region names, so the flags keep meaning the same thing if the flavour    #
#  splits in cuts.py are ever uncommented.                                      #
#                                                                             #
#  DNN_dump itself is skipped: it is true by construction for every event in    #
#  the file, so the column would carry no information.                          #
#                                                                             #
#  Ordering note: this block is last in aliases.py on purpose. Aliases are      #
#  emitted in insertion order with no topological sort, and these expressions   #
#  use zstar_max, mll_Z, pt_Z1, bVeto and the rest, every one of which is       #
#  defined above.                                                               #
#                                                                             #
###############################################################################

# -------- per-event key for the snapshot
#
# (run, luminosityBlock, event) is NOT unique in these samples -- measured 500
# distinct triplets over 1500 rows on the signal, i.e. the event ids collide.
# rdfentry_ is the entry index in the dataframe, which is what make_dataset.py
# actually needs to match a varied tree back to the nominal one.
#
# Two properties that were checked rather than assumed:
# - with multithreading and a TChain over several files it is the GLOBAL entry
#   in the chain: 1500 distinct values over 1500 rows, no collisions.
# - with Range() and IMT off (the era splitting) it reports the true entry of
#   the file, not of the slice: Range(40, 80) gives 40..79, not 0..39, so two
#   eras of the same file cannot collide.
#
# Scope: rdfentry_ is unique WITHIN A JOB. A sample whose input files are split
# across jobs restarts the count in each one, so the key is
# (output file path, dnn_entry) -- make_dataset.py already parses the file
# path, so this is fine, but it is an implicit assumption. To make it explicit
# in the data instead, mkSnapshot would have to emit
#   .DefinePerSample("dnn_file_id",
#        "(ULong64_t)std::hash<std::string>{}(rdfsampleinfo_.AsString())")
# which is a framework change in latinoRDF, not something aliases.py can do
# (DefinePerSample is not one of the alias kinds).
#
# Placed before the region flags below, which is also before any cut and before
# the Range(): aliases are emitted in insertion order ahead of booking_logic.
aliases['dnn_entry'] = {'expr': 'rdfentry_', 'samples': ALL}

_dump_region = 'DNN_dump'

for _cutName, _cut in cuts.items():
    if _cutName == _dump_region:
        continue
    _expr = _cut['expr'] if isinstance(_cut, dict) else _cut
    aliases['is_' + _cutName] = {'expr': '(' + _expr + ')', 'samples': ALL}
    for _catName, _cat in (_cut.get('categories', {}) if isinstance(_cut, dict) else {}).items():
        aliases['is_%s_%s' % (_cutName, _catName)] = {
            'expr': '(' + _expr + ') && (' + _cat + ')',
            'samples': ALL
        }

##########################################################################
# La rete di polarizzazione
#
# Il modello a due stadi esportato dal progetto DNN (115x64x32, senza UParT,
# allenato con il b-veto medium applicato): lo stadio 1 separa
# segnale e fondo, lo stadio 2 separa LL/TL/TT. `dnn_reader_class.cc` legge il
# file dei pesi -- preprocessing, strati densi, mediane di imputazione e la CDF
# per lo srotolamento -- e non serve ne torch ne ONNX.
#
# PROVVISORIO: la rete e' allenata sul 2024 e viene usata su TUTTI gli anni.
# Il blocco e' identico in ogni anno, anche nel file dei pesi. Due conseguenze
# da tenere a mente leggendo i risultati:
#
#   - le soglie delle celle e la CDF dello srotolamento sono quelle del 2024,
#     quindi nei bin degli altri anni il segnale non e' piatto per costruzione
#     come lo e' nel 2024. I bin restano bin, il fit resta valido, ma la
#     dichiarazione "n bin uniformi = n quantili" vale solo nel 2024.
#
# I 38 ingressi: quasi tutti sono rami del nanoAOD o espressioni di una riga.
# Sono un sottoinsieme esatto dei 42 del modello precedente, nello stesso
# ordine relativo: sono cadute le quattro che usavano il b-tag e la dyjj
# (dnn_dyjj, dnn_j1/j2_btagUParTAK4B, dnn_btag_max20). Di conseguenza la rete
# non guarda piu' nessuna variabile di b-tagging -- il b-veto e' nella
# selezione, non fra gli ingressi -- e la differenza fra UParT (nanoAOD v15,
# 2024/25/26) e PNetB (v12, 2022/23) non la tocca piu' in nessun modo. Vale
# ancora che l'ordine conta: il reader legge il vettore per posizione.
# Due NON si possono sostituire col ramo omonimo, perche' `dphill` e `dphijj`
# del nanoAOD sono CON SEGNO mentre la rete ha visto il valore assoluto: da qui
# i due alias `abs*` qui sotto, che sono quantita' nuove, non duplicati.
#
# SENTINELLE. Una sentinella non e' un difetto da rattoppare: dice "questa
# quantita' non esiste per questo evento", e il reader imputa la mediana del
# fold di training e alza un indicatore di assenza. Ne riconosce tre (-9999,
# -1, -99); il nanoAOD per qualcuna usa -999.9, che il reader prenderebbe per
# un valore buono. `_absent` mappa tutto cio' che sta sotto -90 su -9999:
# equivalente sui dati di training (nessuno di questi ingressi sta legittima-
# mente sotto -90) e innocuo su tutto il resto.
#
# I PESI stanno in utils/data/dnn, una copia sola per tutti gli anni, letta via
# xrootd come le mappe di b-tag e di fake rate. La directory NON e' tracciata,
# ed e' voluto: un checkout cancella i file tracciati che il branch di arrivo
# non ha, ed e' cosi' che una volta sono spariti i pesi sotto i job in corsa
# ("dnn_reader: cannot open ..."). Quello che git non conosce, git non lo
# cancella. Il nome del file dice quale modello e': dopo un riesporto va
# ricopiato qui, altrimenti i job continuano a leggere la rete vecchia senza
# dire niente.
##########################################################################

dnnweights = 'root://eosuser.cern.ch//eos/user/a/abulla/latinoRDF/plotsConfigurationsRDF/SSWW/utils/data/dnn'

def _absent(expr):
    """Normalise a branch's own sentinel onto one the reader recognises."""
    return '(float)((%s) > -90.f ? (%s) : -9999.f)' % (expr, expr)


def _jet(i, var, sentinel):
    """A pT-ordered CleanJet scalar; CleanJet_* has no flat nanoAOD copy."""
    return '(float)(CleanJet_pt.size() > %d ? CleanJet_%s[%d] : %s)' % (i, var, i, sentinel)


def _jet_mass(i):
    return ('(float)(CleanJet_pt.size() > %d'
            ' ? Take(Jet_mass, CleanJet_jetIdx, -1.f)[%d] : -1.f)' % (i, i))


# -- the two that differ from the nanoAOD branch of the same name -------------
#
# |dphi|, which is what the networks saw. The guard matters: abs(-9999) is
# +9999, which is a perfectly good-looking number and would be fed to the
# network as one.
aliases['absdphill'] = {
    'expr': '(float)(dphill > -90.f ? abs(dphill) : -9999.f)',
    'samples': ALL
}
aliases['absdphijj'] = {
    'expr': '(float)(dphijj > -90.f ? abs(dphijj) : -9999.f)',
    'samples': ALL
}

# -- quantities the nanoAOD does not have -------------------------------------

# Zeppenfeld per object. zstar_max above is these two collapsed by a max();
# the networks get both separately.
aliases['zepp_l1'] = {
    'expr': ('nLepSel > 0 && CleanJet_pt.size() > 1 && abs(CleanJet_eta[0] - CleanJet_eta[1]) > 0.f'
             ' ? (float)abs(SelLep_eta[0] - 0.5f*(CleanJet_eta[0] + CleanJet_eta[1]))'
             '   / (float)abs(CleanJet_eta[0] - CleanJet_eta[1])'
             ' : -1.f'),
    'samples': ALL
}
aliases['zepp_l2'] = {
    'expr': ('nLepSel > 1 && CleanJet_pt.size() > 1 && abs(CleanJet_eta[0] - CleanJet_eta[1]) > 0.f'
             ' ? (float)abs(SelLep_eta[1] - 0.5f*(CleanJet_eta[0] + CleanJet_eta[1]))'
             '   / (float)abs(CleanJet_eta[0] - CleanJet_eta[1])'
             ' : -1.f'),
    'samples': ALL
}

# R_pT, the standard VBS balance variable.
aliases['Rpt'] = {
    'expr': ('nLepSel > 1 && CleanJet_pt.size() > 1'
             ' ? (float)(SelLep_pt[0]*SelLep_pt[1]) / (float)(CleanJet_pt[0]*CleanJet_pt[1])'
             ' : -1.f'),
    'samples': ALL
}

# pT asymmetry of the pair: a longitudinal pair shares the energy more evenly.
aliases['ptAsymll'] = {
    'expr': ('nLepSel > 1 && (SelLep_pt[0] + SelLep_pt[1]) > 0.f'
             ' ? (float)(SelLep_pt[0] - SelLep_pt[1]) / (SelLep_pt[0] + SelLep_pt[1])'
             ' : -9.f'),
    'samples': ALL
}

# ATLAS Table 2's projected transverse mass. Distinct from `mth`, which treats
# the dilepton as one visible object; this keeps the two leptons separate in
# the scalar term, so it responds differently when they are back to back.
aliases['vsum_px'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)(SelLep_pt[0]*cos(SelLep_phi[0]) + SelLep_pt[1]*cos(SelLep_phi[1])'
             '           + PuppiMET_pt*cos(PuppiMET_phi))'
             ' : -9999.f'),
    'samples': ALL
}
aliases['vsum_py'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)(SelLep_pt[0]*sin(SelLep_phi[0]) + SelLep_pt[1]*sin(SelLep_phi[1])'
             '           + PuppiMET_pt*sin(PuppiMET_phi))'
             ' : -9999.f'),
    'samples': ALL
}
aliases['mTo'] = {
    'expr': ('nLepSel > 1'
             ' ? (float)sqrt(std::max(0.,'
             '     pow((double)(SelLep_pt[0] + SelLep_pt[1] + PuppiMET_pt), 2)'
             '   - pow((double)vsum_px, 2) - pow((double)vsum_py, 2)))'
             ' : -1.f'),
    'samples': ALL
}


# Smallest dR between any selected lepton and any jet above 30 GeV: what
# catches a lepton sitting inside a soft jet, the nonprompt signature.
aliases['drlj_min'] = {
    'function' : 'minDeltaRLepJet',
    'variables': ['SelLep_eta', 'SelLep_phi',
                  'CleanJet_pt', 'CleanJet_eta', 'CleanJet_phi'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}


# The two angles of the lepton pair that need no neutrino. ONE number each,
# for the pair: in the rest frame of (l1 + l2) the momenta are exactly back to
# back, so the subleading lepton would give exactly minus the leading one.
aliases['lep_angles'] = {
    'function' : 'computeLeptonAngles',
    'variables': ['SelLep_pt', 'SelLep_eta', 'SelLep_phi', 'SelLep_pdgId'],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['cosThetaCS']  = {'expr': 'lep_angles[0]', 'samples': ALL}
aliases['cosThetaHel'] = {'expr': 'lep_angles[1]', 'samples': ALL}

# The angle between the leading lepton and each tagging jet in the dilepton
# rest frame: dimensionless, so it survives an energy-scale shift, and the
# only engineered input of the two models that is not a branch or a one-line
# expression. NaN where any input is sentinel, which the reader imputes.
aliases['llrest_angles'] = {
    'function' : 'dnnLeptonJetRestAngles',
    'variables': [_absent('pt1'), _absent('eta1'), _absent('phi1'),
                  _absent('pt2'), _absent('eta2'), _absent('phi2'),
                  _jet(0, 'pt', '-1.f'), _jet(0, 'eta', '-99.f'),
                  _jet(0, 'phi', '-99.f'), _jet_mass(0),
                  _jet(1, 'pt', '-1.f'), _jet(1, 'eta', '-99.f'),
                  _jet(1, 'phi', '-99.f'), _jet_mass(1)],
    'external' : '../utils/macros/VBS_functions.cpp',
    'samples'  : ALL
}
aliases['cos_l1j1_llrest'] = {'expr': 'llrest_angles[0]', 'samples': ALL}
aliases['cos_l1j2_llrest'] = {'expr': 'llrest_angles[1]', 'samples': ALL}

# ------------------------------------------------
# The input vector
#
# ORDER IS THE INTERFACE. The reader indexes positionally and checks only the
# length, so a permutation here feeds every network the wrong numbers with no
# error anywhere. The second column is the name the training table used, i.e.
# `features.json` of both runs, which the exporter also writes into the weight
# file: diff the two before trusting a new export.
# ------------------------------------------------
dnn_features = [
    # expression here                      # name in features.json
    (_absent('pt1'),                        'dnn_l1_pt'),
    (_absent('eta1'),                       'dnn_l1_eta'),
    (_absent('pt2'),                        'dnn_l2_pt'),
    (_absent('eta2'),                       'dnn_l2_eta'),
    ('(float)(nLepSel > 0 ? Lepton_pdgId[0] : 0)', 'dnn_l1_pdgId'),
    ('(float)(nLepSel > 1 ? Lepton_pdgId[1] : 0)', 'dnn_l2_pdgId'),
    (_absent('mll'),                        'mll'),
    (_absent('ptll'),                       'dnn_ptll'),
    (_absent('drll'),                       'dnn_drll'),
    (_absent('detall'),                     'dnn_detall'),
    ('absdphill',                           'dnn_dphill'),
    ('(float)PuppiMET_pt',                  'PuppiMET_pt'),
    (_absent('proxyW_l1'),                  'proxyW_l1'),
    (_absent('proxyW_l2'),                  'proxyW_l2'),
    (_absent('mth'),                        'dnn_mTww'),
    ('mTo',                                 'dnn_mTo'),
    (_absent('dphilmet1'),                  'dnn_dphi_METl1'),
    ('zepp_l1',                             'dnn_zepp_l1'),
    ('zepp_l2',                             'dnn_zepp_l2'),
    (_jet(0, 'pt', '-1.f'),                 'dnn_j1_pt'),
    (_jet(0, 'eta', '-99.f'),               'dnn_j1_eta'),
    (_jet(1, 'pt', '-1.f'),                 'dnn_j2_pt'),
    (_jet(1, 'eta', '-99.f'),               'dnn_j2_eta'),
    (_absent('mjj'),                        'mjj'),
    (_absent('drjj'),                       'dnn_drjj'),
    ('absdphijj',                           'dnn_dphijj'),
    (_absent('dphilep1jet1'),               'dnn_dphi_j1l1'),
    (_absent('dphilep1jet2'),               'dnn_dphi_j2l1'),
    ('Rpt',                                 'dnn_Rpt'),
    ('drlj_min',                            'dnn_drlj_min'),
    (_absent('detajj'),                     'detajj'),
    ('cosThetaCS',                          'dnn_cosThetaCS'),
    ('cosThetaHel',                         'dnn_cosThetaHel'),
    ('cos_l1j1_llrest',                     'n_cos_l1_j1_llrest'),
    ('cos_l1j2_llrest',                     'n_cos_l1_j2_llrest'),
    ('ptAsymll',                            'dnn_ptAsymll'),
    (_absent('mT2'),                        'mT2'),
    (_absent('zstar_max'),                  'zstar_max'),
]
aliases['dnn_inputs'] = {
    'expr': ('ROOT::VecOps::RVec<float>{'
             + ', '.join('(float)(%s)' % _e for _e, _n in dnn_features) + '}'),
    'samples': ALL
}

# ------------------------------------------------
# Il modello schierato: twostage_uparT_open_64x32
#
# Una istanza globale, costruita una volta per job; il costruttore legge e
# valida il file dei pesi, quindi un path sbagliato ferma il job invece di
# riempire una colonna di zeri.
#
# Ogni chiamata torna un RVec<float> per evento:
#   [0,1]  stadio 1, fondo / segnale
#   [2..4] stadio 2, LL / TL / TT
#   [5]    asse: il punteggio segnale-contro-fondo dello stadio 1
#   [6]    cella, INTERO: argmax dello stadio 2 (LL/TL/TT) diviso in due dalla
#          probabilita' vincente (tagli 0.569 LL, 0.450 TL, 0.472 TT) -> [0, 6)
#   [7]    srotolato: cella + CDF congelata dell'asse dentro quella cella
#
# Da istogrammare c'e' [7]. La frazione e' una CDF, quindi n bin uniformi per
# cella sono gli n quantili di quella cella: la regola dei quantili viaggia
# dentro il file dei pesi, dove appartiene, e in variables.py resta libero solo
# QUANTI bin. Solo multipli di 6: un bin a cavallo di due celle media due
# categorie e il fit legge la media.
#
# Il secondo modello (mc4_uparT_open_64x32, 4 categorie) non e' qui: nessuna
# variabile lo usa e la sua istanza globale aprirebbe un secondo file dei pesi
# a ogni job per niente. Sta su DNNReader se serve rimetterlo.
# ------------------------------------------------
aliases['dnn2s'] = {
    'external'     : f'{macros}dnn_reader_class.cc',
    'linesToGlobal': [
        f'dnn_reader dnn2s_inst("{dnnweights}/twostage_noupart_bveto_medium_115x64x32.root");'
    ],
    'function'     : 'dnn2s_inst',
    # The event number selects the fold model when the weight file says
    # `parity`; under `ensemble` the reader ignores it. It travels either way
    # so that changing the rule is a re-export and not an edit here.
    'variables'    : ['dnn_inputs', '(unsigned long long)event'],
    'samples'      : ALL
}
# The stage-2 probabilities are CONDITIONAL on the event being signal: the
# three sum to one whatever the stage-1 score says, so read them together with
# dnn2s_signal and never as a yield.
# The axis: p(signal) of the first stage, the LL+TL+TT-vs-background score.
# 0..5, as 2 * argmax(LL/TL/TT) + (stage-2 winning probability above its cell
# edge). Cut on it to select one cell, or plot it to see the populations.
aliases['dnn2s_cell']     = {'expr': 'dnn2s[6]', 'samples': ALL}
# The observable to fit.
aliases['dnn2s_unrolled'] = {'expr': 'dnn2s[7]', 'samples': ALL}
# The unrolled variable with its cell stripped off: the stage-1 score mapped
# through the frozen CDF of its own cell, uniform on [0, 1). Histogramming
# this under a cut on dnn2s_cell bins one cell alone.


##########################################################################
# Il k-factor LO -> NLO sul segnale polarizzato
#
# `kfactor_reader_class.cc` prende la mjj GENERATA -- i due quark uscenti del
# record LHE (`LHEPart_status == 1 && |pdgId| <= 6`), non i jet ricostruiti --
# e restituisce il fattore tabulato in `VV_NLO_LO_CMS_mjj.root`. Misurato sul
# campione LL del 2024: <k> = 0.853 inclusivo e 0.819 in regione di segnale,
# cioe' -18 per cento sul segnale.
#
# Perche' la stessa curva in tutti gli anni: il fattore e' una proprieta' del
# processo e dell'ENERGIA, non dell'anno di presa dati, e tutto il Run 3 e' a
# 13.6 TeV. `hWW13p6_KF_CMS` e' quella giusta per 2022 fino al 2026.
# `hWW_KF_CMS` non e' un'altra energia, e' la stessa curva arrotondata a 0.01
# su 30 bin fino a 2000 GeV invece di 120 fino a 4115 (concordano a 0.0062 in
# mediana), e la sua banda e' schiacciata e cambia segno: non si usa. Le curve
# `hWZ13p0_*` nello stesso file sono per il WZ.
#
# Tre istanze: il nominale, che entra nel peso dei tre campioni polarizzati in
# samples.py, e le due della banda, per la nuisance di shape CMS_VV_NLO_LO_KF
# (definita nel 2024; negli altri anni va aggiunta quando si accendono le
# sistematiche). La banda cresce con mjj -- da +-0.9 per cento a 500 GeV a +-4
# sopra i 3 TeV -- quindi e' correlata con mjj e percio' col punteggio della
# rete: shape, non lnN.
#
# Solo sui tre polarizzati. Nota la conseguenza: WW_EWK resta LO, quindi il
# confronto fra la somma dei polarizzati e l'inclusivo -- il controllo
# dell'interferenza -- si sposta di questo 18 per cento e va letto sapendolo.
#
# Il file sta in utils/data/kfactor e si legge via xrootd, come le mappe di
# b-tag e di fake rate: e' un ingresso condiviso fra gli anni, quindi una copia
# sola e tracciata.
##########################################################################

kfactors      = 'root://eosuser.cern.ch//eos/user/a/abulla/latinoRDF/plotsConfigurationsRDF/SSWW/utils/data/kfactor'
kfactor_file  = f'{kfactors}/VV_NLO_LO_CMS_mjj.root'
kfactor_histo = 'hWW13p6_KF_CMS'

polarised = [skey for skey in ('VBS_SSWW_WWCM_LL', 'VBS_SSWW_WWCM_TL',
                               'VBS_SSWW_WWCM_TT') if skey in samples]

for _alias, _histo in [('kfWW',      kfactor_histo),
                       ('kfWW_up',   kfactor_histo + 'Up'),
                       ('kfWW_down', kfactor_histo + 'Down')]:
    aliases[_alias] = {
        'external'     : f'{macros}kfactor_reader_class.cc',
        'linesToGlobal': [
            f'kfactor_reader {_alias}_inst("{kfactor_file}", "{_histo}");'
        ],
        'function'     : f'{_alias}_inst',
        # I tipi sono quelli del nanoAOD e sono pinnati qui, non nella macro:
        # LHEPart_pt/eta/phi/mass sono float[] e pdgId/status int[]. Il Define
        # tipizzato confronta i tipi e non converte (vedi §7 del CLAUDE.md).
        'variables'    : ['LHEPart_pt', 'LHEPart_eta', 'LHEPart_phi',
                          'LHEPart_mass', 'LHEPart_pdgId', 'LHEPart_status'],
        'samples'      : polarised,
    }
