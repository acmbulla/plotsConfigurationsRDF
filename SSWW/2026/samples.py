from search_files import SearchFiles
import os
searchFiles = SearchFiles()

useXROOTD = False
redirector = 'root://eoscms.cern.ch/'

mcProduction       = 'Summer24_150x_nAODv15_Full2024v15__old'
mcSteps            = 'MCl2loose2024v15__MCCorr2024v15__JERFrom23BPix__l2tight'
dataRecoEGamma     = 'Run2026_PromptBD_nAODv15_Full2026v15_EGamma__old'
dataRecoMuon       = 'Run2026_PromptBD_nAODv15_Full2026v15_Muon__old'
dataRecoMuonEG     = 'Run2026_PromptBD_nAODv15_Full2026v15_MuonEG__old'
dataSteps          = 'DATAl2loose2026v15__l2loose'

##############################################
###### Tree base directory for the site ######
##############################################
treeBaseDir = '/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano'
limitFiles = -1

def makeMCDirectory(var=""):
    _treeBaseDir = treeBaseDir + ""
    if var == "":
        return "/".join([_treeBaseDir, mcProduction, mcSteps])
    else:
        return "/".join([_treeBaseDir, mcProduction, mcSteps + "__" + var])



mcDirectory   = makeMCDirectory()
print(mcDirectory)
dataDirectoryMuon = os.path.join(treeBaseDir, dataRecoMuon, dataSteps)
dataDirectoryEGamma = os.path.join(treeBaseDir, dataRecoEGamma, dataSteps)
dataDirectoryMuonEG = os.path.join(treeBaseDir, dataRecoMuonEG, dataSteps)


def nanoGetSampleFiles(path, name):
  _files = searchFiles.searchFiles(path, name, redirector=redirector)
  return  {name : _files}


def addSubSampleWeights(samples, sampleName, subSampleName, weight):
  if 'weights' not in samples[sampleName].keys():
    samples[sampleName]['weights'] = {}
  if subSampleName in samples[sampleName]['weights'].keys():
    samples[sampleName]['weights'][subSampleName] = "(" + samples[sampleName]['weights'][subSampleName] + ") * " +  weight
  else :
    samples[sampleName]['weights'][subSampleName] = weight




################################################
############ DATA DECLARATION ##################
################################################

DataRun = [
    ['B','Run2026B-Prompt-v1'],
    ['D','Run2026D-Prompt-v1'],
]


DataSets = [
  'MuonEG',
  'Muon0',
  'Muon1',
  'Muon2',
  'Muon3',
  'EGamma0',
  'EGamma1',
  'EGamma2',
  'EGamma3',
  'EGamma4',
  'EGamma5'
  ]


DataTrig = {
    'MuonEG'          : 'Trigger_ElMu' ,
    'Muon0'           : '!Trigger_ElMu && (Trigger_sngMu || Trigger_dblMu)',
    'Muon1'           : '!Trigger_ElMu && (Trigger_sngMu || Trigger_dblMu)',
    'Muon2'           : '!Trigger_ElMu && (Trigger_sngMu || Trigger_dblMu)',
    'Muon3'           : '!Trigger_ElMu && (Trigger_sngMu || Trigger_dblMu)',
    'EGamma0'         : '!Trigger_ElMu && !Trigger_sngMu && !Trigger_dblMu && (Trigger_sngEl || Trigger_dblEl)',
    'EGamma1'         : '!Trigger_ElMu && !Trigger_sngMu && !Trigger_dblMu && (Trigger_sngEl || Trigger_dblEl)',
    'EGamma2'         : '!Trigger_ElMu && !Trigger_sngMu && !Trigger_dblMu && (Trigger_sngEl || Trigger_dblEl)',
    'EGamma3'         : '!Trigger_ElMu && !Trigger_sngMu && !Trigger_dblMu && (Trigger_sngEl || Trigger_dblEl)',
    'EGamma4'         : '!Trigger_ElMu && !Trigger_sngMu && !Trigger_dblMu && (Trigger_sngEl || Trigger_dblEl)',
    'EGamma5'         : '!Trigger_ElMu && !Trigger_sngMu && !Trigger_dblMu && (Trigger_sngEl || Trigger_dblEl)',
}

#########################################
############ MC COMMON ##################
#########################################

# tomas kello
# mcCommonWeightNoMatch = 'XSWeight*METFilter_Common*SFweight'
# mcCommonWeight        = 'XSWeight*METFilter_Common*PromptGenLepMatch2l*SFweight'

