# snapshot.py -- SSWW 2022EE, ntupla di training del classificatore di
# polarizzazione, piu' lo SCAN DEI TAGGER DI B.
#
# E' lo stesso albero del 2024 (branch DNNTraining, SSWW/2024/snapshot.py) con
# una cosa in piu': questo giro deve anche dire quale tagger di b e quale
# working point conviene usare per il veto. Il blocco "B-TAGGER SCAN" in
# aliases.py spiega perche' i discriminanti nudi bastano per i conteggi e NON
# bastano per i pesi; qui sotto si elenca cosa esce.
#
# ===================================================================
#  Come mkSnapshot legge questo file -- quattro comportamenti che contano
# ===================================================================
#
# 1. UNA REGIONE PER RUN, ED E' OBBLIGATORIA. cut_to_dump nomina UNA chiave di
#    cuts.py. Non esiste la forma a lista e non c'e' un loop sulle regioni,
#    quindi una seconda regione vuol dire un secondo run. E' per questo che
#    DNN_dump e' l'unione di tutte le regioni e l'appartenenza viaggia come
#    branch is_<regione>.
#
#    Un cut_to_dump che non e' una chiave di cuts.py NON fallisce qui: il
#    generatore stampa un warning, non emette nessun Filter e scrive comunque
#    `node_<nome>.Snapshot(...)`. Il risultato e' C++ che non compila. Rumoroso,
#    ma a tempo di compilazione, non di configurazione.
#
# 2. SOLO NOMI DI COLONNA, NON ESPRESSIONI. Le voci sono confrontate con
#    df.GetColumnNames(): 'Lepton_pt[0]' non e' una colonna e non comparira'
#    mai. Qualunque cosa derivata deve prima essere un alias.
#
# 3. UNA COLONNA CHE MANCA VIENE SCARTATA IN SILENZIO. Il C++ generato
#    interseca la lista richiesta con quella esistente, quindi un typo, un
#    branch che lo skim ha tolto e un alias limitato ad altri sample danno la
#    stessa cosa: nessun branch, nessun warning, nessun errore. Si verifica
#    rileggendo il primo file prodotto (ricetta in fondo), non dopo il
#    training.
#
#    In questa configurazione mancano DAVVERO, e di proposito: fakeW* e
#    SFweightEleUp/Down, MuUp/Down, che nel 2022EE non sono alias (nuisances.py
#    li usa, aliases.py non li definisce). Sono elencati sotto con la loro nota
#    perche' il giorno che esistono entrano nell'albero senza toccare questo
#    file.
#
# 4. LA LISTA SOTTO E' UN PAVIMENTO, NON UN TETTO. mkSnapshot aggiunge da solo
#    my_sample_weight, i my_sample_weight_<nuis>Up/Down di ogni nuisance di
#    peso, ogni branch che riesce a tokenizzare dai cut di cuts.py, e ogni
#    alias semplice di tipo 'expr'. Gli alias di tipo 'function' NO: quelli
#    vanno chiesti a mano, ed e' il caso di mT2, zstar_max, dr_lj, m_lj, dei
#    dnn_btagsum_* e di tutti i dnn_btagSF*.
#
# ===================================================================
#  L'etichetta sta nel NOME DEL FILE, non nell'albero
# ===================================================================
#
# Niente nell'albero dice da quale sample viene l'evento. Il file di output e'
#     nanoLatino_snapshot____<sample>_<subname>_<i>.root
# e <sample> e' la chiave di samples.py -- VBS_SSWW_WWCM_LL, _TL, _TT, DY,
# top, ... -- quindi l'etichetta di classe si estrae dal path al caricamento.
# Da cui: NON fare `mkSnapshot.py --haddBatch` mescolando sample per il
# training, e ricordare che la somma di LL+TL+TT non e' il sample inclusivo
# (manca l'interferenza fra stati di polarizzazione).

# -------------------------------------------------------------------
# Regione e output
# -------------------------------------------------------------------

# deve essere una chiave di cuts.py -- vedi DNN_dump la', in fondo
cut_to_dump = 'DNN_dump'

