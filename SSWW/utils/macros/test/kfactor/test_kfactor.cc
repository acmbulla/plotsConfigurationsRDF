// Verifica della macro contro il riferimento numpy, senza ROOT: la curva e gli
// eventi arrivano da kf_ref.json (prodotto da uproot), e si confrontano mjj_lhe
// e at() evento per evento.
#include "kfactor_reader_class.cc"   // -I ../.. per trovarla

#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

// Un lettore JSON minimo: il file e' generato da json.dump, quindi la forma e'
// nota e non serve un parser vero. Si estraggono le liste di numeri in ordine.
static std::vector<double> numbers_after(const std::string& s, const std::string& key,
                                         std::size_t& pos)
{
    pos = s.find("\"" + key + "\"", pos);
    if (pos == std::string::npos) { std::fprintf(stderr, "manca %s\n", key.c_str()); std::exit(2); }
    pos = s.find('[', pos);
    std::size_t end = s.find(']', pos);
    std::vector<double> out;
    std::string body = s.substr(pos + 1, end - pos - 1);
    std::stringstream ss(body);
    std::string tok;
    while (std::getline(ss, tok, ',')) if (!tok.empty()) out.push_back(std::atof(tok.c_str()));
    pos = end;
    return out;
}

int main()
{
    std::ifstream f("kf_ref.json");
    std::stringstream buf; buf << f.rdbuf();
    const std::string s = buf.str();

    std::size_t p = 0;
    std::vector<double> edges  = numbers_after(s, "edges", p);
    std::vector<double> values = numbers_after(s, "values", p);
    printf("curva: %zu bordi, %zu valori, [%.0f, %.0f]\n",
           edges.size(), values.size(), edges.front(), edges.back());

    kfactor_reader kf(edges, values);

    // Gli eventi: per ciascuno le sei liste nell'ordine in cui json.dump le ha
    // scritte (pt, eta, phi, mass, pdgId, status -- l'ordine dei campi del
    // parquet), poi i riferimenti.
    std::vector<std::vector<double>> ev;
    std::size_t q = s.find("\"events\"");
    std::size_t guard = s.find("\"mjj_ref\"");
    std::size_t pos = q;
    while (true) {
        std::size_t next = s.find("\"pt\"", pos);
        if (next == std::string::npos || next > guard) break;
        pos = next;
        std::vector<std::vector<double>> six;
        for (const char* key : {"pt", "eta", "phi", "mass", "pdgId", "status"})
            six.push_back(numbers_after(s, key, pos));
        for (auto& v : six) ev.push_back(v);
    }
    const std::size_t n_ev = ev.size() / 6;

    std::size_t r = guard;
    std::vector<double> mjj_ref = numbers_after(s, "mjj_ref", r);
    std::vector<double> k_ref   = numbers_after(s, "k_ref", r);

    if (n_ev != mjj_ref.size() || n_ev != k_ref.size()) {
        printf("FALLITO: %zu eventi, %zu mjj di riferimento, %zu k\n",
               n_ev, mjj_ref.size(), k_ref.size());
        return 1;
    }

    double max_dmjj = 0., max_dk = 0.;
    std::size_t n_floor = 0;
    for (std::size_t i = 0; i < n_ev; ++i) {
        ROOT::VecOps::RVec<float> pt(ev[6*i+0].begin(), ev[6*i+0].end());
        ROOT::VecOps::RVec<float> eta(ev[6*i+1].begin(), ev[6*i+1].end());
        ROOT::VecOps::RVec<float> phi(ev[6*i+2].begin(), ev[6*i+2].end());
        ROOT::VecOps::RVec<float> mass(ev[6*i+3].begin(), ev[6*i+3].end());
        ROOT::VecOps::RVec<int>   pdg(ev[6*i+4].begin(), ev[6*i+4].end());
        ROOT::VecOps::RVec<int>   st(ev[6*i+5].begin(), ev[6*i+5].end());

        const double mjj = kfactor_reader::mjj_lhe(pt, eta, phi, mass, pdg, st);
        const double k   = kf(pt, eta, phi, mass, pdg, st);
        if (mjj < 500.) ++n_floor;

        const double dmjj = std::abs(mjj - mjj_ref[i]) / std::max(mjj_ref[i], 1.);
        const double dk   = std::abs(k - k_ref[i]);
        if (dmjj > max_dmjj) max_dmjj = dmjj;
        if (dk   > max_dk)   max_dk   = dk;
    }

    printf("%zu eventi, %zu sotto il pavimento (peso 1)\n", n_ev, n_floor);
    printf("mjj: scarto relativo massimo %.3g\n", max_dmjj);
    printf("k:   scarto assoluto massimo %.3g\n", max_dk);

    // Due controlli di bordo, che il campione reale non esercita.
    const double lo = kf.at(499.9), hi = kf.at(1e9), nan_k = kf.at(std::nan(""));
    printf("bordi: k(499.9) = %.4f, k(1e9) = %.4f (ultimo bin %.4f), k(NaN) = %.4f\n",
           lo, hi, values.back(), nan_k);

    // Le soglie: il riferimento somma in float32 e questa macro in double,
    // quindi ~1e-5 relativo sulla mjj e' il rumore dell'aritmetica, mentre uno
    // sfasamento di un bin darebbe >= 1e-4 su k (la curva cambia di ~0.002 per
    // bin). Il k di riferimento e' double, e lo scarto residuo e' la stampa
    // decimale del json.
    bool ok = max_dmjj < 1e-5 && max_dk < 1e-6 && lo == 1. && nan_k == 1.
              && hi == values.back();
    printf(ok ? "PASSATO\n" : "FALLITO\n");
    return ok ? 0 : 1;
}
