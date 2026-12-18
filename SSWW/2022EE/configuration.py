# example of configuration file

tag = 'SSWW'
# La passata del 25 novembre 2026, con tutte le incertezze. Il tagger e' nuovo di
# proposito: il run precedente sta in rootFile/261012_22EE e non va
# sovrascritto, anche perche' e' quello con cui si confronta.
tagger = '261211_22EE'
# tagger = '261012_22EE'

# used by mkShape to define output directory for root files
outputDir = 'rootFile/' + tagger

# file with list of aliases
aliasesFile = 'aliases.py'

# file with list of variables
variablesFile = 'variables.py'

# file with list of cuts
cutsFile = 'cuts.py'

# file with list of samples
samplesFile = 'samples.py'

# file with list of plots configuration, e.g. colours, grouping, ...
plotFile = 'plot.py'

# structure file for datacard
structureFile = 'structure.py'

# nuisances file for mkDatacards and for mkShape
nuisancesFile = 'nuisances.py'

# snapshot configuration file (if needed)
snapshotFile = 'snapshot.py'

# luminosity to normalize to (in 1/fb)
lumi = 26.7

# used by mkPlot to define output directory for plots
# different from "outputDir" to do things more tidy
outputDirPlots = 'plots/' + tagger

# used by mkDatacards to define output directory for datacards
outputDirDatacard = 'datacards/' + tagger

scripts_run_folder    = "${MY_PATH_JOBS}/2022EE/"+tag+"_"+tagger+"/run_scripts"
script_batch_location = "${MY_PATH_JOBS}/2022EE/"+tag+"_"+tagger+"/batch_scripts"

# snapshot.py -- cartelle dei job di snapshot, separate da quelle delle shape
# (mkSnapshot le legge da qui; senza, scrive dove scrivono le shape).
# `folder_where_to_save_trees` NON va messo qui: lo fissa snapshot.py.
batchScriptLocation = "${MY_PATH_JOBS}/2022EE/" + tag + "_" + tagger + "/batch_scripts_snapshot"
snapshotRunFolder   = "${MY_PATH_JOBS}/2022EE/" + tag + "_" + tagger + "/run_scripts_snapshot"

jobs_config = {
    'submitBatch': {'jobFlavour': 'nextweek'},
    'haddBatch':   {'jobFlavour': 'nextweek'},
}