#
# Cut to be applied on top of everything else --> speed up
# two same sign leptons
#
supercut = '   Lepton_pdgId.size() > 1 \
            && Lepton_pdgId[0] * Lepton_pdgId[1] > 0 '



#
# njet is defined in aliases.py
#

cuts['FRmeasurement-emu'] = {
   'expr': 'emu',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}


cuts['FRmeasurement-mue'] = {
   'expr': 'mue',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}

cuts['FRmeasurement-ee'] = {
   'expr': 'ee',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}

cuts['FRmeasurement-mumu'] = {
   'expr': 'mumu',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}