# Cartella nuova, come insegna il resto: haddnano zero-riempie un branch che un
# file non ha, quindi scrivere dentro una produzione vecchia non fa fallire il
# merge, mescola in silenzio due set di branch diversi.
folder_where_to_save_trees = '/eos/user/a/abulla/latinoRDF/plotsConfigurationsRDF/SSWW/2022EE/rootFile/snapshot/DNNTraining_22EE_v1/'

# -------------------------------------------------------------------
# Peso dell'evento e i suoi fattori
#
# my_sample_weight e' aggiunto da solo ed e' il prodotto di tutto:
# lumi * XSWeight * METFilter * PromptGenLepMatchN * SFweight. INFERNO non puo'
# usare solo il prodotto: la sua loss valuta la resa sotto una nuisance
# spostata, cioe' ripesa ogni evento per
#     w' = my_sample_weight / f_nominale * f_spostato
# e quella divisione e' impossibile se i fattori sono gia' collassati. Quindi
# ogni fattore che una nuisance puo' muovere si dumpa per conto suo.
# -------------------------------------------------------------------
_weights = [
    'my_sample_weight',      # ridondante -- aggiunto comunque; elencato per vederlo
    'dnn_w_xs',
    'dnn_w_sf',
    'dnn_w_lepsf',
    'dnn_w_lepcut',
    'dnn_w_glob',
    'dnn_w_match',
    'METFilter_Common',
    'METFilter_DATA',
    'puWeight',
    # b tagging al WP DI ANALISI (DeepFlavB loose), nominale e i quattro shift
    # di shifts_needed. Lo scan degli altri otto (tagger, WP) e' piu' sotto e
    # porta solo il nominale.
    'btagSFbc',
    'btagSFbc_up_correlated',
    'btagSFbc_down_correlated',
    'btagSFbc_up_uncorrelated',
    'btagSFbc_down_uncorrelated',
    'btagSFlight',
    'btagSFlight_up_correlated',
    'btagSFlight_down_correlated',
    'btagSFlight_up_uncorrelated',
    'btagSFlight_down_uncorrelated',
    # Efficienza dei leptoni. NON esistono come alias in questa
    # configurazione: nuisances.py li costruisce per conto suo. Restano
    # elencati perche' sono rapporti (il peso spostato e'
    # my_sample_weight * SFweightEleUp, senza niente da dividere) e il giorno
    # che diventano alias entrano senza toccare questo file.
    'SFweightEleUp',
    'SFweightEleDown',
    'SFweightMuUp',
    'SFweightMuDown',
    # SF di trigger, nominale + up/down per molteplicita'. Serve perche' il
    # fattore di trigger e' sepolto dentro dnn_w_glob (= SFweightNl, un
    # prodotto collassato) e non si puo' dividere via.
    # Attenzione agli zeri: ~22% degli eventi ha TriggerSFWeight_2l == 0 e
    # ~71% ha TriggerSFWeight_3l == 0, e quelli hanno peso nominale zero.
    # Il rapporto va protetto offline esattamente come fa nuisances.py.
    'TriggerSFWeight_2l', 'TriggerSFWeight_2l_u', 'TriggerSFWeight_2l_d',
    'TriggerSFWeight_3l', 'TriggerSFWeight_3l_u', 'TriggerSFWeight_3l_d',
    'TriggerSFWeight_4l', 'TriggerSFWeight_4l_u', 'TriggerSFWeight_4l_d',
    # Stima del nonprompt: solo per il sample Fake. Nel 2022EE questi alias
    # non ci sono ancora (il fake rate e' misurato nel 2024), quindi oggi
    # vengono scartati in silenzio -- vedi comportamento 3.
    'fakeW',
    'fakeWEleUp',
    'fakeWEleDown',
    'fakeWMuUp',
    'fakeWMuDown',
    'fakeWStatEleUp',
    'fakeWStatEleDown',
    'fakeWStatMuUp',
    'fakeWStatMuDown',
]

