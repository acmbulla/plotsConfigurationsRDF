#
# Cut to be applied on top of everything else --> speed up
# two same sign leptons
#
supercut = '   Lepton_pdgId.size() > 1 \
            && Lepton_pdgId[0] * Lepton_pdgId[1] > 0 \
            && PuppiMET_pt>30 \
            && Lepton_electronTightCharge[0] == 2 \
            && Lepton_electronTightCharge[1] == 2 '

#
# electronTightCharge == 2
#



#
# njet is defined in aliases.py
#

cuts['FRmeasurement_emu'] = {
   'expr': 'emu',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}


cuts['FRmeasurement_mue'] = {
   'expr': 'mue',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}

cuts['FRmeasurement_ee'] = {
   'expr': 'ee',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}

cuts['FRmeasurement_mumu'] = {
   'expr': 'mumu',
   'categories' : {
      '0j' : 'njet == 0',
      '1j' : 'njet == 1',
      '2j' : 'njet >= 2',
   }
}


