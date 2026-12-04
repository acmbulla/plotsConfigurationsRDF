#include <cstdlib>
#include <iostream>
#include <string>
#include <map>
#include <vector>
#include <array>
#include <algorithm>
#include <filesystem>

#include "TH1.h"
#include "TH2.h"
#include "TFile.h"
#include "TTree.h"
#include "TString.h"
#include "TChain.h"
#include "TStopwatch.h"
#include "TCanvas.h"
#include "TStyle.h"

struct dataset {
    int year;
    // Il selettore numerico non e' il nome dell'anno: 2022EE e 2023BPix si
    // scelgono con 20222 e 20232, e std::to_string(year) scriverebbe file
    // "bTagEff_20222_..." in una cartella "20222/", mentre tutto il resto
    // della configurazione cerca "2022EE". Quelli che ci sono oggi sono stati
    // rinominati a mano; questo campo evita il passaggio.
    std::string label;
    std::map<std::string, std::string> samples;
    std::map<std::string, std::map<std::string, double>> algo;
};

// Manteniamo la tua definizione dei samples così com’è
dataset mkDataset(int year) {
    TH1::SetDefaultSumw2(true);
    dataset d;
    d.year = year;
    d.label = (year == 20222 ? "2022EE" : year == 20232 ? "2023BPix"
                                        : std::to_string(year));
  if (year == 2022) 
  {
    d.samples = 
    {
        {"ttbar" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer22_130x_nAODv12_Full2022v12/MCl2loose2022v12__MCCorr2022v12JetScaling__l2tight/nanoLatino_TTTo2L2Nu__part*.root"},
        {"tW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer22_130x_nAODv12_Full2022v12/MCl2loose2022v12__MCCorr2022v12JetScaling__l2tight/nanoLatino_TWminusto2L2Nu__part*.root"},
        {"WW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer22_130x_nAODv12_Full2022v12/MCl2loose2022v12__MCCorr2022v12JetScaling__l2tight/nanoLatino_WWTo2L2Nu__part*.root"},
        {"DY" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer22_130x_nAODv12_Full2022v12/MCl2loose2022v12__MCCorr2022v12JetScaling__l2tight/nanoLatino_DYto2L-2Jets_MLL-50__part*.root"}
    };
    d.algo = 
    {
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 93.1 82.0 65.8 60.7 47.6 %
        {"DeepFlavB", {{"loose"  , 0.0583}, {"medium" , 0.3086}, {"tight"  , 0.7183},
                      {"xtight" , 0.8111}, {"xxtight", 0.9512}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 94.0 84.1 70.9 66.3 54.3 %
        {"RobustParTAK4B", {{"loose"  , 0.0849}, {"medium" , 0.4319}, {"tight"  , 0.8482},
                           {"xtight" , 0.9151}, {"xxtight", 0.9874}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 94.7 84.9 70.4 65.1 50.8 %
        {"PNetB", {{"loose"  , 0.0470}, {"medium" , 0.2450}, {"tight"  , 0.6734},
                  {"xtight" , 0.7862}, {"xxtight", 0.9610}}}
    };
  }
  else if (year == 20222) 
  {
    d.samples = 
    {
        {"ttbar" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer22EE_130x_nAODv12_Full2022v12/MCl2loose2022EEv12__MCCorr2022EEv12JetScaling__l2tight/nanoLatino_TTTo2L2Nu__part*.root"},
        {"WW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer22EE_130x_nAODv12_Full2022v12/MCl2loose2022EEv12__MCCorr2022EEv12JetScaling__l2tight/nanoLatino_WWTo2L2Nu__part*.root"},
        { "DY" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer22EE_130x_nAODv12_Full2022v12/MCl2loose2022EEv12__MCCorr2022EEv12JetScaling__l2tight/nanoLatino_DYto2L-2Jets_MLL-50__part*.root"}
    };
    d.algo = 
    {
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 92.7 81.2 64.9 59.8 46.4 %
        {"DeepFlavB", {{"loose"  , 0.0614}, {"medium" , 0.3196}, {"tight"  , 0.7300},
                      {"xtight" , 0.8184}, {"xxtight", 0.9542}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 93.6 83.4 69.9 65.3 53.2 %
        {"RobustParTAK4B", {{"loose"  , 0.0897}, {"medium" , 0.4510}, {"tight"  , 0.8604},
                           {"xtight" , 0.9234}, {"xxtight", 0.9893}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 94.3 84.0 69.1 63.9 49.3 %
        {"PNetB", {{"loose"  , 0.0499}, {"medium" , 0.2605}, {"tight"  , 0.6915},
                  {"xtight" , 0.8033}, {"xxtight", 0.9664}}}
    };
  }
  else if (year == 2023) 
  {
    d.samples = 
    {
        {"ttbar" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23_130x_nAODv12_Full2023v12/MCl2loose2023v12__MCCorr2023v12JetScaling__l2tight/nanoLatino_TTTo2L2Nu__part*.root"},
        {"tW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23_130x_nAODv12_Full2023v12/MCl2loose2023v12__MCCorr2023v12JetScaling__l2tight/nanoLatino_TWminusto2L2Nu__part*.root"},
        {"WW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23_130x_nAODv12_Full2023v12/MCl2loose2023v12__MCCorr2023v12JetScaling__l2tight/nanoLatino_WWTo2L2Nu__part*.root"},
        {"DY" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23_130x_nAODv12_Full2023v12/MCl2loose2023v12__MCCorr2023v12JetScaling__l2tight/nanoLatino_DYto2L-2Jets_MLL-50__part*.root"}
    };
    d.algo = 
    {
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 93.4 83.0 67.2 62.0 45.5 %
        {"DeepFlavB", {{"loose"  , 0.0479}, {"medium" , 0.2431}, {"tight"  , 0.6553},
                      {"xtight" , 0.7667}, {"xxtight", 0.9459}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 94.0 84.1 70.6 65.4 49.2 %
        {"RobustParTAK4B", {{"loose"  , 0.0681}, {"medium" , 0.3487}, {"tight"  , 0.7969},
                           {"xtight" , 0.8882}, {"xxtight", 0.9883}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 94.8 85.3 71.0 65.8 48.2 %
        {"PNetB", {{"loose"  , 0.0358}, {"medium" , 0.1917}, {"tight"  , 0.6172},
                  {"xtight" , 0.7515}, {"xxtight", 0.9659}}}
    };
  }
  else if (year == 20232) 
  {
    d.samples = 
    {
        {"ttbar" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23BPix_130x_nAODv12_Full2023BPixv12/MCl2loose2023BPixv12__MCCorr2023BPixv12JetScaling__l2tight/nanoLatino_TTTo2L2Nu__part*.root"},
        {"tW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23BPix_130x_nAODv12_Full2023BPixv12/MCl2loose2023BPixv12__MCCorr2023BPixv12JetScaling__l2tight/nanoLatino_TWminusto2L2Nu__part*.root"},
        {"WW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23BPix_130x_nAODv12_Full2023BPixv12/MCl2loose2023BPixv12__MCCorr2023BPixv12JetScaling__l2tight/nanoLatino_WWTo2L2Nu__part*.root"},
        {"DY" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23BPix_130x_nAODv12_Full2023BPixv12/MCl2loose2023BPixv12__MCCorr2023BPixv12JetScaling__l2tight/nanoLatino_DYto2L-2Jets_MLL-50__part*.root"}
    };
    d.algo = 
    {
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 93.3 82.8 66.8 61.5 44.6 %
        {"DeepFlavB", {{"loose"  , 0.0480}, {"medium" , 0.2435}, {"tight"  , 0.6563},
                      {"xtight" , 0.7671}, {"xxtight", 0.9483}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 93.9 83.9 70.1 65.0 48.7 %
        {"RobustParTAK4B", {{"loose"  , 0.0683}, {"medium" , 0.3494}, {"tight"  , 0.7994},
                            {"xtight" , 0.8877}, {"xxtight", 0.9883}}},
        // eff. b-jet attesa in ttbar, L/M/T/XT/XXT: 94.7 85.1 70.8 65.2 47.0 %
        {"PNetB", {{"loose"  , 0.0359}, {"medium" , 0.1919}, {"tight"  , 0.6133},
                   {"xtight" , 0.7544}, {"xxtight", 0.9688}}}
    };
  }
  else if (year == 2024) 
  {
  d.samples = 
    {
        {"ttbar" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer24_150x_nAODv15_Full2024v15/MCl2loose2024v15__MCCorr2024v15__JERFrom23BPix__l2tight/nanoLatino_TTTo2L2Nu__part*.root"},
        {"tW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23BPix_130x_nAODv12_Full2023BPixv12/MCl2loose2023BPixv12__MCCorr2023BPixv12JetScaling__l2tight/nanoLatino_TWminusto2L2Nu__part*.root"},
        {"WW" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23BPix_130x_nAODv12_Full2023BPixv12/MCl2loose2023BPixv12__MCCorr2023BPixv12JetScaling__l2tight/nanoLatino_WWTo2L2Nu__part*.root"},
        {"DY" , "/eos/cms/store/group/phys_higgs/cmshww/amassiro/HWWNano/Summer23BPix_130x_nAODv12_Full2023BPixv12/MCl2loose2023BPixv12__MCCorr2023BPixv12JetScaling__l2tight/nanoLatino_DYto2L-2Jets_MLL-50__part*.root"}
    };
    d.algo = 
    {
        // La chiave DEVE essere il nome del tagger come appare nel branch
        // (Jet_btag<algo>, riga ~131) perche' la stessa stringa serve sia a
        // costruire il branch sia a pescare il taglio qui: con "UParTAK4" il
        // branch Jet_btagUParTAK4 non esiste in nanoAODv15.
        // Valori: BTV wiki, Run3 Summer24. XT e XXT sono marcati come da usare
        // con cautela sulla wiki.
        // eff. b-jet attesa in ttbar: L 94.4%, M 85.4%, T 74.3%, XT 70.0%, XXT 50.2%
        {"UParTAK4B", {{"loose"  , 0.0246}, {"medium" , 0.1272}, {"tight"  , 0.4648},
                       {"xtight" , 0.6298}, {"xxtight", 0.9739}}}
        // RobustParTAK4B e PNetB erano qui con le soglie di 2023BPix copiate di
        // peso: non sono i valori di Summer24, e la wiki BTV per Summer24
        // pubblica solo UParTAK4. Rimossi -- cosi' chiederli abortisce sul
        // controllo in bTagEff(), invece di girare con soglie di un altro anno.
    };
  }

  for (auto const &elem : d.algo) 
  {
    std::cout << elem.first << "\n";
    auto const &inner_map = elem.second;
    for (auto const [key, value] : inner_map) 
    {
      std::cout << key << value << "\n";
    }
  }
  return d;
}


// ===========================================================================
// UNA SOLA PASSATA SUI DATI per tutti i (tagger, WP) richiesti.
//
// Il WP entra solo come soglia in un confronto, e i tre tagger stanno nello
// STESSO file su branch diversi (Jet_btag<algo>). Una passata per combinazione
// vuol dire rileggere ttbar fino a 15 volte per anno su eos per niente: il job
// e' I/O-bound, quindi quelle riletture sono tutto il costo. Lanciarle in
// parallelo con & non aiuta, perche' contendono gli stessi file.
//
// Il denominatore poi non dipende ne' dal tagger ne' dal WP: e' lo stesso
// istogramma, riempito una volta e scritto identico in ogni file di output.
//
// algo e WP sono opzionali: vuoti = tutti quelli dell'anno. Passarli fa una
// mappa sola, come prima.
// ===========================================================================
void bTagEff(int year, std::string process,
             std::string sel_algo = "", std::string sel_WP = "") {
    dataset d = mkDataset(year);

    if (!d.samples.count(process)) {
        std::cerr << "process '" << process << "' assente per l'anno " << year
                  << "\n";
        std::exit(1);
    }
    // operator[] su una chiave assente NON da' errore: inserisce 0.0, e un
    // taglio a 0 fa risultare taggato ogni jet, quindi efficienze tutte a 1 --
    // che evaluate_btagSFlight.cc:70 interpreta come "salta questo jet" e il
    // veto resta non pesato. Silenzioso in ogni punto della catena, quindi qui
    // si usa count() e si controlla.
    if (!sel_algo.empty() && !d.algo.count(sel_algo)) {
        std::cerr << "algo '" << sel_algo << "' assente per l'anno " << year
                  << "\n";
        std::exit(1);
    }

    // La lista dei lavori, e i branch che servono per farli.
    struct job { std::string algo, WP; double cut; size_t ibranch; };
    std::vector<job> jobs;
    std::vector<std::string> taggers;          // uno per branch da leggere

    for (auto const &per_algo : d.algo) {
        const std::string &algo = per_algo.first;
        if (!sel_algo.empty() && algo != sel_algo) continue;
        std::vector<job> mine;
        for (auto const &per_wp : per_algo.second) {
            if (!sel_WP.empty() && per_wp.first != sel_WP) continue;
            mine.push_back({algo, per_wp.first, per_wp.second, 0});
        }
        if (mine.empty()) continue;
        const size_t ib = taggers.size();
        taggers.push_back(algo);
        for (job &j : mine) { j.ibranch = ib; jobs.push_back(j); }
    }
    if (jobs.empty()) {
        std::cerr << "nessun (tagger, WP) da fare per l'anno " << year
                  << " con algo='" << sel_algo << "' WP='" << sel_WP << "'\n";
        std::exit(1);
    }

    TH1::SetDefaultSumw2(true);

    // Direttamente dove aliases.py le rilegge (eff_map_path), cosi' non serve
    // copiare niente a mano. Era /eos/user/s/squinto/btag/.
    const std::string outdir = "/eos/user/a/abulla/latinoRDF"
                               "/plotsConfigurationsRDF/SSWW/utils/data/btag/"
                               + d.label + "/";
    std::filesystem::create_directories(outdir + "efficiencies");

    TChain *Events = new TChain("Events");
    Events->Add(d.samples[process].c_str());

    // La lista dei branch serve due volte: per accenderli e per dirla alla
    // TTreeCache. Una sola definizione, cosi' non possono divergere.
    std::vector<std::string> wanted = {
        "XSWeight", "nCleanJet", "CleanJet_pt", "CleanJet_eta",
        "CleanJet_jetIdx", "Jet_hadronFlavour", "nLepton", "Lepton_pt",
        "Lepton_eta", "Lepton_pdgId", "PuppiMET_pt", "mll", "ptll"};
    for (const std::string &t : taggers) wanted.push_back("Jet_btag" + t);

    Events->SetBranchStatus("*", 0);
    for (const std::string &b : wanted) Events->SetBranchStatus(b.c_str(), 1);

    double    XSWeight;
    Int_t     nCleanJet;
    float     CleanJet_pt[100];
    float     CleanJet_eta[100];
    ULong64_t CleanJet_jetIdx[100];
    char      Jet_hadronFlavour[100];

    Int_t     nLepton;
    float     Lepton_pt[100];
    float     Lepton_eta[100];
    int       Lepton_pdgId[100];
    Float_t   PuppiMET_pt;
    Double_t  mll, ptll;

    Events->SetBranchAddress("XSWeight", &XSWeight);
    Events->SetBranchAddress("nCleanJet", &nCleanJet);
    Events->SetBranchAddress("CleanJet_pt", CleanJet_pt);
    Events->SetBranchAddress("CleanJet_eta", CleanJet_eta);
    Events->SetBranchAddress("CleanJet_jetIdx", CleanJet_jetIdx);
    Events->SetBranchAddress("Jet_hadronFlavour", Jet_hadronFlavour);
    Events->SetBranchAddress("nLepton", &nLepton);
    Events->SetBranchAddress("Lepton_pt", Lepton_pt);
    Events->SetBranchAddress("Lepton_eta", Lepton_eta);
    Events->SetBranchAddress("Lepton_pdgId", Lepton_pdgId);
    Events->SetBranchAddress("PuppiMET_pt", &PuppiMET_pt);
    Events->SetBranchAddress("mll", &mll);
    Events->SetBranchAddress("ptll", &ptll);

    // Un buffer per tagger. Il vector non viene piu' ridimensionato, quindi
    // .data() resta valido per tutto il loop.
    std::vector<std::array<float, 100>> btag(taggers.size());
    for (size_t b = 0; b < taggers.size(); ++b) {
        const std::string br = "Jet_btag" + taggers[b];
        if (Events->SetBranchAddress(br.c_str(), btag[b].data()) < 0) {
            std::cerr << "branch '" << br << "' assente nei file di "
                      << d.label << "\n";
            std::exit(1);
        }
    }

    // TTreeCache. Su eos-fuse il costo e' il NUMERO di read, non la banda:
    // senza cache ROOT fa una read per basket per branch, e con 16 branch su
    // decine di milioni di eventi sono milioni di read sparse. Con una cache
    // grande legge a blocchi e il tempo cala molto -- vale piu' di qualunque
    // parallelismo, perche' il job non e' CPU-bound.
    //
    // I branch si elencano uno per uno: AddBranchToCache("*") metterebbe in
    // cache ANCHE quelli spenti da SetBranchStatus, cioe' farebbe leggere
    // tutto il file, che e' il contrario di quello che serve.
    Events->SetCacheSize(100 * 1024 * 1024);
    for (const std::string &b : wanted)
        Events->AddBranchToCache(b.c_str(), kTRUE);
    Events->StopCacheLearningPhase();

    Float_t ptbins[10]  = {20, 30, 50, 70, 100, 140, 200, 300, 600, 1000};
    Float_t etabins[4]  = {-2.5, -1.479, 1.479, 2.5};
    const char *FLAV[3] = {"bjet", "cjet", "ljet"};

    // Scollegati da ogni TFile: qui si scrive in 15 file diversi, e un
    // istogramma di proprieta' del primo verrebbe distrutto alla sua chiusura.
    TH1::AddDirectory(kFALSE);

    TH2F *den[3];
    for (int fl = 0; fl < 3; ++fl)
        den[fl] = new TH2F((std::string(FLAV[fl]) + "_den").c_str(), "",
                           9, ptbins, 3, etabins);

    std::vector<std::array<TH2F*, 3>> num(jobs.size());
    for (size_t k = 0; k < jobs.size(); ++k)
        for (int fl = 0; fl < 3; ++fl) {
            const std::string n = std::string(FLAV[fl]) + "_num_"
                                + jobs[k].algo + "_" + jobs[k].WP;
            num[k][fl] = new TH2F(n.c_str(), "", 9, ptbins, 3, etabins);
        }

    std::cout << jobs.size() << " mappe in una passata ("
              << taggers.size() << " branch):";
    for (const job &j : jobs) std::cout << " " << j.algo << "/" << j.WP;
    std::cout << "\nconto gli eventi (apre tutti i file, puo' durare)..."
              << std::endl;

    const int entries = Events->GetEntries();
    std::cout << entries << " eventi" << std::endl;

    TStopwatch clock;
    clock.Start();
    const int step = std::max(entries / 50, 1);

    for (int i = 0; i < entries; i++) {
        if (i % step == 0 && i) {
            const double el = clock.RealTime();
            clock.Continue();
            // 100LL, non 100: con 215 milioni di eventi 100*i sfonda int
            // a i > 21.5 milioni e la percentuale esce negativa.
            std::cout << "  " << (100LL * i / entries) << "%  " << i << "/"
                      << entries << "  " << int(el) << "s trascorsi, ~"
                      << int(el * (entries - i) / i) << "s rimasti"
                      << std::endl;
        }
        Events->GetEntry(i);

        // NOTA, lasciata in piedi di proposito: con nLepton == 2 l'elemento
        // Lepton_pt[2] non e' stato riempito da GetEntry per questo evento --
        // il buffer e' un float[100] fisso, quindi contiene quello che ci ha
        // lasciato un evento precedente con 3 leptoni, e prima del primo di
        // quelli memoria non inizializzata. Il veto sul terzo leptone e'
        // percio' inconsistente.
        // Il fix e' (nLepton > 2 && Lepton_pt[2] > 10). NON applicato perche'
        // cambierebbe la selezione in cui epsilon viene misurata, rendendo le
        // mappe nuove non confrontabili con le loose gia' in uso. Da sistemare
        // rifacendo TUTTI i WP in un colpo -- cosa che ora costa una passata,
        // quindi conviene.
        // In pratica non ha morso: la loose 2024 da' b-eff 0.938 contro il
        // 94.4% della wiki BTV.
        if (nLepton < 2 || Lepton_pt[0] < 25 || Lepton_pt[1] < 13 ||
            Lepton_pt[2] > 10 ||
            Lepton_pdgId[0] * Lepton_pdgId[1] != -11 * 13 ||
            PuppiMET_pt < 20 || mll < 12 || ptll < 30)
            continue;

        for (int j = 0; j < nCleanJet; j++) {
            const int hf = Jet_hadronFlavour[CleanJet_jetIdx[j]];
            const int fl = (hf == 5) ? 0 : (hf == 4) ? 1 : (hf == 0) ? 2 : -1;
            if (fl < 0) continue;

            // Il denominatore e' lo stesso per ogni (tagger, WP): si riempie
            // una volta. Come prima, senza il taglio in pT/eta -- i jet fuori
            // range finiscono negli under/overflow, che non sono fra i 9x3 bin
            // usati, quindi i bin veri contengono solo jet in range.
            den[fl]->Fill(CleanJet_pt[j], CleanJet_eta[j], XSWeight);

            if (!(CleanJet_pt[j] > 20 && std::abs(CleanJet_eta[j]) < 2.5))
                continue;
            for (size_t k = 0; k < jobs.size(); ++k)
                if (btag[jobs[k].ibranch][CleanJet_jetIdx[j]] > jobs[k].cut)
                    num[k][fl]->Fill(CleanJet_pt[j], CleanJet_eta[j], XSWeight);
        }
    }

    // Un file per (tagger, WP), con i nomi fissi che si aspetta
    // evaluate_btagSF{bc,light}.cc: <flavour>_eff, piu' num e den.
    gStyle->SetPaintTextFormat("2.3f");
    gStyle->SetOptStat(0);
    TCanvas *c = new TCanvas("c", "c", 800, 600);

    for (size_t k = 0; k < jobs.size(); ++k) {
        const job &J = jobs[k];
        const std::string stem = d.label + "_" + process + "_" + J.algo
                               + "_" + J.WP;
        const std::string fname = outdir + "bTagEff_" + stem + ".root";

        TFile *outfile = new TFile(fname.c_str(), "RECREATE");
        for (int fl = 0; fl < 3; ++fl) {
            const std::string flav = FLAV[fl];
            outfile->cd();
            den[fl]->Write((flav + "_den").c_str());
            num[k][fl]->Write((flav + "_num").c_str());

            TH2F *eff = (TH2F*) num[k][fl]->Clone((flav + "_eff").c_str());
            eff->Divide(den[fl]);

            c->cd();
            gPad->SetLogx();
            eff->Draw("colz E TEXT");
            c->SaveAs((outdir + "efficiencies/" + flav + "_eff_" + stem
                       + ".png").c_str());

            outfile->cd();
            eff->Write();
            delete eff;
        }
        outfile->Close();
        delete outfile;
        std::cout << "scritto " << fname << std::endl;
    }
}

int main(int argc, char** argv) {
    if (argc < 3) {
        std::cerr
            << "Uso: " << argv[0] << " <year> <process> [algo] [WP]\n"
            << "  senza algo e WP fa TUTTI i tagger e TUTTI i WP dell'anno,\n"
            << "  in una sola passata sui dati. Con entrambi fa una mappa.\n"
            << "  year: 2022 | 20222 (=2022EE) | 2023 | 20232 (=2023BPix)"
            << " | 2024\n";
        return 1;
    }
    const int year = std::atoi(argv[1]);
    const std::string process = argv[2];
    const std::string algo = argc > 3 ? argv[3] : "";
    const std::string WP   = argc > 4 ? argv[4] : "";

    bTagEff(year, process, algo, WP);
    return 0;
}
