#
# NB: mcALL is defined in samples.py
#

nuisances['lumi_1'] = {
    'name': 'lumi_1',
    'type': 'lnN',
    'samples': dict((skey, '1.0020') for skey in mcALL)
}

nuisances['lumi_2'] = {
    'name': 'lumi_2',
    'type': 'lnN',
    'samples': dict((skey, '1.0068') for skey in mcALL)
}

nuisances['lumi_3'] = {
    'name': 'lumi_3',
    'type': 'lnN',
    'samples': dict((skey, '1.0144') for skey in mcALL)
}

