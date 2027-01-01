#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

mkdir -p results

root -l -q -b analysis_compton.cc

root -l -q -b analysis_compare.cc
