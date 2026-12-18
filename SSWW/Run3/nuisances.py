#
# Nuisances for the combined Run 3 datacard.
#
# Mirrors the order of ../2024/nuisances.py, type by type, and within each type
# lists the year suffixes in a row. What is NOT here, compared with a year's
# file, is everything mkShapes needs in order to PRODUCE the variations:
# 'kind', 'mapUp'/'mapDown', 'folderUp'/'folderDown', the weight expressions.
# Here the variations are already inside the merged file, and of a nuisance
# mkDatacards reads four keys only:
#
#   'name'     the column name in the card, and also the suffix it looks the
#              histogram up by: histo_<sample>_<name>{Up,Down}
#   'type'     'shape' or 'lnN'
#   'skipCMS'  1 ALWAYS, here. Without it mkDatacards prepends 'CMS_' to the
#              name of a shape (mkDatacards.py:452-455), so the column reads
#              'CMS_CMS_res_j_2022' while the histogram it looks up stays the
#              right one: the names in this file are already combine's final
#              ones.
#   'samples'  which processes carry it. For a shape only membership matters,
#              not the value: ['1', '1'] is the years' convention and is kept.
#
# ---------------------------------------------------------------------------
# CAREFUL: this file now has TWO readers, not one.
#
# While it was empty, mkMergeYears took the union of the seven years' nuisances
# to decide what to write. From now on it uses THIS. The two therefore have to
# agree: a name here that the years do not have produces a variation that is
# the nominal in every year, and a name the years have and this file lacks
# disappears from both the merged file and the card.
#
# 'type' is the switch that keeps the two in step:
#
#   'shape'  -> the merge writes histo_<sample>_<name>{Up,Down}, the card
#               writes a 'shape' line
#   'lnN'    -> the merge writes nothing, the card writes the number
#
# so changing a nuisance's type and re-running the merge is consistent by
# construction, while declaring it lnN here and leaving its histograms in the
# merged file counts it twice.
# ---------------------------------------------------------------------------
#
# Why lumi, pileup, UEPS and fake_syst are shapes here and were lnN in the
# years: a per-year normalisation does not survive the sum. In the merged file
# the seven years sit in one histogram, so a number in the card would scale all
# seven at once, and the number is not even the same everywhere -- lumi_1 is
# 1.0138 in 2022, 1.0017 in 2023, 1.0020 from 2024 on. The merge carries them
# over as normalisation-only variations, scaling each year's own nominal by
# that year's own value, which is exact.
# UEPS and CMS_fake_syst, on the other hand, have the same value in all seven
# years, so for those two the ordinary lnN would be equivalent: they are kept
# as shapes for uniformity, and they are the two that can be switched by hand
# (see the commented example at the bottom).
#

mc = [skey for skey in samples if skey not in ('DATA', 'Fake')]

# Identical to the years' list: the three samples with no LHE record carry
# neither LHEScaleWeight nor LHEPdfWeight, hence no scale and no PDF.
lhesamples = [skey for skey in mc if skey not in ('ggWW', 'ZZ', 'WW_DPS')]

# The five year suffixes that appear in the names, in order. Five and not
# seven: 2025 and 2026 have no MC of their own -- they are two eras of the
# Summer24 production -- and inherited the '_2024' names. In a single-year card
# that was harmless; here it means combine CORRELATES 2024, 2025 and 2026 on
# every one of these. It is open point §11 of SSWW/CLAUDE.md, and this file is
# where the choice becomes explicit: decorrelating them needs distinct names in
# the years, BEFORE the merge, not here.
years = ['2022', '2022EE', '2023', '2023Bpix', '2024']

# And then there is this, which is not a slip of whoever writes here but a fact
# about the years' files: in 2023BPix the five per-year JES sources alone spell
# '2023BPix' with a capital P, while that year's other fourteen nuisances spell
# '2023Bpix'. In the years the difference comes from where the string is taken
# from -- jes_sources takes it from the directory name, the rest from the
# tagger's style -- and here it cannot be worked around: the name MUST match
# the histogram's in the merged file character for character, or the card asks
# for a variation that does not exist. Two lists, then, not one.
years_jes = ['2022', '2022EE', '2023', '2023BPix', '2024']


