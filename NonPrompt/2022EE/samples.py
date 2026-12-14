#
# Samples file
#

from search_files import SearchFiles
import os
searchFiles = SearchFiles()

useXROOTD = False
redirector = 'root://eoscms.cern.ch/'

mcProduction = 'Summer22EE_130x_nAODv12_Full2022v12' 
mcSteps = 'MCl2loose2022EEv12__MCCorr2022EEv12JetScaling__l2tight' 
dataReco = 'Run2022EE_Prompt_nAODv12_Full2022v12'
fakeSteps = 'DATAl2loose2022EEv12__l2loose'
dataSteps = 'DATAl2loose2022EEv12__l2loose'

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
fakeDirectory = os.path.join(treeBaseDir, dataReco, fakeSteps)
dataDirectory = os.path.join(treeBaseDir, dataReco, dataSteps)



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
    ['E','Run2022E-Prompt-v1'],
    ['F','Run2022F-Prompt-v1'],
    ['G','Run2022G-Prompt-v1'],
]

DataSets = ['MuonEG','Muon','EGamma']

DataTrig = {
    'MuonEG'         : 'Trigger_ElMu' ,
    'Muon'           : '!Trigger_ElMu && (Trigger_sngMu || Trigger_dblMu)',
    'EGamma'         : '!Trigger_ElMu && !Trigger_sngMu && !Trigger_dblMu && (Trigger_sngEl || Trigger_dblEl)'
}


#
# The weights
#

mcCommonWeight = 'XSWeight * METFilter_Common * PromptGenLepMatch2l * SFweight2l * LepWPCut * LepWPSF'



#
# The actual list of samples
#



############ DY ############

files = nanoGetSampleFiles(mcDirectory, 'DYto2L-2Jets_MLL-10to50') | \
        nanoGetSampleFiles(mcDirectory, 'DYto2L-2Jets_MLL-50')

samples['DY'] = {
    'name': files,
    'weight': mcCommonWeight,
    'MaxEventsPerJob': 240000,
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
    'MaxEventsPerJob': 240000,
}
addSubSampleWeights(samples,'top','TTTo2L2Nu','Top_pTrw')




#
# Data
#

samples['DATA'] = { 
    'name': {},  
    'weight': 'LepWPCut*METFilter_DATA',     
    'weights': {}, 
    'isData': ['all'], 
    'FilesPerJob': 15 
} 

for _, sd in DataRun:
    for pd in DataSets:
        datatag = pd + '_' + sd

        files = nanoGetSampleFiles(dataDirectory, datatag)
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
#     'FilesPerJob': 15
# }
#
#
# for _, sd in DataRun:
#     for pd in DataSets:
#         datatag = pd + '_' + sd
#         files = nanoGetSampleFiles(fakeDirectory, datatag)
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