mcCommonWeightNoMatch = 'XSWeight*METFilter_Common*SFweight'
mcCommonWeight        = 'XSWeight*METFilter_Common*PromptGenLepMatchN*SFweight'

# mcCommonWeight = 'XSWeight * SFweight2l * LepWPCut * LepWPSF * PromptGenLepMatch2l'
# mcCommonWeight = 'XSWeight * SFweight2l * LepWPCut * LepWPSF * METFilter_MC * PromptGenLepMatch2l'
# mcCommonWeight = 'XSWeight * SFweight2l * LepWPCut * LepWPSF * Jet_PUIDSF * METFilter_MC * PromptGenLepMatch2l'
# mcCommonWeight = 'XSWeight * SFweight2l * LepWPCut * LepWPSF * Jet_PUIDSF * btagSF * METFilter_MC * PromptGenLepMatch2l'




##########
### DY ###
##########
# DYto2E-2Jets_Bin-MLL-50_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYto2Mu-2Jets_Bin-MLL-50_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYto2Tau-2Jets_Bin-MLL-50_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYto2E_Bin-MLL-10to50_TuneCP5_13p6TeV_powheg-pythia8
# DYto2Mu_Bin-MLL-10to50_TuneCP5_13p6TeV_powheg-pythia8
# DYto2Tau_Bin-MLL-10to50_TuneCP5_13p6TeV_powheg-pythia8

files = nanoGetSampleFiles(mcDirectory, 'DYto2E-2Jets_MLL-50') | \
        nanoGetSampleFiles(mcDirectory, 'DYto2Mu-2Jets_MLL-50') | \
        nanoGetSampleFiles(mcDirectory, 'DYto2Tau-2Jets_MLL-50') | \
        nanoGetSampleFiles(mcDirectory, 'DYto2E-2Jets_MLL-10to50') | \
        nanoGetSampleFiles(mcDirectory, 'DYto2Mu-2Jets_MLL-10to50') | \
        nanoGetSampleFiles(mcDirectory, 'DYto2Tau-2Jets_MLL-10to50')
samples['DY'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 1000000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}


############
### Top   ##
############
# TTto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8
# TbarWplusto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8
# TWminusto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8
# TBbarQtoLNu-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8
# TbarBQtoLNu-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8
# TBbartoLNu-s-channel_TuneCP5_13p6TeV_powheg-pythia8
# TbarBtoLNu-s-channel_TuneCP5_13p6TeV_powheg-pythia8

files = nanoGetSampleFiles(mcDirectory, 'TTTo2L2Nu') | \
        nanoGetSampleFiles(mcDirectory, 'TbarWplusto2L2Nu') | \
        nanoGetSampleFiles(mcDirectory, 'TWminusto2L2Nu') | \
        nanoGetSampleFiles(mcDirectory, 'ST_t-channel_top') | \
        nanoGetSampleFiles(mcDirectory, 'ST_t-channel_antitop') | \
        nanoGetSampleFiles(mcDirectory, 'ST_s-channel_plus') | \
        nanoGetSampleFiles(mcDirectory, 'ST_s-channel_minus')

samples['top'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 1000000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}
addSubSampleWeights (samples, 'top', 'TTTo2L2Nu', 'Top_pTrw')

# # tVx
# TTLNu-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# TTLL_MLL-4to50_TuneCP5_13p6TeV_amcatnlo-pythia8
# TTLL_MLL-50_TuneCP5_13p6TeV_amcatnlo-pythia8
# TZQB-Zto2L-4FS_MLL-30_TuneCP5_13p6TeV_amcatnlo-pythia8
# TTWW_TuneCP5_13p6TeV_madgraph-madspin-pythia8
# TTZZ_TuneCP5_13p6TeV_madgraph-madspin-pythia8

files = nanoGetSampleFiles(mcDirectory, 'TTLNu') | \
        nanoGetSampleFiles(mcDirectory, 'TTLL_MLL-4to50') | \
        nanoGetSampleFiles(mcDirectory, 'TTLL_MLL-50') | \
        nanoGetSampleFiles(mcDirectory, 'TZQB-ZTo2L') | \
        nanoGetSampleFiles(mcDirectory, 'TTWW') | \
        nanoGetSampleFiles(mcDirectory, 'TTZZ') 


