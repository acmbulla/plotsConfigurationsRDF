/*
  Il k-factor LO -> NLO del segnale VBS same-sign WW, in funzione della mjj
  GENERATA, letto da un istogramma di `VV_NLO_LO_CMS_mjj.root`.

  Perche' la mjj generata e non quella ricostruita: il fattore e' il rapporto
  di due sezioni d'urto calcolate a livello partonico, quindi la variabile su
  cui e' tabulato e' la mjj dei due quark uscenti dell'elemento di matrice. Su
  LL le due scelte danno <k> = 0.8528 (gen) contro 0.8552 (reco) inclusivo e
  0.8193 contro 0.8179 in WW_SR -- cioe' la differenza e' di principio, non
  numerica, e si prende quella giusta.

  La mjj generata si costruisce dai due quark uscenti del record LHE:
  `LHEPart_status == 1 && abs(LHEPart_pdgId) <= 6`. Misurato sullo snapshot
  2024 di VBS_SSWW_WWCM_LL: nLHEPart == 10 su tutti gli eventi, e i quark
  uscenti sono esattamente due su tutti gli eventi. Se per qualche evento
  fossero meno di due il peso resta 1; se fossero piu' di due si prendono i
  due di pT piu' alto, che per una topologia VBS sono i tagging jets.

  Quale istogramma. Il file ne ha due versioni per il WW:

    hWW_KF_CMS       30 bin, 500-2000 GeV, valori arrotondati a 0.01, e la sua
                     banda Up/Down e' schiacciata a +-0.7% e CAMBIA SEGNO
    hWW13p6_KF_CMS  120 bin, 500-4115 GeV, curva liscia non arrotondata, con
                     una banda che cresce da +-0.9% a 500 GeV a +-4% sopra i
                     3 TeV

  Si usa la 13p6: copre fino a 4115 invece di 2000 (e ad alto mjj sta il
  segnale) e la sua banda e' una sistematica, mentre quella dell'altra no.

  Sotto `mjj_floor` (500 GeV, il primo bordo dell'istogramma) il peso resta 1:
  il fattore non e' definito la', sono il 15% degli eventi inclusivi ma solo il
  2.2% di quelli in WW_SR, e l'estrapolazione verso il basso darebbe comunque
  ~1. Sopra l'ultimo bordo il fattore e' tenuto costante all'ultimo bin.

  Uso, dagli alias (una istanza per istogramma, vedi aliases.py):

    kfactor_reader kfWW_inst("<file>.root", "hWW13p6_KF_CMS");
*/

#ifndef KFACTORREADER
#define KFACTORREADER

#include <algorithm>
#include <cmath>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <vector>

#include "TFile.h"
#include "TH1.h"
#include "TString.h"

#include "ROOT/RVec.hxx"

class kfactor_reader {
public:

  // Il file e l'istogramma sono letti UNA VOLTA, nel costruttore, e copiati in
  // due std::vector. Dopo di che niente ROOT I/O e nessun puntatore posseduto:
  // la classe resta copiabile, che e' quello che Define() pretende perche'
  // prende la callable per valore (vedi §7 del CLAUDE.md di latinoRDF).
  kfactor_reader(TString file_name, TString histogram_name,
                 double mjj_floor = 500.)
    : mjj_floor_(mjj_floor)
  {
    TFile* f = TFile::Open(file_name);
    if (!f || f->IsZombie())
      throw std::runtime_error("kfactor_reader: cannot open " +
                               std::string(file_name.Data()));

    TH1* h = dynamic_cast<TH1*>(f->Get(histogram_name));
    if (!h) {
      f->Close();
      delete f;
      throw std::runtime_error("kfactor_reader: no histogram " +
                               std::string(histogram_name.Data()) + " in " +
                               std::string(file_name.Data()));
    }

    const int n = h->GetNbinsX();
    edges_.reserve(n + 1);
    values_.reserve(n);
    for (int i = 1; i <= n; ++i) {
      edges_.push_back(h->GetXaxis()->GetBinLowEdge(i));
      values_.push_back(h->GetBinContent(i));
    }
    edges_.push_back(h->GetXaxis()->GetBinUpEdge(n));

    f->Close();
    delete f;

    if (values_.empty())
      throw std::runtime_error("kfactor_reader: empty histogram " +
                               std::string(histogram_name.Data()));
  }

