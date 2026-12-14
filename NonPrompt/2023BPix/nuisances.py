#
# NB: mcALL is defined in samples.py
#

nuisances['lumi_1'] = {
    'name': 'lumi_1',
    'type': 'lnN',
    'samples': dict((skey, '1.0017') for skey in mcALL)
}

nuisances['lumi_2'] = {
    'name': 'lumi_2',
    'type': 'lnN',
    'samples': dict((skey, '1.0127') for skey in mcALL)
}

