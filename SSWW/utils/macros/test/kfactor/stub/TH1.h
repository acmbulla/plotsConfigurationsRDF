#pragma once
struct TAxis { double GetBinLowEdge(int) const { return 0.; } double GetBinUpEdge(int) const { return 0.; } };
struct TH1 { int GetNbinsX() const { return 0; } TAxis* GetXaxis() const { static TAxis a; return &a; }
             double GetBinContent(int) const { return 0.; } };