################################ EXPERIMENTAL UNCERTAINTIES  #################################

##### Luminosity
# Correlated across the whole of Run 3, one name each: the per-year value is
# already inside the histogram (see the note at the top). lumi_1 is declared by
# all seven years, lumi_2 from 2023 on, lumi_3 by 2024/2025/2026 only.
for _lumi in ['lumi_1', 'lumi_2', 'lumi_3']:
    nuisances[_lumi] = {
        'name'    : _lumi,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Jet energy resolution
for _y in years:
    nuisances['JER_' + _y] = {
        'name'    : 'CMS_res_j_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Jet energy scale, eleven regrouped sources
# Six are correlated across years and have a single name; five are per year.
# The JES regrouped grouping exists precisely so that the correlations between
# years can differ source by source: summing them would throw that away.
jes_correlated = ['Absolute', 'BBEC1', 'EC2', 'FlavorQCD', 'HF', 'RelativeBal']
jes_per_year   = ['Absolute', 'BBEC1', 'EC2', 'HF', 'RelativeSample']

for _src in jes_correlated:
    nuisances['jesRegroed_' + _src] = {
        'name'    : 'CMS_scale_jesRegroed_' + _src,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }

for _src in jes_per_year:
    for _y in years_jes:                      # years_jes, not years: see above
        nuisances['jesRegroed_%s_%s' % (_src, _y)] = {
            'name'    : 'CMS_scale_jesRegroed_%s_%s' % (_src, _y),
            'skipCMS' : 1,
            'type'    : 'shape',
            'samples' : dict((skey, ['1', '1']) for skey in mc),
        }


##### Unclustered MET
for _y in years:
    nuisances['MET_' + _y] = {
        'name'    : 'CMS_scale_met_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Lepton scale
for _y in years:
    nuisances['lepscale_' + _y] = {
        'name'    : 'CMS_lepscale_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Lepton resolution
for _y in years:
    nuisances['lepres_' + _y] = {
        'name'    : 'CMS_lepres_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### B tagging
# Per flavour, with the part correlated across years kept apart from the
# per-year one: these are the only two shifts instantiated in aliases.py, and
# the full list of the 13 'bc' sources is written and commented out in the
# years.
for _flavour in ['bc', 'light']:
    nuisances['btagSF%s_correlated' % _flavour] = {
        'name'    : 'CMS_btagSF%s_correlated' % _flavour,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }
    for _y in years:
        nuisances['btagSF%s_%s' % (_flavour, _y)] = {
            'name'    : 'CMS_btagSF%s_%s' % (_flavour, _y),
            'skipCMS' : 1,
            'type'    : 'shape',
            'samples' : dict((skey, ['1', '1']) for skey in mc),
        }


##### Trigger efficiency
for _y in years:
    nuisances['trigg_' + _y] = {
        'name'    : 'CMS_eff_hwwtrigger_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Electron efficiency
# In the years this nuisance carries a TODO in capitals saying
#   "IN THIS SAMPLES THERE'S AN ERROR AND SFUP AND SFDO ARE THE SAME"
# (../2022/nuisances.py:225, repeated in the other years). Measured on the
# histograms of tag 261211 that TODO does NOT reproduce: the variation is
# two-sided and opposite, on WW_EWK in WW_joint/mjj
#
#   2022  +1.59% / -1.58%      2023  +1.68% / -1.67%      2024  +0.42% / -0.42%
#
# and on 'top' between twice and three times those values. For comparison
# eff_m in 2022 gives +-0.89%, so electrons weigh more, as one would expect.
# The TODO therefore looks stale -- either the error was in the samples or it
# was fixed upstream -- but it has not been removed from the years: that should
# be checked by whoever wrote it, not inferred from three numbers. Here the
# nuisance is treated like every other, which is the right behaviour if the
# variation is real; were it to come back identical between Up and Down,
# combine's interpolation loses its linear term and the line in the card stops
# constraining anything.
for _y in years:
    nuisances['eff_e_' + _y] = {
        'name'    : 'CMS_eff_e_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Muon efficiency
for _y in years:
    nuisances['eff_m_' + _y] = {
        'name'    : 'CMS_eff_m_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Pileup
# lnN in the years (1.05), a shape here: it is per year, so a single number in
# the combined card would scale the other six as well.
for _y in years:
    nuisances['PU_' + _y] = {
        'name'    : 'CMS_pileup_' + _y,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Parton shower
# Correlated across all years, from PSWeight: no suffix.
for _ps in ['ps_isr', 'ps_fsr']:
    nuisances[_ps] = {
        'name'    : _ps,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in mc),
    }


##### Underlying event
nuisances['UE_CP5'] = {
    'name'    : 'UEPS',
    'skipCMS' : 1,
    'type'    : 'shape',
    'samples' : dict((skey, ['1', '1']) for skey in mc),
}


################################ THEORY UNCERTAINTIES  #################################

##### QCD scale
# Grouped by process, and three of the groupings are physics rather than
# bookkeeping:
#   Vg        Wg/Zg and WgS/ZgS are one amcatnlo sample each, split by the mass
#             window of the generated Z*: not two processes.
#   WZ_EWK    EWK WZ and its interference come from the same madgraph setup;
#             QCD WZ is powheg and stands on its own.
#   SSWW_EWK  the three polarised samples are the helicity decomposition of
#             WW_EWK from a single madgraph setup, so a scale variation moves
#             them together. Partly degenerate with mu_LX: keep it shape-only
#             in the fit rather than splitting the nuisance here.
_qcdscale = {
    'DY'       : ['DY'],
    'top'      : ['top'],
    'tVx'      : ['tVx'],
    'WZ'       : ['WZJJ_QCD', 'WZSJJ_QCD'],
    'WZ_EWK'   : ['WZJJ_EWK', 'WZSJJ_EWK', 'WZJJ_Int'],
    'Vg'       : ['Wg', 'Zg', 'WgS', 'ZgS'],
    'VVV'      : ['VVV'],
    'ggH'      : ['ggH_hww'],
    'qqH'      : ['qqH_hww'],
    'higgs'    : ['higgs'],
    'OSWW'     : ['OSWW'],
    'WW_QCD'   : ['WW_QCD'],
    'WW_Int'   : ['WW_Int'],
    # 'WW_EWK' belongs in this group and is left out of it because the sample
    # itself is commented out in samples.py for the polarisation fit -- the
    # three polarised samples below are its decomposition. Put it back in both
    # places together, never in one alone, or the assert below stops the run.
    'SSWW_EWK' : ['VBS_SSWW_WWCM_LL', 'VBS_SSWW_WWCM_TL',
                  'VBS_SSWW_WWCM_TT'],
}

## The same check as in the years: every sample with an LHE record has exactly
## one scale nuisance, and no key names a sample that does not exist. A key
## with no sample is never applied, silently, and that is how fourteen samples
## once ended up with no scale uncertainty at all.
_covered = [s for _group in _qcdscale.values() for s in _group]
assert sorted(_covered) == sorted(lhesamples), (
    'QCDscale does not cover the LHE samples: missing %s, not a sample %s, '
    'repeated %s' % (sorted(set(lhesamples) - set(_covered)),
                     sorted(set(_covered) - set(lhesamples)),
                     sorted({s for s in _covered if _covered.count(s) > 1})))

for _proc, _skeys in _qcdscale.items():
    nuisances['QCDscale_' + _proc] = {
        'name'    : 'QCDscale_' + _proc,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in _skeys),
    }


##### PDF
# 99 eigenvectors plus alpha_s. Members 0 and 100 are the central member,
# constant at 1, and the years skip them; 101/102 are the alpha_s variations
# and have two real sides. In the years the eigenvector members are MIRRORED
# (down = 2 - up): with Up equal to Down the linear term of combine's
# interpolation cancels and the PDF uncertainty almost vanishes from the fit.
for _i in range(1, 100):
    nuisances['pdf_ev%d' % _i] = {
        'name'    : 'pdf_ev%d' % _i,
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in lhesamples),
    }

nuisances['pdf_alphas'] = {
    'name'    : 'pdf_alphas',
    'skipCMS' : 1,
    'type'    : 'shape',
    'samples' : dict((skey, ['1', '1']) for skey in lhesamples),
}


##### LO->NLO k-factor of the polarised samples
# The band grows with mjj -- +-0.9% at 500 GeV, +-4% above 3 TeV -- so it is
# correlated with mjj and hence with the network score: a shape, not a lnN.
_polarised = [skey for skey in ('VBS_SSWW_WWCM_LL', 'VBS_SSWW_WWCM_TL',
                                'VBS_SSWW_WWCM_TT') if skey in mc]
if _polarised:
    nuisances['kfactor_VV_NLO'] = {
        'name'    : 'CMS_VV_NLO_LO_KF',
        'skipCMS' : 1,
        'type'    : 'shape',
        'samples' : dict((skey, ['1', '1']) for skey in _polarised),
    }


################################ NONPROMPT  #################################

##### Systematic on the nonprompt estimate
# 1.3 in all seven years, so here the lnN would be equivalent: it is one of the
# two that can be taken back to a number, see the example at the bottom.
nuisances['fake_syst'] = {
    'name'    : 'CMS_fake_syst',
    'skipCMS' : 1,
    'type'    : 'shape',
    'samples' : {'Fake': ['1', '1']},
}

##### Fake rate, per flavour and per year
# The four families come from the fakeW* variations: Ele/Mu for the systematic,
# StatEle/StatMu for the statistics of the maps.
for _flavour in ['e', 'm']:
    for _y in years:
        nuisances['fake_%s_%s' % (_flavour, _y)] = {
            'name'    : 'CMS_fake_%s_%s' % (_flavour, _y),
            'skipCMS' : 1,
            'type'    : 'shape',
            'samples' : {'Fake': ['1', '1']},
        }
    for _y in years:
        nuisances['fake_stat_%s_%s' % (_flavour, _y)] = {
            'name'    : 'CMS_fake_stat_%s_%s' % (_flavour, _y),
            'skipCMS' : 1,
            'type'    : 'shape',
            'samples' : {'Fake': ['1', '1']},
        }


################################ MC STATISTICS  #################################

# combine's autoMCStats. mkDatacards treats the key 'stat' specially and never
# looks for a 'name', which is why this entry has none.
nuisances['stat'] = {
    'type'    : 'auto',
    'maxPoiss': '10',
    'includeSignal': '0',
    'samples' : {},
}


# ===========================================================================
# EXAMPLE: the same nuisance written as a lnN instead of a shape.
#
# Only valid for the ones whose value is identical in all seven years -- today
# UEPS and CMS_fake_syst -- because there scaling each year's nominal and
# scaling the sum give the same answer. NOT for lumi_* and CMS_pileup_*: those
# values differ by year and a lnN would scale all seven with one number.
#
# Changing the type here is enough: the merge stops writing its histograms (it
# skips lnN) and the card writes the number. But the merge has to be re-run,
# otherwise the shapes stay in the merged file and the uncertainty counts
# twice.
#
# nuisances['UE_CP5'] = {
#     'name'    : 'UEPS',
#     'skipCMS' : 1,
#     'type'    : 'lnN',
#     'samples' : dict((skey, '1.015') for skey in mc),
# }
#
# Asymmetric, should it ever be needed: the value is the string 'up/down'.
#
# nuisances['fake_syst'] = {
#     'name'    : 'CMS_fake_syst',
#     'skipCMS' : 1,
#     'type'    : 'lnN',
#     'samples' : {'Fake': '1.3/0.7'},
# }
# ===========================================================================
