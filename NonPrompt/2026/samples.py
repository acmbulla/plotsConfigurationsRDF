#
# Samples file
#

from search_files import SearchFiles
import os
searchFiles = SearchFiles()

useXROOTD = False
redirector = 'root://eoscms.cern.ch/'

mcProduction       = 'Summer24_150x_nAODv15_Full2024v15'
mcSteps            = 'MCl2loose2024v15__MCCorr2024v15__JERFrom23BPix__l2tight'
dataRecoEGamma     = 'Run2026_PromptBD_nAODv15_Full2026v15_EGamma'
dataRecoMuon       = 'Run2026_PromptBD_nAODv15_Full2026v15_Muon'
dataRecoMuonEG     = 'Run2026_PromptBD_nAODv15_Full2026v15_MuonEG'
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


#
# The weights
#

mcCommonWeight = 'XSWeight * METFilter_Common * PromptGenLepMatch2l * SFweight2l * LepWPCut * LepWPSF'



#
# The actual list of samples
#



############ DY ############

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


############ Top ############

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




#
# Data
#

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
        samples['DATA']['name'].update(files)
        samples['DATA']['weights'].update({
            datatag: DataTrig[pd]
        })



#
# Fake (non-prompt) from data, with the fake weight
#

# samples['Fake'] = {
#     'name': {},
#     'weight': 'METFilter_DATA*fakeW',
#     'weights': {},
#     'isData': ['all'],
#     'FilesPerJob': 100
# }
#
# for _, sd in DataRun:
#     for pd in DataSets:
#         datatag = pd + '_' + sd
#         if datatag.startswith('MuonEG'):
#             files = nanoGetSampleFiles(dataDirectoryMuonEG, datatag)
#         elif datatag.startswith('Muon'):
#             files = nanoGetSampleFiles(dataDirectoryMuon, datatag)
#         elif datatag.startswith('EGamma'):
#             files = nanoGetSampleFiles(dataDirectoryEGamma, datatag)
#         samples['Fake']['name'].update(files)
#         samples['Fake']['weights'].update({
#             datatag: DataTrig[pd]
#         })



#
# Useful later on, like aliases.py, nuisances.py, ...
# Defined only here: all the configuration files are executed in the same namespace
#

mcALL     = [skey for skey in samples if skey not in ('DATA', 'Fake')]
ALL       = [skey for skey in samples]