samples['tVx'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

##########################################
## WW QCD and gluon-induced background ###
##########################################

# GluGluWWto2E2Nu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWtoENuMuNu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWtoENuTauNu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWtoMuNuENu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWto2Mu2Nu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWtoMuNuTauNu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWtoTauNuENu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWtoTauNuMuNu_TuneCP5_13p6TeV_mcfm-pythia8
# GluGluWWto2Tau2Nu_TuneCP5_13p6TeV_mcfm-pythia8

files = nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoENuENu') | \
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoENuMuNu') | \
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoENuTauNu') |	\
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoMuNuENu') |	\
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoMuNuMuNu') |	\
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoMuNuTauNu') |	\
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoTauNuENu') |	\
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoTauNuMuNu') |	\
        nanoGetSampleFiles(mcDirectory, 'GluGlutoContintoWWtoTauNuTauNu')

samples['ggWW'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 1000000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}

##########
### VZ ###
##########
# WZTo3LNu-2Jets-EWK_TuneCP5_13p6TeV_madgraph-madspin-pythia8
# WZTo3LNu-2Jets-QCD_TuneCP5_13p6TeV_madgraph-madspin-pythia8
# VBSWZ-Interference_TuneCP5_13p6TeV_madgraph-pythia8

files = nanoGetSampleFiles(mcDirectory, 'WZJJ_EWK')
samples['WZJJ_EWK'] = {
    'name': files,
    'weight': mcCommonWeight + ' * (Gen_ZGstar_mass >= 50)',
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

files = nanoGetSampleFiles(mcDirectory, 'WZTo3LNu')

samples['WZJJ_QCD'] = {
    'name': files,
    'weight': mcCommonWeight + ' * (Gen_ZGstar_mass >= 50)',
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

files = nanoGetSampleFiles(mcDirectory, 'WZJJ_Interference')

samples['WZJJ_Int'] = {
    'name': files,
    'weight': mcCommonWeight + ' * (Gen_ZGstar_mass >= 50)',
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

# ZZto2L2Nu-2Jets_QCD_TuneCP5_13p6TeV_madgraph-pythia8
# ZZto2L2Nu-2Jets_EW_TuneCP5_13p6TeV_madgraph-pythia8
# ZZto4L-2Jets_QCD_TuneCP5_13p6TeV_madgraph-pythia8
# ZZto4L-2Jets_EW_TuneCP5_13p6TeV_madgraph-pythia8
# GluGlutoContinto2Zto4Tau_TuneCP5_13p6TeV_mcfm701-pythia8

files = nanoGetSampleFiles(mcDirectory, 'ZZJJTo4L_EWK') | \
        nanoGetSampleFiles(mcDirectory, 'ZZJJTo4L_QCD') | \
        nanoGetSampleFiles(mcDirectory, 'ZZJJTo2L2Nu_EWK') | \
        nanoGetSampleFiles(mcDirectory, 'ZZJJTo2L2Nu_QCD') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluToZZTo4e') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluToZZTo4mu') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluToZZTo4tau') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluToZZTo2e2mu') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluToZZTo2e2tau') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluToZZTo2mu2tau')

samples['ZZ'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}   

# WW_DoubleScattering_TuneCP5_13p6TeV_pythia8
files = nanoGetSampleFiles(mcDirectory, 'WW_DPS')
samples['WW_DPS'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}    

##################
### Vg/VgS/VZS ###
##################
# DYGto2LG-1Jets_MLL-4to50_PTG-10to100_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-4to50_PTG-100to200_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-4to50_PTG-200_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-10to100_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-100to200_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-200to400_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-400to600_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-600_TuneCP5_13p6TeV_amcatnloFXFX-pythia8

files = nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-4to50_PTG-10to100') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-4to50_PTG-100to200') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-4to50_PTG-200') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-10to100') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-100to200') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-200to400') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-400to600') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-600')

samples['Zg'] = {
    'name': files,
    'weight': mcCommonWeightNoMatch + '*(Gen_ZGstar_mass <= 0)',
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

# /WGtoLNuG-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
files = nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG10to100') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG100to200') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG200to400') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG400to600') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG600')

samples['Wg'] = {
    'name': files,
    'weight': mcCommonWeightNoMatch + '*(Gen_ZGstar_mass <= 0)',
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

# DYGto2LG-1Jets_MLL-4to50_PTG-10to100_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-4to50_PTG-100to200_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-4to50_PTG-200_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-10to100_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-100to200_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-200to400_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-400to600_TuneCP5_13p6TeV_amcatnloFXFX-pythia8
# DYGto2LG-1Jets_MLL-50_PTG-600_TuneCP5_13p6TeV_amcatnloFXFX-pythia8

files = nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-4to50_PTG-10to100') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-4to50_PTG-100to200') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-4to50_PTG-200') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-10to100') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-100to200') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-200to400') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-400to600') | \
        nanoGetSampleFiles(mcDirectory, 'DYGto2LG-1Jets_MLL-50_PTG-600')

