# example of configuration file

tag = 'SSWW'
# La passata del 25 novembre 2026, con tutte le incertezze. Il tagger e' nuovo di
# proposito: il run precedente sta in rootFile/261012_Run3 e non va
# sovrascritto, anche perche' e' quello con cui si confronta.
tagger = '261211_Run3_test'
tag = tag + "_" + tagger

# used by mkShape to define output directory for root files
# outputDir = 'rootFile'
outputDir = './rootFile/' + tag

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
lumi = 308.631

# The sum of the seven years' own `lumi`, and nothing else: mkPlot does not
# scale with it (mkPlot.py:570 -- the histograms are already scaled to
# luminosity in mkShapes), so this is the number on the plots and in the
# datacard header. Each year's configuration.py is the authority; when one of
# them moves, this has to be summed again.
#
# 2022       8.0
# 2022EE    26.7
# 2023      17.8
# 2023BPix   9.451
# 2024     110.11
# 2025     110.73
# 2026      25.84
#
# 8.0 + 26.7 + 17.8 + 9.451 + 110.11 + 110.73 + 25.84 = 308.631
#
# It read 307.4 until 2026-12-16, from a comment block holding the older
# 2023BPix = 9.5, 2024 = 109.08 and 2025 = 110.48; those three account for
# the 1.231 difference exactly.
#

# used by mkPlot to define output directory for plots
# different from "outputDir" to do things more tidy
outputDirPlots = './plots/' + tag + "v3Blind"


# used by mkDatacards to define output directory for datacards
outputDirDatacard = './datacards/' + tag



