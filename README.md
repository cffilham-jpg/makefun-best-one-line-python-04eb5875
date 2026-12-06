# `base=100000; packed=sum(base**face for face in range(1,7))**6; counts=[packed//base**s%base for s in range(6,37)]; print('\n'.join(f'{s:2}: {n:4} '+ '█'*(n*50//max(counts)) for s,n in enumerate(counts,6)))`

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/cffilham-jpg/makefun-best-one-line-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/cffilham-jpg/makefun-best-one-line-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

An exact histogram of six fair dice, computed with one integer power instead of enumerating 46,656 rolls or sampling random outcomes.

## How it works

```sh
python3 main.py
```

The program writes the code above to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `out`, with a temporary-directory fallback) and prints its SHA-256. Run that code to see the histogram. Each face occupies a base-100,000 digit; raising their sum to the sixth power convolves six dice distributions. No coefficient can exceed the 46,656 possible rolls, so no carries mix neighboring counts. Integer division extracts each sum's exact count, and the bars scale to the peak.
