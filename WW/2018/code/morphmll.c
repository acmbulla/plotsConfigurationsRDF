
#include <cmath>
float new_mass(float mll) {
  return 1.1 * mll;
}


ROOT::RVecF mll_updown(float mll) {
  return ROOT::RVecF{1.05f * mll, 0.95f * mll};   // {up, down}
}