# Pesi teorici. Vettori, non scalari: si dumpano interi perche' la convenzione
# dell'inviluppo (9 punti vs 7, Hessian vs replica) e' esattamente il tipo di
# cosa che si rivede dopo che i job sono girati.
# I corrispondenti alias *_vec sono deliberatamente FUORI: sono gli stessi
# numeri in RVec<double>, che serve alla macchina delle shape e a niente
# offline, e misurati erano il 21% dell'output.
_theory = [
    'LHEScaleWeight',
    'LHEPdfWeight',
    'PSWeight',             # ISR/FSR, 4 voci
    'LHEReweightingWeight',
    'Top_pTrw',
]

# -------------------------------------------------------------------
# Gli input del DNN
# -------------------------------------------------------------------
_dnn_leptons = [
    'dnn_l1_pt', 'dnn_l1_eta', 'dnn_l1_phi', 'dnn_l1_pdgId',
    'dnn_l2_pt', 'dnn_l2_eta', 'dnn_l2_phi', 'dnn_l2_pdgId',
    # i rami 3l e 4l di DNN_dump; sentinella quando l'evento ha meno leptoni,
    # che e' il segnale per il loader di mascherare la colonna invece di
    # leggere -1 come una misura
    'dnn_l3_pt', 'dnn_l3_eta', 'dnn_l3_phi', 'dnn_l3_pdgId',
    'dnn_l4_pt', 'dnn_l4_eta', 'dnn_l4_phi', 'dnn_l4_pdgId',
    'dnn_lep_charge',
    'nLepSel',
    'ee', 'mumu', 'emu',
    'eee', 'eem', 'mme', 'mmm',
    'eeee', 'eemm', 'mmmm',
]

# Appartenenza alle regioni, un booleano per regione di cuts.py, generato dal
# dict dei cut in fondo ad aliases.py -- non ricopiato, quindi non possono
# divergere. Sono alias 'expr' e verrebbero aggiunti comunque; elencati perche'
# sono il motivo per cui DNN_dump e' un'unione e non una regione di segnale.
# Gli _SF / _DF arrivano dalle 'categories' delle regioni a 2 leptoni, che nel
# 2022EE sono COMMENTATE in cuts.py: oggi quei flag non esistono e vengono
# scartati in silenzio. Se le riattivi la', compaiono qui senza altro lavoro.
_regions = [
    'is_WW_SR', 'is_WW_SR_SF', 'is_WW_SR_DF',
    'is_nonprompt_CR', 'is_nonprompt_CR_SF', 'is_nonprompt_CR_DF',
    'is_WW_VR_bveto', 'is_WW_VR_bveto_SF', 'is_WW_VR_bveto_DF',
    'is_WW_VR_btag', 'is_WW_VR_btag_SF', 'is_WW_VR_btag_DF',
    'is_WZ_SR',
    'is_WZb_CR',
    'is_WZ_VR_bveto',
    'is_WZ_VR_btag',
    'is_ZZ_VR',
]

# I sistemi a 3 e 4 leptoni: WZ e' sia fondo alla regione di segnale a 2
# leptoni sia, via WZ_SR e WZb_CR, la regione di controllo che lo vincola.
_dnn_3l4l = [
    'mll_Z', 'mlll', 'pt_W', 'pt_Z1', 'pt_Z2', 'proxyW_W', 'idx_W', 'WZ_flav',
    'mll_Z1', 'mll_Z2', 'mllll', 'pt_4l_1', 'pt_4l_2', 'ZZ_flav',
]

# La coppia -- dphill e detall sono le maniglie classiche per LL
_dnn_pair = [
    'mll',
    'dnn_ptll',
    'dnn_dphill',
    'dnn_detall',
    'dnn_drll',
    'dnn_etall',
    'dnn_ptAsymll',
    # cos(theta*) di ciascuna W contro la propria direzione di volo NON c'e':
    # due neutrini lasciano due gradi di liberta' irrisolti anche dopo MET e i
    # due m(l nu) = m_W, quindi e' una prescrizione, e la prescrizione si fa
    # offline. Questi due sono un numero per la coppia, non per leptone: nel
    # sistema di quiete della coppia i due momenti sono esattamente opposti.
    'dnn_cosThetaCS',
    'dnn_cosThetaHel',
]

