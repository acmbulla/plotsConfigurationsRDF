
samples['DY'] = {
}

samples['top'] = {
}

samples['tVx'] = {
}

samples['ggWW'] = {
}

samples['WZJJ_EWK'] = {
}

samples['WZJJ_QCD'] = {
}

samples['WZJJ_Int'] = {
}

samples['ZZ'] = {
}    

samples['WW_DPS'] = {
}
  
samples['Zg'] = {
}

samples['Wg'] = {
}

samples['ZgS'] = {
} 

samples['WgS'] = {
}

samples['WZSJJ_EWK'] = {
}

samples['WZSJJ_QCD'] = {
}

samples['VVV'] = {
}

samples['ggH_hww'] = {
}

samples['qqH_hww'] = {
}

samples['higgs'] = {
}

samples['OSWW'] = {
}  

# samples['VBS_SSWW'] = {
# }

samples['VBS_SSWW_WWCM_LL'] = {
}

samples['VBS_SSWW_WWCM_TL'] = {
}

samples['VBS_SSWW_WWCM_TT'] = {
}

# COMMENTED OUT for the polarisation fit. VBS_SSWW_WWCM_{LL,TL,TT} are the
# helicity decomposition of this very sample, from one madgraph setup: the same
# events, split by polarisation. Declaring both counts electroweak same-sign WW
# twice, once whole and once in pieces.
#
# It has to go HERE and not only in structure.py: mkDatacards loops over this
# file and indexes structure[sampleName], so a sample present here and absent
# there is a KeyError, while present in both with isSignal 0 is the double
# counting. There is no third option -- except listing every cut in
# 'removeFromCuts', which works but silently lets the sample back in the day a
# region is added.
#
# The price: this file drives mkMergeYears too, so from the next merge on the
# combined file carries no WW_EWK histograms and the inclusive-vs-polarised
# comparison cannot be made from it. The file produced before this change still
# has them. Uncommenting this line and the WW_EWK block in structure.py puts
# the inclusive measurement back, and then the three polarised ones have to go.
# samples['WW_EWK'] = {
# }

samples['WW_QCD'] = {
}

samples['WW_Int'] = {
}

samples['DATA'] = {
}

samples['Fake'] = {
}
