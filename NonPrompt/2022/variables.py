#'fold' : # 0 = not fold (default), 1 = fold underflowbin, 2 = fold overflow bin, 3 = fold underflow and overflow

#
# NB: if a variable is defined in "aliases.py" it will NOT be overwritten here! Change the name if you want a new definition of a variable!
# NB: the result must be float (Histo1D<float>), e.g. use -9999.f and not -9999.
#

variables['events']  = {   'name': '1.f',
                           'range' : (1,0,2),
                           'xaxis' : 'events',
                           'fold' : 3
}

variables['ptl1']  = {
                           'name': 'Lepton_pt.size() > 0 ? Lepton_pt[0] : -9999.f',
                           'range' : (20,0.,200),
                           'xaxis' : 'p_{T} 1st lepton [GeV]',
                           'fold'  : 3
                           }

variables['ptl2']  = {
                           'name': 'Lepton_pt.size() > 1 ? Lepton_pt[1] : -9999.f',
                           'range' : (20,0.,100),
                           'xaxis' : 'p_{T} 2nd lepton [GeV]',
                           'fold'  : 3
                           }

#
# NB: both x and y variables must be defined somewhere (variables.py or aliases.py) or already in the variables in the ttree
#
variables['ptl1vsptl2']  = {
                           'name': 'ptl1:ptl2',   # NB: only one ":" is allowed
                           'range' : ([0, 25, 30, 35, 50],[0, 25, 30, 35, 50],),
                           'xaxis' : 'p_{T} 1st lepton [GeV] : p_{T} 2nd lepton [GeV]',
                           'fold'  : 3,
                           'is2d'  : 1
                           }



variables['mll']  = {   'name': 'mll',
                        'range' : (20,0,200),
                        'xaxis' : 'm_{ll} [GeV]',
                        'fold' : 3,
                        }

variables['njet']  = {
                       'name': 'njet',
                       'range' : (5,0,5),
                       'xaxis' : 'Number of jets',
                       'fold' : 2
                       }

variables['met']  = {   'name': 'PuppiMET_pt',
                        'range' : (20,0,200),
                        'xaxis' : 'p_{T}^{miss} [GeV]',
                        'fold' : 3,
                        }