# MET e il sistema WW trasverso
_dnn_met = [
    'PuppiMET_pt',
    'PuppiMET_phi',
    'dnn_met_px',
    'dnn_met_py',
    'dnn_dphi_llMET',
    'dnn_dphi_METl1',
    'dnn_dphi_METl2',
    'dnn_mTww',
    'dnn_mTo',          # massa trasversa proiettata, Tabella 2 di ATLAS
    'dnn_vsum_px',
    'dnn_vsum_py',
    'dnn_mindphi_METjet',
    'proxyW_l1',       # mT(l1, MET)
    'proxyW_l2',       # mT(l2, MET)
    'mT2',             # alias 'function' -- NON auto-aggiunto, va elencato
]

# Il dijet VBS
_dnn_jets = [
    'mjj',
    'detajj',           # gap in pseudorapidita': quello su cui tagliano le regioni
    'dnn_dyjj',         # gap in rapidita': quello che usa il DNN di ATLAS
    'dnn_dphijj',
    'dnn_dphi_j1l1',
    'dnn_dphi_j2l1',
    'dnn_drjj',
    'dnn_ptjj',
    'dnn_etaProdjj',
    'dnn_j1_pt', 'dnn_j1_eta', 'dnn_j1_phi', 'dnn_j1_mass',
    'dnn_j2_pt', 'dnn_j2_eta', 'dnn_j2_phi', 'dnn_j2_mass',
    'dnn_j3_pt', 'dnn_j3_eta', 'dnn_j3_phi', 'dnn_j3_mass',
]

# Zeppenfeld / centralita' / bilanciamento
_dnn_vbs = [
    'zstar_max',       # alias 'function' -- NON auto-aggiunto
    'dnn_zepp_l1',
    'dnn_zepp_l2',
    'dnn_zepp_ll',
    'dnn_zepp_j3',
    'dnn_Rpt',
]

# Attivita' adronica
_dnn_activity = [
    'dnn_njet20',
    'dnn_njet30',
    'dnn_njet50',
    'dnn_ht_jets',
    # al WP di analisi, cosi' la colonna vuol dire la stessa cosa del 2024
    'dnn_nbjet',
    'dnn_maxbtag',
    'bVeto',
    'bReq',
]

# -------------------------------------------------------------------
# LO SCAN DEI TAGGER
#
# Le liste NON sono ricopiate: si leggono da aliases.py, cosi' aggiungere un
# WP o un tagger la' lo porta qui da solo e non puo' esistere un alias senza
# il suo branch. Lo stesso trucco del 2024/snapshot.py dei fake.
#
# Cosa esce, per i tre tagger (DeepFlavB, RobustParTAK4B, PNetB):
#   Jet_btag<algo>                         l'array nudo del discriminante
#   dnn_btag_{j1,j2,max}_<algo>            i due jet taggatori e il massimo
#                                          fra i jet centrali
#   dnn_nbjet_<algo>_<WP>                  il conteggio ai tre WP
#   dnn_bveto_<algo>_<WP>                  il veto come booleano
#   dnn_btagSF{bc,light}_<algo>_<WP>       il peso di metodo 1a, SOLO nominale
#
# I primi quattro sono ricostruibili offline dagli array; il quinto no, e' il
# motivo per cui le mappe di efficienza sono state misurate per ogni WP prima
# di questo snapshot. Il blocco "B-TAGGER SCAN" in aliases.py ha il perche'
# per esteso.
# -------------------------------------------------------------------
def _from_aliases(_name):
    """Il letterale assegnato a `_name` in aliases.py, senza eseguirlo.

    Il cwd e' la directory di configurazione: e' da la' che load_config_files
    legge configuration.py e tutti gli altri.
    """
    import ast
    for _node in ast.parse(open('aliases.py').read()).body:
        if (isinstance(_node, ast.Assign)
                and any(getattr(t, 'id', None) == _name for t in _node.targets)):
            return ast.literal_eval(_node.value)
    raise RuntimeError('%s non trovato in aliases.py' % _name)

