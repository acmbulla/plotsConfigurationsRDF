# snapshot.py -- spazio 2 leptoni (same-sign)
#
# Flat tree per rifare la chiusura dei fake fuori dai job: il peso di fake, il
# tight/loose, il binning in pT-eta, la soglia dell'away jet e la categoria di
# b restano tutti liberi dopo che i job sono girati. E' lo stesso principio di
# FakesNum/snapshot.py sul branch FakeRate -- ri-binnare non deve voler dire
# rileggere nanoAOD.
#
# NB: gli alias che servono alla misura del fake NON sono in 2024/aliases.py.
# Stanno in FakesNum/aliases.py, che vive sul branch FakeRate e non e' questo
# spazio. Quelli necessari sono quindi definiti qui in fondo (vedi la sezione
# "Alias mancanti nello spazio 2 leptoni"): snapshot.py riceve lo stesso dict
# `aliases` che poi usa il factory, e lo legge solo mkSnapshot.py -- quindi le
# shape non cambiano e non c'e' niente da ricompilare per mkShapes.

# -------------------------------------------------------------------
# Regione da cui si prende lo snapshot
#
# Deve essere una chiave di `cuts` e viene usata come identificatore C++
# (`node_<nome>`). La definisco qui e non in cuts.py di proposito: cuts.py lo
# legge anche mkShapes.py, e una regione in piu' la' sarebbe una regione in
# piu' in ogni produzione di shape.
#
# E' l'UNIONE delle regioni di misura, non una di esse: same-sign SF, same-sign
# DF, DY (OS SF sotto il picco Z) e top (OS DF con b-tag) escono tutte da questo
# albero, come cuts['dump'] in FakesNum e' l'unione di FR e DY.
#
# Per questo NON c'e' la richiesta di same-sign. `ee`, `mumu`, `emu` in
# aliases.py sono same-sign per costruzione (il prodotto dei pdgId e'
# positivo): usarli qui taglierebbe via ogni coppia di segno opposto, e con
# essa la regione DY da cui si misura il prompt rate e si ricavano i fattori
# data/MC. Via anche il veto sul picco Z, che e' la regione DY stessa.
# Il segno e il flavour restano come branch (isSS / isOS / isSF / isEE).
#
# Cosa resta FUORI dal taglio, e perche':
#  - PuppiMET. Sotto 30 e' la chiusura dei fake, sopra 30 e' la base della SR,
#    e sopra 30 con un b-tag e' la CR di top. Tagliarla qui vorrebbe dire
#    risottomettere per guardare le altre.
#  - b-tag, mjj, detajj, zstar: tutti branch, nessuno tagliato.
#  - niente trigger a nessun livello: la decisione e' una colonna, cosi' l'OR
#    di analisi e la de-overlap fra primary dataset si applicano offline.
# Il supercut (>=2 jet > 30, lep0 > 25) vale comunque a monte.
# -------------------------------------------------------------------
cuts['TwoLep'] = {
    'expr': 'nLepSel == 2 && mll > 12'
}

cut_to_dump = 'TwoLep'

# -------------------------------------------------------------------
# Dove salvare i TTree
#
# Una directory per set di branch, come insegna Fakes_an128: haddnano
# zero-riempie un branch che un file non ha, quindi scrivere in una cartella
# vecchia non fa fallire il merge -- mescola in silenzio due produzioni.
# -------------------------------------------------------------------
# Cartella nuova: la produzione precedente in Fakes_latest ha dentro il
# supercut VBS e non va mescolata con questa.
folder_where_to_save_trees = '/eos/cms/store/group/phys_smp/ec/Latinos/HWWNano/Summer24_150x_nAODv15_Full2024v15/snapshot/Fakes_2l_loose'

