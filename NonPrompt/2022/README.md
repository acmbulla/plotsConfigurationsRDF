NonPrompt analysis 2022
====

Setup:

    source setup.sh
    source ../../../latinoRDF/setup.sh

Histogram production


Prepare the scripts:

    mkShapes.py  --pycfg=configuration.py
    mkShapes.py  --pycfg=configurationDenominator.py
    mkShapes.py  --pycfg=configurationLooseTight.py
    mkShapes.py  --pycfg=configurationTightLoose.py


NB: the preparation of the scripts will clean all the compiled code.

Compile the scripts locally:

    mkShapes.py  --pycfg=configuration.py     --localCompile

Compile the scripts on cluster:

    mkShapes.py  --pycfg=configuration.py     --parallelCompile

Submit on batch system (if the excutable was not compiled, it will compile and then run):

    mkShapes.py  --pycfg=configuration.py --submitBatch
    mkShapes.py  --pycfg=configuration.py --submit

    mkShapes.py  --pycfg=configuration.py --submitBatch
    mkShapes.py  --pycfg=configurationDenominator.py --submitBatch
    mkShapes.py  --pycfg=configurationLooseTight.py --submitBatch
    mkShapes.py  --pycfg=configurationTightLoose.py --submitBatch

Check if done:

    mkShapes.py  --pycfg=configuration.py --checkBatch

    mkShapes.py  --pycfg=configuration.py --checkBatch
    mkShapes.py  --pycfg=configurationDenominator.py --checkBatch
    mkShapes.py  --pycfg=configurationLooseTight.py --checkBatch
    mkShapes.py  --pycfg=configurationTightLoose.py --checkBatch

Resubmit:

    mkShapes.py  --pycfg=configuration.py --checkBatch --resubmit
    mkShapes.py  --pycfg=configuration.py --resubmit

Hadd the root files:

    mkShapes.py  --pycfg=configuration.py --hadd
    mkShapes.py  --pycfg=configuration.py --haddBatch

    mkShapes.py  --pycfg=configurationDenominator.py --hadd

    mkShapes.py  --pycfg=configuration.py --hadd
    mkShapes.py  --pycfg=configurationDenominator.py --hadd
    mkShapes.py  --pycfg=configurationLooseTight.py --hadd
    mkShapes.py  --pycfg=configurationTightLoose.py --hadd

Plot:

    mkPlot.py  --pycfg=configuration.py
    mkPlot.py  --pycfg=configuration.py  --showIntegralLegend 1

    mkPlot.py  --pycfg=configuration.py  --showIntegralLegend 1 --skipMissingNuisance

    mkPlot.py  --pycfg=configuration.py  --showIntegralLegend 1 --skipMissingNuisance   --plotNormalizedDistributions
    mkPlot.py  --pycfg=configuration.py  --showIntegralLegend 1 --skipMissingNuisance   --plotNormalizedDistributions  --silentMode


    mkPlot.py  --pycfg=configurationDenominator.py  --showIntegralLegend 1 --skipMissingNuisance


Datacards:

    mkDatacards.py  --pycfg=configuration.py

Dump the trees:

    mkSnapshot.py   --pycfg=configuration.py
    mkSnapshot.py   --pycfg=configuration.py  --submitBatch
    mkSnapshot.py   --pycfg=configuration.py  --checkBatch


Readable:

    easyDescription.py --inputFileSamples      samples.py     --outputFileSamples      extended_samples.py
    easyDescription.py --inputFileCuts         cuts.py        --outputFileCuts         extended_cuts.py
    easyDescription.py --inputFileNuisances    nuisances.py   --outputFileNuisances    extended_nuisances.py   --inputFileSamples      samples.py



