#pragma once
#include "TString.h"
#include "TH1.h"
struct TFile { static TFile* Open(TString) { return nullptr; }
  bool IsZombie() const { return true; } TH1* Get(TString) { return nullptr; } void Close() {} };