# ===================================================================
# Alias mancanti nello spazio 2 leptoni
#
# Portati da FakeRate:SSWW/2024/FakesNum/aliases.py. Qui sono definiti solo
# quelli che in 2024/aliases.py non esistono: `ptll`, `mth`, `dphill`, `drll`,
# `detall`, `dphijj` NON sono fra questi, perche' nello spazio 2 leptoni
# arrivano dal nanoAOD (aliases.py li usa via `_absent(...)`) e ridefinirli
# come alias li ombreggerebbe.
#
# `mt_l0` non e' portato: `fr_mt_l0` in aliases.py e' la stessa quantita' sul
# leading lepton, solo scritta su Lepton_* invece che su SelLep_* -- e sotto
# nLepSel == 2 le due collezioni coincidono sui primi due.
#
# Niente pow() su un RVec, da nessuna parte: pow(x, 2) prende l'overload a
# esponente intero e TRONCA la base. E' il bug che ha fatto sottostimare
# nAwayJet* in ogni snapshot prodotto finora (dR = sqrt(int(deta)^2 +
# int(dphi)^2), cioe' 0 ogni volta che |deta| < 1 e |dphi| < 1). Le versioni
# qui sotto usano ROOT::VecOps::DeltaR / DeltaPhi.
# ===================================================================

# mkSnapshot esegue questo file con un namespace minimo (os/sys/re/glob, piu'
# `samples`, `cuts`, `aliases`): NON eredita niente di aliases.py, quindi ALL,
# mc, bAlgo e btagging_WPs vanno ricostruiti qui. Le liste di sample si
# rifanno con la stessa regola di aliases.py; la tabella dei WP di b-tag si
# LEGGE da aliases.py invece di essere ricopiata, cosi' non puo' divergere in
# silenzio se qualcuno la cambia la'. Il cwd e' la directory di configurazione
# (e' da la' che vengono letti configuration.py e tutti gli altri).
_ALL   = [_s for _s in samples]
_fakes = [_s for _s in samples if _s == 'Fake' or _s.startswith('Fake_')]
_mc    = [_s for _s in samples if _s != 'DATA' and _s not in _fakes]

def _from_aliases(_name):
    """Il letterale assegnato a `_name` in aliases.py, senza eseguirlo."""
    import ast
    for _node in ast.parse(open('aliases.py').read()).body:
        if (isinstance(_node, ast.Assign)
                and any(getattr(t, 'id', None) == _name for t in _node.targets)):
            return ast.literal_eval(_node.value)
    raise RuntimeError('%s non trovato in aliases.py' % _name)

_bAlgo = _from_aliases('bAlgo')
_bWPs  = _from_aliases('btagging_WPs')[_bAlgo]


# -------- prompt gen-matching per lepton selezionato, per la sottrazione.
# Per lepton e non per evento: quale lepton e' prompt e' esattamente quello che
# serve al loop sul probe. E' il branch con cui si fa la chiusura MC-truth, e
# nello spazio 2 leptoni non c'era.
aliases['SelLep_promptgenmatched'] = {
    'expr': 'Take(ROOT::VecOps::RVec<int>(Lepton_promptgenmatched), nLepSel)',
    'samples': _mc
}

# -------- mT del leading lepton.
# `fr_mt_l0` in aliases.py e' la stessa quantita', ma measureFakeRate.py:589 lo
# chiede con QUESTO nome e senza condizioni: un file che non lo ha viene
# scartato in blocco ("missing [...]; skipped"), senza misura e senza errore.
# Scritto su SelLep_* come in FakesNum, non su Lepton_*.
aliases['mt_l0'] = {
    'expr': ('nLepSel > 0'
             ' ? sqrt(2.f * SelLep_pt[0] * PuppiMET_pt'
             '      * (1.f - cos(ROOT::VecOps::DeltaPhi(SelLep_phi[0], (float)PuppiMET_phi))))'
             ' : -1.f'),
    'samples': _ALL
}

# -------- geometria lepton-MET, per lepton
aliases['SelLep_mt'] = {
    'expr': ('sqrt(2.f * SelLep_pt * PuppiMET_pt'
             ' * (1.f - cos(ROOT::VecOps::DeltaPhi(SelLep_phi, (float)PuppiMET_phi))))'),
    'samples': _ALL
}
aliases['SelLep_dphiMET'] = {
    'expr': 'abs(ROOT::VecOps::DeltaPhi(SelLep_phi, (float)PuppiMET_phi))',
    'samples': _ALL
}

