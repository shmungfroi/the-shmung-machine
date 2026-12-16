#!/bin/sh
# R015 measurements on the owner's real recordings. NUMBERS ONLY: writes ../results/r015-real.txt, never audio.
# The WAVs are private: keep them outside the repo and pass their folder:  ./run_r015.sh /path/to/wavs
set -e
D=${1:?folder with the seven WAVs}; H=$(cd "$(dirname "$0")" && pwd); O="$H/../results/r015-real.txt"; : > "$O"
w(){ echo "\$ $*" >> "$O"; "$@" >> "$O" 2>/dev/null; echo >> "$O"; }
for f in "$D"/*.wav; do w python3 "$H/peaks.py" "$f"; w python3 "$H/dropouts.py" "$f"; done
for f in "$D"/*.wav; do w python3 "$H/survey.py" "$f"; done
T="$D/shmung_recording_20261216-2231.wav"; F="$D/troubleshoot_4.wav"
for c in L R; do
  w python3 "$H/chains.py" "$T" 3.2 3.8 $c; w python3 "$H/chains.py" "$T" 14.8 15.4 $c; w python3 "$H/chains.py" "$T" 18.8 19.6 $c
  w python3 "$H/chains.py" "$F" 86.1 86.7 $c; w python3 "$H/chains.py" "$F" 88.7 89.3 $c; w python3 "$H/chains.py" "$F" 111.7 112.2 $c; w python3 "$H/chains.py" "$F" 121.5 122.0 $c
done
w python3 "$H/events.py" "$F" 86.15 86.6 --ch R; w python3 "$H/events.py" "$F" 89.0 89.5 --ch R; w python3 "$H/events.py" "$F" 111.78 112.2 --ch R; w python3 "$H/events.py" "$F" 121.55 122.0 --ch R
w python3 "$H/events.py" "$T" 14.8 15.4 --ch R
w python3 "$H/chains.py" "$D/shmung_recording_20261216-2228.wav" 81 100 R; w python3 "$H/chains.py" "$D/troubleshoot_1.wav" 63 70 R
for t in 0 2.8 5 10 15 40 45 55 70 75; do w python3 "$H/d2_spectrum.py" "$D/troubleshoot_3.wav" $t $(python3 -c "print($t+2)"); done
w python3 "$H/echo_lag.py" "$D/troubeshoot_2.wav" 36 60 1 3
w python3 "$H/limiter_check.py"
