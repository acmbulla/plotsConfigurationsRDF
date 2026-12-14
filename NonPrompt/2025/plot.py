# plot configuration

#
# Groups of samples to improve the plots.
# If not defined, normal plots is used
#

Red=632; Violet=880; Green=416; Orange=800; Yellow=400; Azure=860

groupPlot['DY']  = {
    'nameHR':'DY',
    'isSignal':0,
    'color': Green + 2,
    'samples':['DY'],
    'fill': 1001
}

groupPlot['top']  = {
    'nameHR':"top and ttbar",
    'isSignal':0,
    'color': Yellow,
    'samples':['top'],
    'fill': 1001
}

# groupPlot['Fake']  = {
#     'nameHR':'Non-prompt',
#     'isSignal':0,
#     'color': Violet,
#     'samples':['Fake'],
#     'fill': 1001
# }



# keys here must match keys in samples.py

plot['DY']  = {
    'color':Green + 2,
    'isSignal':0,
    'isData':0,
    'scale':1.0
}

plot['top']  = {
    'color':Yellow,
    'isSignal':0,
    'isData':0,
    'scale':1.0
}

# plot['Fake']  = {
#     'color':Violet,
#     'isSignal':0,
#     'isData':0,
#     'scale':1.0
# }


##Data

plot['DATA']  = {
    'nameHR':'Data',
    'color':1,
    'isSignal':0,
    'isData':1,
    'isBlind':0,
    'scale':1.0
}

# additional options
legend['lumi'] = 'L = 110.73/fb'
legend['sqrt'] = '#sqrt{s} = 13.6 TeV'