# -------- dR dal jet leading, per lepton.
# E' il requisito legacy di away jet della AN (dR > 1.0 dal jet piu' duro
# dell'evento), che NON e' quello che implementano i contatori nAwayJet*
# (dR > 0.7 da OGNI lepton selezionato). Raggio diverso, jet diverso,
# quantificatore diverso: il denominatore legacy non si ricostruisce dai
# contatori, serve questo array.
aliases['SelLep_drJet0'] = {
    # CleanJet_pt.size(), not nCleanJet: the counter is nominal in the
    # varied friends while CleanJet_eta/phi below are varied, so the guard
    # has to come from the same arrays it is guarding. See aliases.py.
    'expr': ('CleanJet_pt.size() > 0'
             ' ? ROOT::VecOps::DeltaR('
             '     SelLep_eta,'
             '     ROOT::VecOps::RVec<float>(SelLep_eta.size(), CleanJet_eta[0]),'
             '     SelLep_phi,'
             '     ROOT::VecOps::RVec<float>(SelLep_phi.size(), CleanJet_phi[0]))'
             ' : ROOT::VecOps::RVec<float>(SelLep_pt.size(), -1.f)'),
    'samples': _ALL
}

# -------- la coppia: carica e flavour.
# `ee`, `mumu`, `emu` in aliases.py sono gia' same-sign per costruzione (il
# prodotto dei pdgId e' positivo). Questi tre separano il segno dal flavour, che
# e' quello che serve per guardare i charge flip accanto ai fake.
aliases['isSS'] = {
    'expr': 'nLepSel == 2 && SelLep_pdgId[0] * SelLep_pdgId[1] > 0',
    'samples': _ALL
}
aliases['isEE'] = {
    'expr': ('nLepSel == 2 && abs(SelLep_pdgId[0]) == 11'
             ' && abs(SelLep_pdgId[1]) == 11'),
    'samples': _ALL
}
aliases['isOS'] = {
    'expr': 'nLepSel == 2 && SelLep_pdgId[0] * SelLep_pdgId[1] < 0',
    'samples': _ALL
}
aliases['isSF'] = {
    'expr': 'nLepSel == 2 && abs(SelLep_pdgId[0]) == abs(SelLep_pdgId[1])',
    'samples': _ALL
}

# -------- b tagging ai due working point.
# bVeto / bReq in aliases.py sono al WP di analisi e con le soglie di jet della
# SR (20 per il veto, 30 per la richiesta). Questi sono i contatori nudi ai due
# WP, cosi' la categoria di b resta una scelta offline.
# Il WP loose ha la soglia di discriminante piu' BASSA, quindi tagga piu' jet e
# da' il veto piu' forte; medium e' il veto piu' debole e il campione piu'
# grande. btagging_WPs e bAlgo arrivano da aliases.py.
for _wpname in ('loose', 'medium'):
    _bthr = _bWPs[_wpname]
    aliases['nBJet_' + _wpname] = {
        'expr': (f'Sum(CleanJet_pt > 20. && abs(CleanJet_eta) < 2.5'
                 f'    && Take(Jet_btag{_bAlgo}, CleanJet_jetIdx, -999.f) > {_bthr})'),
        'samples': _ALL
    }

# bVeto_loose NON e' definito: il WP di analisi in aliases.py e' GIA' 'loose'
# (WP = 'loose', riga 509) e bVeto conta gli stessi jet con la stessa soglia,
# quindi sarebbe lo stesso branch due volte. Al WP medium il veto non c'e'
# ancora, e serve, perche' e' l'unico modo di cambiare categoria di b offline.
aliases['bVeto_medium'] = {
    'expr': 'nBJet_medium == 0',
    'samples': _ALL
}

# -------- attivita' adronica.
# njet* conta ogni jet sopra soglia senza richiesta di dR; nAwayJet* chiede
# dR > 0.7 da ogni lepton selezionato. La coppia (njet20, nAwayJet20) dice
# quanta dell'attivita' adronica e' dei leptoni stessi -- che e' la prima cosa
# da guardare quando un fake rate misurato in un ambiente di jet viene applicato
# in un altro. Tre soglie come branch: la scansione e' gratis offline.
for _thr in (20, 30, 40):
    aliases['njet%d' % _thr] = {
        'expr': 'Sum(CleanJet_pt > %d.f && abs(CleanJet_eta) < 5.0)' % _thr,
        'samples': _ALL
    }

