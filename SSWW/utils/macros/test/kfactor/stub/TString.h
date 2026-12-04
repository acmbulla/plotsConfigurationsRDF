#pragma once
#include <string>
class TString { std::string s_; public:
  TString() {} TString(const char* c) : s_(c) {} TString(const std::string& c) : s_(c) {}
  const char* Data() const { return s_.c_str(); } };
