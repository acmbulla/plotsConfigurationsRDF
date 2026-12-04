#!/usr/bin/env python3
"""Check a snapshot directory against what measureFakeRate.py demands.

    python check_snapshot_branches.py <dir> [--ele-wp WP] [--mu-wp WP]

<dir> is a local path or an /eos path (read over xrootd with --redirector).
One file per sample family is opened, not the whole set: the branch set is a
property of the production, not of the file.

Why it exists: process_file() asks for its columns unconditionally and a file
that lacks one is dropped WHOLE, with a single 'missing [...]; skipped' line
among up to 30 printed warnings. A snapshot missing one branch therefore
produces no measurement and no error -- which is exactly how a production
without `isEE` and `mt_l0` got as far as being submitted. Run this first.

Needs uproot, i.e. the same LCG view the jobs use:
    source /cvmfs/sft.cern.ch/lcg/views/LCG_109a/x86_64-el9-gcc13-opt/setup.sh
The snapshots are ZSTD-compressed, so a python without `zstandard` cannot open
them at all -- CMSSW's py3-uproot is one of those.
"""
import argparse
import glob
import os
import subprocess
import sys

PREFIX = 'nanoLatino_snapshot____'
ANALYSIS_ELE_WP = 'cutBased_MediumID_tthMVA_Run3'
ANALYSIS_MU_WP = 'cut_TightID_pfIsoTight_HWW_tthmva_67'

# measureFakeRate.py:587-602, read off that list rather than remembered.
ALWAYS = ['nLepSel', 'SelLep_pt', 'SelLep_eta', 'SelLep_pdgId',
          'isSS', 'isEE', 'isOS', 'isSF', 'mll', 'mt_l0', 'PuppiMET_pt',
          'CleanJet_pt', 'CleanJet_eta', 'CleanJet_jetIdx',
          'Jet_btagUParTAK4B']
DATA_ONLY = ['METFilter_DATA']
MC_ONLY = ['XSWeight', 'METFilter_Common', 'SelLep_promptgenmatched']
# Only with --legacy, so missing is a warning and not a failure.
LEGACY = ['SelLep_mt', 'SelLep_drJet0']
# The analysis OR. At least one has to be there or the file is skipped; a
# missing path costs that era's events for that path.
TRIGGERS = ('HLT_Ele30_WPTight_Gsf', 'HLT_IsoMu24',
            'HLT_Mu23_TrkIsoVVL_Ele12_CaloIdL_TrackIdL_IsoVL',
            'HLT_Mu12_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL_DZ',
            'HLT_Mu8_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL_DZ',
            'HLT_Mu17_TrkIsoVVL_Mu8_TrkIsoVVL_DZ_Mass3p8',
            'HLT_Ele23_Ele12_CaloIdL_TrackIdL_IsoVL')


def listing(directory, redirector):
    """File names in `directory`, over xrootd for an /eos path."""
    if directory.startswith('/eos/') and redirector:
        host = redirector.replace('root://', '').strip('/')
        out = subprocess.run(['xrdfs', host, 'ls', directory],
                             capture_output=True, text=True)
        if out.returncode:
            raise SystemExit(f'xrdfs: {out.stderr.strip()}')
        names = [l for l in out.stdout.splitlines() if l.endswith('.root')]
        return [redirector.rstrip('/') + '/' + n.lstrip('/') for n in names]
    return sorted(glob.glob(os.path.join(directory, '*.root')))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('directory')
    ap.add_argument('--ele-wp', default=ANALYSIS_ELE_WP)
    ap.add_argument('--mu-wp', default=ANALYSIS_MU_WP)
    ap.add_argument('--redirector', default='root://eoscms.cern.ch/')
    args = ap.parse_args()

    import uproot

    paths = listing(args.directory, args.redirector)
    if not paths:
        raise SystemExit(f'no .root in {args.directory}')
    print(f'{len(paths)} files in {args.directory}')

    # One file per sample family, keyed by what follows the prefix up to the
    # first underscore -- enough to separate DATA from each MC process.
    families = {}
    for p in paths:
        tag = os.path.basename(p).split(PREFIX)[-1]
        families.setdefault(tag.split('_')[0], p)

    wps = ['Lepton_isTightElectron_' + args.ele_wp,
           'Lepton_isTightMuon_' + args.mu_wp]
    bad = False
    for family, path in sorted(families.items()):
        is_data = family == 'DATA'
        need = ALWAYS + wps + (DATA_ONLY if is_data else MC_ONLY)
        keys = set(uproot.open(path + ':Events').keys())
        miss = [c for c in need if c not in keys]
        legacy_miss = [c for c in LEGACY if c not in keys]
        trig = [t for t in TRIGGERS if t in keys]
        status = 'OK  ' if not miss else 'FAIL'
        print(f'  {status} {family:<12} {len(keys):>4} branches, '
              f'trigger {len(trig)}/{len(TRIGGERS)}')
        if miss:
            bad = True
            print(f'         missing, FILES WILL BE SKIPPED: {miss}')
        if legacy_miss:
            print(f'         missing (only needed for --legacy): {legacy_miss}')
        if len(trig) != len(TRIGGERS):
            print(f'         absent paths: {[t for t in TRIGGERS if t not in keys]}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