# L'indice e' clampato e non protetto: `nLepSel < 2 || <RVec>` NON fa
# short-circuit, perche' ROOT::VecOps::operator|| prende uno scalare e un RVec
# e restituisce un RVec, quindi SelLep_eta[1] viene letto anche con un solo
# lepton. Il guard da' comunque la risposta giusta, ma e' una lettura oltre la
# fine; `[nLepSel > 1 ? 1 : 0]` non costa niente e la rimuove.
_dr_to = ('ROOT::VecOps::DeltaR('
          '  CleanJet_eta,'
          '  ROOT::VecOps::RVec<float>(CleanJet_eta.size(), SelLep_eta[%s]),'
          '  CleanJet_phi,'
          '  ROOT::VecOps::RVec<float>(CleanJet_phi.size(), SelLep_phi[%s]))')
for _thr in (20, 30, 40):
    aliases['nAwayJet%d' % _thr] = {
        'expr': (
            'Sum(CleanJet_pt > %d.f && abs(CleanJet_eta) < 5.0'
            '    && (nLepSel < 1 || %s > 0.7)'
            '    && (nLepSel < 2 || %s > 0.7))'
            % (_thr, _dr_to % ('0', '0'),
               _dr_to % ('nLepSel > 1 ? 1 : 0', 'nLepSel > 1 ? 1 : 0'))),
        'samples': _ALL
    }

aliases['ht_jets'] = {
    'expr': 'Sum(CleanJet_pt[CleanJet_pt > 20.f && abs(CleanJet_eta) < 5.0])',
    'samples': _ALL
}

# I due jet leading come scalari, cosi' offline non serve indicizzare array.
# CleanJet_* non ha copia piatta nel nanoAOD.
for _i in (0, 1):
    aliases['jet%d_pt' % _i] = {
        'expr': 'CleanJet_pt.size() > %d ? CleanJet_pt[%d] : -1.f' % (_i, _i),
        'samples': _ALL
    }
    aliases['jet%d_eta' % _i] = {
        'expr': 'CleanJet_eta.size() > %d ? CleanJet_eta[%d] : -99.f' % (_i, _i),
        'samples': _ALL
    }

# dphi minimo fra MET e qualunque jet: e' la presa sulla MET che e' davvero
# cattiva misura di un jet e non un neutrino, cioe' quello che popola la coda
# a bassa MET della regione QCD.
aliases['mindphi_MET_jet'] = {
    'expr': ('Sum(CleanJet_pt > 20.f) > 0'
             ' ? (float)ROOT::VecOps::Min('
             '     abs(ROOT::VecOps::DeltaPhi('
             '       CleanJet_phi[CleanJet_pt > 20.f], (float)PuppiMET_phi)))'
             ' : -1.f'),
    'samples': _ALL
}

# ===================================================================
# Branch da salvare
#
# mkSnapshot aggiunge da solo: my_sample_weight, le variabili usate nelle
# espressioni dei cut, e tutti gli alias di tipo 'expr'. Qui vanno elencati i
# branch di nanoAOD e gli alias di tipo 'function' (i pesi di fake, mT2,
# zstar_max, ...), che altrimenti non vengono presi.
#
# Un nome che non esiste non e' un errore: il codice generato interseca la
# lista con GetColumnNames() e scarta il resto (mkSnapshot.py:390-397), e
# haddnano zero-riempie la differenza. Per questo i pesi di fake, definiti solo
# per i sample 'Fake*', e i branch di gen, che in DATA non ci sono, si possono
# chiedere sempre.
# ===================================================================

# Pesi.
#
# ATTENZIONE a my_sample_weight, che mkSnapshot aggiunge comunque: per DATA e'
# METFilter_DATA * DataTrig[pd], cioe' l'OR di trigger di analisi E la
# de-overlap fra primary dataset come moltiplicatore 0/1. Non e' un filtro --
# ogni evento dello skim e' nell'albero -- ma pesare per "il peso del sample"
# azzera in silenzio ogni evento preso da un path che non sta nell'OR. Per
# questo METFilter_DATA e' dumpato a parte: DataTrig[pd] = my_sample_weight /
# METFilter_DATA.
_weights = [
    'XSWeight',
    'SFweight',
    'SFweight2l',
    'LepWPCut2l',
    'LepWPCutN',
    'LepWPCut',
    'LepWPSF',
    'PromptGenLepMatchN',
    'METFilter_Common',
    'METFilter_DATA',
    'Top_pTrw',
]

