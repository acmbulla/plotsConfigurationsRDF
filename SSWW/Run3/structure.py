#
# Datacard structure for the combined Run 3 polarisation fit.
#
# Read by mkDatacards.py, which loops over the samples of samples.py and
# indexes structure[sampleName] for each of them (mkDatacards.py:161-173).
# So every sample declared in samples.py MUST have an entry here: a missing
# one is a KeyError, not a sample quietly left out.
#
#   'isSignal' : 1   signal, cumulative -- all of them appear together in every
#                    card, which is what lets combine fit their rates
#                    simultaneously
#   'isSignal' : 2   signal, alternative -- one card is written per alternative
#                    signal, each carrying that one plus all the cumulative
#                    ones. For comparing exclusive hypotheses, not for a
#                    simultaneous fit.
#   'isSignal' : 0   background
#   'isData'   : 1   the observation
#
# Other keys mkDatacards understands, none of them used here:
# 'removeFromCuts' (drop the process from the listed regions),
# 'scaleSampleForDatacard' (a factor, or a dict per cut),
# 'removeStatUnc' (keep the process out of autoMCStats).
#
# ---------------------------------------------------------------------------
# THE SIGNAL IS THE THREE POLARISED SAMPLES, AND WW_EWK IS THEREFORE GONE.
#
# VBS_SSWW_WWCM_{LL,TL,TT} are the helicity decomposition of WW_EWK, produced
# from one madgraph setup: they are the SAME EVENTS, split by polarisation.
# Having both in a card counts the electroweak same-sign WW twice -- once whole
# and once in pieces -- and the fit has no way of knowing.
#
# WW_EWK is commented out below for that reason. It has to be commented out in
# samples.py too, and for a reason worth knowing: present in samples.py and
# absent here is a KeyError, and present in both with isSignal 0 is the double
# counting. There is no third option.
#
# The consequence to accept: samples.py drives the merge as well, so dropping
# WW_EWK there means the next merged file holds no WW_EWK histograms and the
# inclusive-vs-polarised comparison cannot be made from it. The file already
# produced still has them. If that comparison matters, make it before
# re-merging, or keep a second configuration directory for it.
#
# WW_QCD and WW_Int stay: QCD production and the EWK/QCD interference are
# different events from the polarised samples, not a decomposition of them.
#
# One more thing this configuration does not fix: the three polarised samples
# carry the LO->NLO k-factor (mcCommonWeight * kfWW, -18% on the signal in the
# SR) while WW_EWK stays LO. That is why the comparison is shifted and has to
# be read knowing it -- see SSWW/CLAUDE.md §5.
# ---------------------------------------------------------------------------


##### Signal: the polarisation decomposition of EWK same-sign WW

structure['VBS_SSWW_WWCM_LL'] = {
     'isSignal' : 1,
     'isData'   : 0,
}

structure['VBS_SSWW_WWCM_TL'] = {
     'isSignal' : 1,
     'isData'   : 0,
}

structure['VBS_SSWW_WWCM_TT'] = {
     'isSignal' : 1,
     'isData'   : 0,
}

# The inclusive EWK sample the three above decompose. Out of the fit: see the
# note at the top. Keep it commented in samples.py as well.
# structure['WW_EWK'] = {
#      'isSignal' : 0,
#      'isData'   : 0,
# }

# The inclusive EWK+QCD sample of the same final state, already commented out
# in samples.py: with WW_QCD and WW_Int in the list it would be those events a
# second time.
# structure['VBS_SSWW'] = {
#      'isSignal' : 0,
#      'isData'   : 0,
# }


##### Same-sign WW that is not the signal

structure['WW_QCD'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['WW_Int'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['WW_DPS'] = {
     'isSignal' : 0,
     'isData'   : 0,
}


##### WZ, the main irreducible background

structure['WZJJ_EWK'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['WZJJ_QCD'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['WZJJ_Int'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

# The same datasets, low-mass Z* leg: an exclusive window on Gen_ZGstar_mass,
# so nothing is double counted.
structure['WZSJJ_EWK'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['WZSJJ_QCD'] = {
     'isSignal' : 0,
     'isData'   : 0,
}


##### V+gamma: prompt photon and internal conversion, same files, disjoint
##### windows on Gen_ZGstar_mass

structure['Zg'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['Wg'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['ZgS'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['WgS'] = {
     'isSignal' : 0,
     'isData'   : 0,
}


##### Other backgrounds

structure['DY'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['top'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['tVx'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['ggWW'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['ZZ'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['VVV'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['OSWW'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['ggH_hww'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['qqH_hww'] = {
     'isSignal' : 0,
     'isData'   : 0,
}

structure['higgs'] = {
     'isSignal' : 0,
     'isData'   : 0,
}


##### Nonprompt, data driven

structure['Fake'] = {
     'isSignal' : 0,
     'isData'   : 0,
}


##### The observation

structure['DATA'] = {
     'isSignal' : 0,
     'isData'   : 1,
}