_btag_algos = _from_aliases('dnn_btag_algos')
_btag_wps   = _from_aliases('dnn_btag_wps')

_dnn_btagscan = []
for _algo in _btag_algos:
    _dnn_btagscan.append('Jet_btag%s' % _algo)
    _dnn_btagscan += ['dnn_btag_%s_%s' % (_n, _algo) for _n in ('j1', 'j2', 'max')]
    for _wp in _btag_wps:
        _dnn_btagscan += ['dnn_nbjet_%s_%s' % (_algo, _wp),
                          'dnn_bveto_%s_%s' % (_algo, _wp),
                          'dnn_btagSFbc_%s_%s' % (_algo, _wp),
                          'dnn_btagSFlight_%s_%s' % (_algo, _wp)]

# Geometria lepton-jet -- le maniglie del nonprompt
_dnn_lepjet = [
    'dnn_drl1j_min',
    'dnn_drl2j_min',
    'dnn_drlj_min',
    'dr_lj',           # alias 'function'
    'm_lj',            # idem
    'm_l1j1', 'm_l1j2', 'm_l2j1', 'm_l2j2',
    'dr_l1j1', 'dr_l1j2', 'dr_l2j1', 'dr_l2j2',
]

# -------------------------------------------------------------------
# Collezioni intere
#
# Tenute per poter disfare offline qualunque definizione congelata sopra: un
# altro accoppiamento dei jet taggatori (mjj massimo invece che pT massimo),
# un'altra soglia di pT sui leptoni, un input jet-per-jet a una rete a grafo
# invece della riga piatta.
#
# E' la parte che costa disco. Se i file vengono troppo grandi, e' questo il
# blocco da tagliare per primo.
# Jet_btag<algo> NON e' qui: sta nello scan sopra, tutti e tre.
# -------------------------------------------------------------------
_collections = [
    'nCleanJet',
    'CleanJet_pt',
    'CleanJet_eta',
    'CleanJet_phi',
    'CleanJet_jetIdx',
    'Jet_mass',
    'Jet_qgl',
    'Jet_jetId',
    'Lepton_pt',
    'Lepton_eta',
    'Lepton_phi',
    'Lepton_pdgId',
    'SelLep_pt',
    'SelLep_eta',
    'SelLep_phi',
    'SelLep_pdgId',
]

# -------------------------------------------------------------------
# Verita' di gen -- stage 3 e la chiusura degli stage 0 e 1
#
# Gli stage 0 e 1 non ne hanno bisogno: l'etichetta LL/TL/TT e' il sample,
# cioe' il nome del file. Lo stage 3 ricostruisce il decadimento W -> l nu e
# vuole le W e i leptoni generati.
#
# Jet_hadronFlavour serve anche allo scan dei tagger: senza, l'efficienza per
# sapore sull'MC di segnale non si misura, e il confronto fra tagger sarebbe
# solo sulla reiezione del top e non sul costo in segnale.
#
# NON VERIFICATO: che lo skim latino tenga LHEPart_*. Vale il comportamento 3
# -- se non ci sono, i branch semplicemente non ci sono, e lo stage 3 resta
# senza verita'. Si controlla con la ricetta in fondo, prima di sottomettere.
# -------------------------------------------------------------------
_gen = [
    'nLHEPart',
    'LHEPart_pt',
    'LHEPart_eta',
    'LHEPart_phi',
    'LHEPart_mass',
    'LHEPart_pdgId',
    'LHEPart_status',
    'Lepton_genmatched',
    'Lepton_promptgenmatched',
    'Jet_hadronFlavour',
    'Gen_ZGstar_mass',
]