# I pesi di fake, per confrontare le mappe sullo stesso evento:
# fakeW_regions e' il nominale (mappa per-regione, probe guidato),
# fakeW_lep0/lep1/1l sono le varianti sulla scelta della mappa,
# fakeW e' il legacy della AN (definito solo per 2 e 3 leptoni).
# _fake_weights = [
#     'fakeW_regions',
#     'fakeW_lep0',
#     'fakeW_lep1',
#     'fakeW_1l',
#     'fakeW',
#     'fakeW_regionsStatEleUp',
#     'fakeW_regionsStatEleDown',
#     'fakeW_regionsStatMuUp',
#     'fakeW_regionsStatMuDown',
# ]

# Leptoni. SelLep_* e' la collezione selezionata (i primi nLepSel, sopra 10
# GeV) ed e' quella che leggono i reader di fake; Lepton_* e' la collezione
# piena, prima del taglio di nLepSel, ed e' quella che dice se nell'evento
# c'era un lepton piu' duro scartato da lepSel -- cioe' l'oggetto su cui ha
# acceso un path dileptonico. Dalle SelLep_* quella domanda non si fa.
_leptons = [
    'nLepSel',
    'nLepton',
    'SelLep_pt',
    'SelLep_eta',
    'SelLep_phi',
    'SelLep_pdgId',
    'SelLep_mt',
    'SelLep_dphiMET',
    'SelLep_drJet0',
    'SelLep_isTightMuon',
    'SelLep_isTightElectron',
    'SelLep_promptgenmatched',
    'Lepton_pt',
    'Lepton_eta',
    'Lepton_phi',
    'Lepton_pdgId',
    'Lepton_muonIdx',
    'Lepton_pt_ScaleUp',
    'Lepton_pt_ScaleDo',
    'Lepton_pt_ResUp',
    'Lepton_pt_ResDo',
    'Lepton_rochesterSF',
]

# Ogni WP tight, non solo quello di analisi: il fake rate va rimisurato per
# ogni WP a cui verra' applicato, e il WP e' l'unica cosa che offline non si
# puo' cambiare se il flag non e' nell'albero. Sono array di bool e si
# comprimono a ~0.6 B/evento ciascuno, quindi portarli tutti e tredici costa
# meno di un branch float.
_tight_ele = [
    'Lepton_isTightElectron_cutBased_MediumID_tthMVA_Run3',   # eleWP di analisi
    'Lepton_isTightElectron_cutBased_MediumID_tthMVA_HWW',
    'Lepton_isTightElectron_mvaWinter22V2Iso_WP90',
    'Lepton_isTightElectron_mvaWinter22V2Iso_WP90_tthMVA_HWW',
    'Lepton_isTightElectron_mvaWinter22V2Iso_WP90_tthMVA_Run3',
    'Lepton_isTightElectron_wp90iso',
    'Lepton_isTightElectron_testrecipes',
]

_tight_mu = [
    'Lepton_isTightMuon_cut_TightID_pfIsoTight_HWW_tthmva_67',  # muWP di analisi
    'Lepton_isTightMuon_cut_Tight_HWW',
    'Lepton_isTightMuon_cut_TightID_pfIsoLoose_HWW_tthmva_HWW',
    'Lepton_isTightMuon_cut_TightID_pfIsoLoose_HWW_tthmva_67',
    'Lepton_isTightMuon_cut_TightID_POG',
    'Lepton_isTightMuon_cut_TightID_pfIsoLoose_HWW_PNet',
]

# L'OR di trigger di analisi, come lo definisce davvero mkShapesRDF: SFweight2l
# (formulasToAdd_MC_RunIII.py:38-45) fa l'OR di OTTO path, mentre
# TrigMaker_cfg.py ne elenca sette. L'ottavo e'
# HLT_Mu12_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL, il gemello non-DZ della
# gamba Mu12/Ele23, e mancava dallo snapshot dei fake: un evento che accende
# solo quello sta nell'OR di analisi ed era invisibile.
# I path prescalati della Tabella 15 della AN NON sono qui: servono alla misura
# a un lepton, non a questo spazio, che usa l'OR di analisi.
_triggers = [
    'Trigger_sngEl',
    'Trigger_sngMu',
    'Trigger_dblEl',
    'Trigger_dblMu',
    'Trigger_ElMu',
    'HLT_IsoMu24',
    'HLT_Ele30_WPTight_Gsf',
    'HLT_Mu17_TrkIsoVVL_Mu8_TrkIsoVVL_DZ_Mass3p8',
    'HLT_Ele23_Ele12_CaloIdL_TrackIdL_IsoVL',
    'HLT_Mu23_TrkIsoVVL_Ele12_CaloIdL_TrackIdL_IsoVL',
    'HLT_Mu12_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL',
    'HLT_Mu12_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL_DZ',
    'HLT_Mu8_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL_DZ',
]