  // Costruttore usato dal test: la stessa curva, passata a mano invece che
  // letta da un file, cosi' la logica di at()/mjj_lhe() si verifica senza ROOT.
  kfactor_reader(std::vector<double> edges, std::vector<double> values,
                 double mjj_floor = 500.)
    : edges_(std::move(edges)), values_(std::move(values)), mjj_floor_(mjj_floor)
  {
    if (values_.empty() || edges_.size() != values_.size() + 1)
      throw std::runtime_error("kfactor_reader: bordi e valori incoerenti");
  }

  // Il fattore per un valore di mjj. Sotto il pavimento vale 1, sopra
  // l'ultimo bordo vale l'ultimo bin.
  double at(double mjj) const
  {
    if (!(mjj >= mjj_floor_)) return 1.;           // copre anche mjj = NaN
    if (mjj < edges_.front()) return 1.;
    if (mjj >= edges_.back()) return values_.back();

    // upper_bound - 1 e' il bin che contiene mjj: edges_ e' crescente e il
    // caso mjj == edges_.back() e' gia' stato tolto sopra.
    const std::size_t i =
        std::upper_bound(edges_.begin(), edges_.end(), mjj) - edges_.begin() - 1;
    return values_[std::min(i, values_.size() - 1)];
  }

  // La mjj dei due quark uscenti del record LHE. Restituisce -1 se non ce ne
  // sono almeno due, e il chiamante lo traduce in peso 1.
  static double mjj_lhe(const ROOT::VecOps::RVec<float>& pt,
                        const ROOT::VecOps::RVec<float>& eta,
                        const ROOT::VecOps::RVec<float>& phi,
                        const ROOT::VecOps::RVec<float>& mass,
                        const ROOT::VecOps::RVec<int>&   pdgId,
                        const ROOT::VecOps::RVec<int>&   status)
  {
    // I due di pT piu' alto fra i quark uscenti. Sui campioni polarizzati i
    // quark uscenti sono esattamente due, quindi l'ordinamento non fa nulla;
    // c'e' perche' su un campione con radiazione extra nell'elemento di
    // matrice i tagging jets sono quelli, e non i primi due in ordine di
    // record.
    int i1 = -1, i2 = -1;
    const std::size_t n = std::min(pt.size(), status.size());
    for (std::size_t i = 0; i < n; ++i) {
      if (status[i] != 1) continue;
      if (std::abs(pdgId[i]) > 6) continue;
      if (i1 < 0 || pt[i] > pt[i1]) { i2 = i1; i1 = (int)i; }
      else if (i2 < 0 || pt[i] > pt[i2]) { i2 = (int)i; }
    }
    if (i1 < 0 || i2 < 0) return -1.;

    double px = 0., py = 0., pz = 0., e = 0.;
    for (int i : {i1, i2}) {
      const double p_t = pt[i], et = eta[i], ph = phi[i], m = mass[i];
      const double x = p_t * std::cos(ph);
      const double y = p_t * std::sin(ph);
      const double z = p_t * std::sinh(et);
      px += x; py += y; pz += z;
      e  += std::sqrt(x * x + y * y + z * z + m * m);
    }
    const double m2 = e * e - px * px - py * py - pz * pz;
    return m2 > 0. ? std::sqrt(m2) : 0.;
  }

  // Il peso per l'evento. Un evento senza i due quark uscenti pesa 1.
  double operator()(const ROOT::VecOps::RVec<float>& LHEPart_pt,
                    const ROOT::VecOps::RVec<float>& LHEPart_eta,
                    const ROOT::VecOps::RVec<float>& LHEPart_phi,
                    const ROOT::VecOps::RVec<float>& LHEPart_mass,
                    const ROOT::VecOps::RVec<int>&   LHEPart_pdgId,
                    const ROOT::VecOps::RVec<int>&   LHEPart_status) const
  {
    const double mjj = mjj_lhe(LHEPart_pt, LHEPart_eta, LHEPart_phi,
                               LHEPart_mass, LHEPart_pdgId, LHEPart_status);
    if (mjj < 0.) return 1.;
    return at(mjj);
  }

  double mjj_floor() const { return mjj_floor_; }

private:
  std::vector<double> edges_;
  std::vector<double> values_;
  double              mjj_floor_;
};

static_assert(std::is_copy_constructible<kfactor_reader>::value,
              "Define() prende la callable per valore: deve essere copiabile");

#endif