samples['ZgS'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-4to50_PTG-10to100", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-4to50_PTG-100to200", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-4to50_PTG-200", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-50_PTG-10to100", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-50_PTG-100to200", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-50_PTG-200to400", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-50_PTG-400to600", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'ZgS', "DYGto2LG-1Jets_MLL-50_PTG-600", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")

# WGtoLNuG-1Jets_PTG-*_TuneCP5_13p6TeV_amcatnloFXFX-pythia8

files = nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG10to100') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG100to200') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG200to400') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG400to600') | \
        nanoGetSampleFiles(mcDirectory, 'WGtoLNuG-1J_PTG600')

samples['WgS'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

addSubSampleWeights(samples, 'WgS', "WGtoLNuG-1J_PTG10to100", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'WgS', "WGtoLNuG-1J_PTG100to200", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'WgS', "WGtoLNuG-1J_PTG200to400", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'WgS', "WGtoLNuG-1J_PTG400to600", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")
addSubSampleWeights(samples, 'WgS', "WGtoLNuG-1J_PTG600", "(Gen_ZGstar_mass > 0 && Gen_ZGstar_mass <= 4)")

# WZto3LNu-2Jets_EW_TuneCP5_13p6TeV_madgraph-madspin-pythia8
files =  nanoGetSampleFiles(mcDirectory, "WZJJ_EWK")
samples['WZSJJ_EWK'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

addSubSampleWeights(samples, 'WZSJJ_EWK', "WZJJ_EWK", "(Gen_ZGstar_mass >= 4 && Gen_ZGstar_mass < 50)")    


files =  nanoGetSampleFiles(mcDirectory, "WZTo3LNu") | \
         nanoGetSampleFiles(mcDirectory, "WZJJ_Interference")

samples['WZSJJ_QCD'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

addSubSampleWeights(samples, 'WZSJJ_QCD', "WZTo3LNu", "(Gen_ZGstar_mass >= 4 && Gen_ZGstar_mass < 50)")    
addSubSampleWeights(samples, 'WZSJJ_QCD', "WZJJ_Interference", "(Gen_ZGstar_mass >= 4 && Gen_ZGstar_mass < 50)")    

##################
### Multiboson ###
##################
# WWW-4F_TuneCP5_13p6TeV_amcatnlo-pythia8
# WWZ-4F_TuneCP5_13p6TeV_amcatnlo-pythia8
# WZZ-5F_TuneCP5_13p6TeV_amcatnlo-pythia8
# ZZZ-5F_TuneCP5_13p6TeV_amcatnlo-pythia8
files = nanoGetSampleFiles(mcDirectory, 'WWW') | \
        nanoGetSampleFiles(mcDirectory, 'WWZ') | \
        nanoGetSampleFiles(mcDirectory, 'WZZ') | \
        nanoGetSampleFiles(mcDirectory, 'ZZZ') | \
        nanoGetSampleFiles(mcDirectory, 'WZG')


samples['VVV'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}

##################
###    Higgs   ###
##################
# GluGluHto2Wto2L2Nu_Par-M-125_TuneCP5_13p6TeV_powheg-jhugen-pythia
files = nanoGetSampleFiles(mcDirectory, 'GluGluHToWWTo2L2Nu_M125')

samples['ggH_hww'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}

# VBFHto2Wto2L2Nu_Par-M-125_TuneCP5_13p6TeV_powheg-jhugen-pythia8
files = nanoGetSampleFiles(mcDirectory, 'VBFHToWWTo2L2Nu_M125')
samples['qqH_hww'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}

files = nanoGetSampleFiles(mcDirectory, 'VH-HToNon2B') | \
        nanoGetSampleFiles(mcDirectory, 'ttHToNonbb_M125') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluHToZZTo4L_M125') | \
        nanoGetSampleFiles(mcDirectory, 'VBFHToTauTau_M125') | \
        nanoGetSampleFiles(mcDirectory, 'VBFHToZZTo4L_M125') | \
        nanoGetSampleFiles(mcDirectory, 'GluGluHToTauTau_M125')

samples['higgs'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

# # OS WW
files = nanoGetSampleFiles(mcDirectory, 'WpWmJJ_QCD_noTop') | \
        nanoGetSampleFiles(mcDirectory, 'WpWmJJ_EWK_noTop')
        
samples['OSWW'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 2000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}


###########################################
#############    SIGNALS  #################
###########################################

#   WpWpJJ_EWK-QCD_TuneCP5_13p6TeV_madgraph-pythia8
# COMMENTATO. `VBS_SSWW` e' il campione inclusivo EWK+QCD dello stesso stato
# finale che LL/TL/TT decompongono, e con WW_EWK, WW_QCD e WW_Int nella lista
# sarebbe gli stessi eventi una seconda volta. Resta qui perche' serve di nuovo
# appena si vuole il confronto polarizzati-contro-inclusivo.
# files = nanoGetSampleFiles(mcDirectory, 'VBS_SSWW')
# samples['VBS_SSWW'] = {
#     'name': files,
#     'weight': mcCommonWeight,
#     'MaxEventsPerJob': 1000000,
#     # 'splitParts': 10,
#     # 'useParts'  : [8, 9],
# }


# VBS-SSWW_PolarizationLL_TuneCP5_13p6TeV_madgraph-pythia8
# Il peso dei tre campioni polarizzati porta il k-factor LO -> NLO, `kfWW`,
# definito in aliases.py dalla mjj generata (vedi il blocco in fondo a quel
# file). Vale ~0.82 in regione di segnale, quindi non e' un dettaglio: e' -18
# per cento sul segnale. Sta nel peso del sample e non in una nuisance perche'
# e' il nominale; la sua banda e' la nuisance CMS_VV_NLO_LO_KF.
files = nanoGetSampleFiles(mcDirectory, 'VBS_SSWW_WWCM_LL')
samples['VBS_SSWW_WWCM_LL'] = {
    'name': files,
    'weight': mcCommonWeight + ' * kfWW',
    'MaxEventsPerJob': 100000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}

# VBS-SSWW_PolarizationTL_TuneCP5_13p6TeV_madgraph-pythia8
files = nanoGetSampleFiles(mcDirectory, 'VBS_SSWW_WWCM_TL')
samples['VBS_SSWW_WWCM_TL'] = {
    'name': files,
    'weight': mcCommonWeight + ' * kfWW',
    'MaxEventsPerJob': 100000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}
# VBS-SSWW_PolarizationTT_TuneCP5_13p6TeV_madgraph-pythia8
files = nanoGetSampleFiles(mcDirectory, 'VBS_SSWW_WWCM_TT')
samples['VBS_SSWW_WWCM_TT'] = {
    'name': files,
    'weight': mcCommonWeight + ' * kfWW',
    'MaxEventsPerJob': 100000,
    # 'splitParts': 10,
    # 'useParts'  : [8, 9],
}

# WWto2L2Nu-2Jets_SS_noTop_EW_TuneCP5_13p6TeV_madgraph-pythia8
files = nanoGetSampleFiles(mcDirectory, 'WpWpJJ_EWK_noTop')
samples['WW_EWK'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 1000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

# WWto2L2Nu-2Jets_SS_noTop_QCD_TuneCP5_13p6TeV_madgraph-pythia8
files = nanoGetSampleFiles(mcDirectory, 'WpWpJJ_QCD_noTop')
samples['WW_QCD'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 1000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

# SSWWJJ_Interference_TuneCP5_13p6TeV_madgraph-pythia8
files = nanoGetSampleFiles(mcDirectory, 'WpWpJJ_Interference')
samples['WW_Int'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 1000000,
#    'splitParts': 10,
#    'useParts'  : [8, 9],
}

###########
## DATA ###
############
samples['DATA'] = {
    'name': {},
    'weight': 'LepWPCut*METFilter_DATA',
    'weights': {},
    'isData': ['all'],
    'FilesPerJob': 100
}

for _, sd in DataRun:
    for pd in DataSets:
        datatag = pd + '_' + sd
        if datatag.startswith('MuonEG'):
            files = nanoGetSampleFiles(dataDirectoryMuonEG, datatag)
        elif datatag.startswith('Muon'):
            files = nanoGetSampleFiles(dataDirectoryMuon, datatag)
        elif datatag.startswith('EGamma'):
            files = nanoGetSampleFiles(dataDirectoryEGamma, datatag)
        print(datatag)
        samples['DATA']['name'].update(files)
        samples['DATA']['weights'].update({
            datatag: DataTrig[pd]
        })

# #############
# ### Fakes ###
# #############
samples['Fake'] = {
    'name': {},
    'weight': 'METFilter_DATA*fakeW',
    'weights': {},
    'isData': ['all'],
    'FilesPerJob': 100
}

for _, sd in DataRun:
    for pd in DataSets:
        datatag = pd + '_' + sd
        if datatag.startswith('MuonEG'):
            files = nanoGetSampleFiles(dataDirectoryMuonEG, datatag)
        elif datatag.startswith('Muon'):
            files = nanoGetSampleFiles(dataDirectoryMuon, datatag)
        elif datatag.startswith('EGamma'):
            files = nanoGetSampleFiles(dataDirectoryEGamma, datatag)
        samples['Fake']['name'].update(files)
        samples['Fake']['weights'].update({
            datatag: DataTrig[pd]
        })

##########################################################################
# Il taglio in ere: ogni anno prende la sua fetta della stessa produzione MC
#
# 2024, 2025 e 2026 puntano alla STESSA produzione
# (`Summer24_150x_nAODv15_Full2024v15__old`, identica in tutti e tre i samples.py) e
# hanno dati diversi. Senza split i tre anni userebbero gli stessi eventi
# simulati tre volte: le loro incertezze statistiche MC sarebbero correlate al
# cento per cento e la combinazione le conterebbe come indipendenti, cioe' il
# Run3 combinato uscirebbe piu' preciso di quanto e'.
#
# `split` e' la lista delle percentuali, una per era, che somma a 100; `era` e'
# l'indice 1-based dentro quella lista. Il framework ordina i file, calcola i
# bordi cumulativi in eventi e applica Range() ai file a cavallo di un bordo
# (`analysisFactory.py:_apply_era_split`), quindi le fette sono contigue e
# disgiunte per costruzione e l'ultima finisce sull'ultimo evento: nessun
# evento si perde e nessuno si duplica.
#
#   era 1 -> 2024,  era 2 -> 2025,  era 3 -> 2026
#
# SOLO SUL MONTE CARLO. DATA e Fake sono esclusi perche' vengono dai dati di
# QUELL'anno -- ogni anno ha il suo `dataReco*` -- e tagliarli vorrebbe dire
# buttare via dati veri. Il filtro guarda `isData`, cosi' un nuovo sample di
# dati si esclude da solo invece di dipendere dal suo nome.
#
# NOTA sulle percentuali: 40/40/20 non e' il rapporto delle luminosita' di
# adesso, che e' 110.11 / 110.73 / 25.84, cioe' 45/45/11. Per il 2026, che e'
# ancora in corso, la fetta e' quindi generosa rispetto ai dati che ha oggi.
# Conta perche' l'errore statistico MC di un anno segue la fetta e non la sua
# luminosita': se il 2026 chiude molto sotto il venti per cento, la sua
# statistica MC e' sovrabbondante e quella del 2024 e del 2025 e' stata
# tagliata per niente.
##########################################################################

_era_split = [40, 40, 20]
_era       = 3

# La compensazione del peso, e perche' serve.
#
# `_apply_era_split` decide soltanto QUALI EVENTI SI LEGGONO: ordina i file,
# calcola i bordi in eventi e applica Range(). Non tocca il peso, e nessuno lo
# tocca -- mkShapes moltiplica il peso globale per la luminosita' dell'anno
# (`mkShapes.py:596`, `* self._lumi`), che e' quella piena: 110.11 per il 2024.
# Ma XSWeight e' xs / somma-dei-pesi sulla produzione INTERA, quindi leggerne
# i quattro decimi da' i quattro decimi della resa.
#
# Senza il fattore qui sotto le rese MC del 2024 e del 2025 escono 2.5 volte
# basse e quelle del 2026 5 volte basse, mentre i dati sono giusti: un fondo
# che non torna coi dati per un fattore, e nessun errore da nessuna parte.
#
# Il fattore non e' un trucco e non e' gratis: 1/f eventi con peso f volte piu'
# grande danno la stessa resa e un errore statistico MC piu' grande di
# sqrt(1/f). E' il prezzo vero dello split, ed e' giusto che si veda.
#
# Da mettere a False se la compensazione viene fatta altrove, per esempio con
# una luminosita' ridotta in configuration.py invece che qui.
_era_compensate = True
_era_scale      = 100.0 / _era_split[_era - 1]

for _skey, _sample in samples.items():
    if 'isData' in _sample:
        continue
    _sample['split'] = list(_era_split)
    _sample['era']   = _era
    if _era_compensate:
        _sample['weight'] = '(' + _sample['weight'] + ') * ' + repr(_era_scale)