# Selezione. Tutto branch, niente tagliato.
# `mtw1` / `mtw2` NON sono qui: non sono definiti da nessuna parte in questa
# configurazione (ne' alias ne' branch), le vecchie regioni FR commentate in
# cuts.py li citavano a vuoto. Al loro posto `fr_mt_l0` per il leading e
# `SelLep_mt` per entrambi.
_selection = [
    'PuppiMET_pt',
    'PuppiMET_phi',
    'mll',
    'ptll',
    'dphill',
    'drll',
    'detall',
    'mth',
    'mt_l0',
    'fr_mt_l0',
    'mindphi_MET_jet',
    'ee',
    'mumu',
    'emu',
    'isSS',
    'isEE',
    'isOS',
    'isSF',
    'bVeto',
    'bReq',
    'bVeto_medium',
    'nBJet_loose',
    'nBJet_medium',
]

# Jet. CleanJet_phi e' il branch caro (4.7 B/evento) e c'e' per una ragione
# sola: il dR dell'away jet a un raggio che non sia uno dei tre pre-cotti.
_jets = [
    # Scritto, ma NON leggerlo: nei file variati i friend '_suffix' sostituiscono
    # gli array CleanJet_* e lasciano questo counter al valore nominale, quindi
    # qui dentro e' sbagliato per costruzione. Il numero di jet si deriva da
    # CleanJet_pt.size(), che e' l'unica fonte coerente con gli array che si
    # indicizzano. Vedi aliases.py e miaocheck.log.
    'nCleanJet',
    'CleanJet_pt',
    'CleanJet_eta',
    'CleanJet_phi',
    'CleanJet_jetIdx',
    'nJet',
    'Jet_mass',
    'Jet_jetId',
    'Jet_btagUParTAK4B',
    'njet20',
    'njet30',
    'njet40',
    'nAwayJet20',
    'nAwayJet30',
    'nAwayJet40',
    'ht_jets',
    'jet0_pt',
    'jet0_eta',
    'jet1_pt',
    'jet1_eta',
]

# Variabili VBS di alto livello (alias 'function': vanno chieste a mano)
_vbs = [
    'mjj',
    'detajj',
    'zstar_max',
    'mT2',
    'dr_lj',
    'm_lj',
]

# Pileup e identificazione evento
_event = [
    'PV_npvsGood',
    'PV_npvs',
    'run',
    'luminosityBlock',
    'event',
]

# Gen matching -- la chiusura vera si fa con questi.
# Jet_hadronFlavour separa i due tipi di fake: un lepton da decadimento di b o
# c e' nonprompt ma NON e' un fake da jet leggero, e i due hanno rate diverse e
# pesi relativi diversi nella regione di misura (senza b veto) e in quella di
# applicazione (con il veto). Senza, un disaccordo fra i due si vede solo come
# una chiusura che non chiude.
# MC only: in DATA non esistono, e haddnano zero-riempie la differenza.
_gen = [
    'Lepton_genmatched',
    'Lepton_promptgenmatched',
    'Jet_hadronFlavour',
]

variables_to_dump = (
    _weights
    + _leptons
    + _tight_ele
    + _tight_mu
    + _triggers
    + _selection
    + _jets
    + _vbs
    + _event
    + _gen
)

# -------------------------------------------------------------------
# Alias esclusi dallo snapshot
#
# mkSnapshot aggiunge AUTOMATICAMENTE ogni alias di tipo 'expr', senza modo di
# opporsi dalla lista sopra. Due di questi sono i vettori LHE, ed e' il 74% del
# file nei DNNTraining_v2/v3: 103 autovettori PDF per evento, che in uno studio
# di chiusura dei fake non si guardano mai.
# Nessun altro alias li usa (le nuisance QCDscale e PDF sono commentate); per
# riaverli basta commentare le due righe.
# -------------------------------------------------------------------
for _heavy in ('LHEScaleWeight_vec', 'LHEPdfWeight_vec'):
    aliases.pop(_heavy, None)