# -------------------------------------------------------------------
# Identita' dell'evento e pileup
#
# run / luminosityBlock / event sono l'unico modo di deduplicare dopo una
# risottomissione. ATTENZIONE: la tripletta NON e' unica in questi sample
# (misurato nel 2024: 500 triplette distinte su 1500 righe), quindi la chiave
# vera e' (path del file, dnn_entry).
# -------------------------------------------------------------------
_event = [
    'dnn_entry',
    'run',
    'luminosityBlock',
    'event',
    'PV_npvsGood',
    'PV_npvs',
    'Pileup_nTrueInt',
    'Trigger_sngEl', 'Trigger_sngMu', 'Trigger_dblEl', 'Trigger_dblMu', 'Trigger_ElMu',
]

variables_to_dump = (
    _weights
    + _theory
    + _dnn_leptons
    + _regions
    + _dnn_3l4l
    + _dnn_pair
    + _dnn_met
    + _dnn_jets
    + _dnn_vbs
    + _dnn_activity
    + _dnn_btagscan
    + _dnn_lepjet
    + _collections
    + _gen
    + _event
)

# -------------------------------------------------------------------
# Verificare l'albero prima di fidarsene
#
# Siccome una colonna che manca viene scartata in silenzio, l'output del primo
# job va riletto e confrontato con la lista qui sopra. Su lxplus:
#
#   python3 - <<'EOF'
#   import ROOT
#   ns = {'cuts': {}, 'samples': {}, 'aliases': {}}
#   exec(open('snapshot.py').read(), ns)
#   want = set(ns['variables_to_dump'])
#   f = ROOT.TFile.Open('<un file di output>.root')
#   have = {b.GetName() for b in f.Get('Events').GetListOfBranches()}
#   print('MANCANTI:', sorted(want - have))
#   print('IN PIU\' :', sorted(have - want))
#   EOF
#
# MANCANTI e' la lista su cui agire. Qualche voce e' legittima: gen e teoria
# non esistono per DATA, fakeW* e SFweight{Ele,Mu}* non esistono in questa
# configurazione (vedi sopra), btagSF*/dnn_w_* esistono solo per MC, e i flag
# is_*_SF / is_*_DF solo se le categories di cuts.py sono attive. Tutto il
# resto e' un typo o un branch che lo skim ha tolto.
#
# I diciotto dnn_btagSF* invece NON sono fra le assenze legittime per l'MC: se
# uno manca, l'alias non e' stato creato, e la causa piu' probabile e' il
# json di BTV del 2022EE che non ha quel working point (vedi la nota in
# aliases.py). In quel caso il job muore all'avvio con il messaggio di
# correctionlib, quindi lo si vede subito.
#
# Per controllare un branch sull'input prima di sottomettere:
#   t = ROOT.TFile.Open(path).Get('Events')
#   print(bool(t.GetBranch('Jet_btagRobustParTAK4B')))
#
# -------------------------------------------------------------------
# Punti aperti
#
# - Le nuisance di shape (JES, JER, scala di MET, scala/risoluzione dei
#   leptoni) sono del tipo 'suffix' e si producono come ALBERI SEPARATI, non
#   come branch in piu'. Prima di dumparle, tagliare la lista in nuisances.py
#   a quello che serve davvero: ogni nuisance attiva e' due copie complete di
#   variables_to_dump per job.
#
# - Le nuisance di peso non chiedono niente di tutto questo: sono gia' nei
#   branch di _weights, che e' il motivo per cui i fattori si dumpano separati.
#
# - La normalizzazione a lumi sta dentro my_sample_weight (mkSnapshot
#   moltiplica il peso MC per lumi, qui 26.7/fb). Allenare mescolando anni
#   mescola quindi normalizzazioni: giusto per una loss che conosce la resa
#   come INFERNO, sbagliato per una cross-entropy ripesata, che vuole le
#   classi bilanciate.
#
# - DNN_dump e' l'unione delle regioni di cuts.py COME STANNO OGGI. Se la' si
#   aggiunge una regione che esce da questa unione -- segno opposto, mjj piu'
#   basso, un leptone solo -- il flag viene generato e sara' falso per ogni
#   evento del file. E' l'unico modo in cui questo disegno sbaglia in
#   silenzio: allargare DNN_dump nello stesso momento.
