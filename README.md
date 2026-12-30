# F1 Performance Analysis

Compare two drivers on matched race laps and see how many laps each filter removes. Runs offline with Python 3.10+ and the standard library.

## Try the synthetic example

```sh
python3 pace.py demo.csv AAA BBB
python3 -m unittest
```

AAA is 0.160 seconds quicker at the median across 13 matched laps in this fictional example. See [the full report](example.txt). Reverse the driver order to reverse the sign. Try adding `--gap 1.5` to exclude more traffic on your own data.

## Prepare one race per CSV

Use [demo.csv](demo.csv) as a template. Include a header and one row per driver per lap.

| Column | Meaning |
| --- | --- |
| driver | Case-sensitive driver code |
| lap | Race lap number starting at 1 |
| seconds | Lap time in seconds |
| compound | Tyre compound, e.g. MEDIUM |
| age | Tyre age in laps, including prior running |
| gap | Minimum gap to the car ahead in seconds. Use 999 for verified clear track. Omit rows with unknown gaps. |
| status | Set to `clean` only after checking for pit laps, neutralisations, damage, weather changes or other disruptions. Any other label excludes the pair. |

Keep private inputs in the ignored private/ directory. Only contribute data you have permission to redistribute.

## Reading the result

The tool checks each lap once, in order of missing data, start or flagged lap, tyre mismatch, then traffic. Either driver at or below the gap threshold excludes both laps. The median of first minus second is reported only for 12 or more pairs.

Matching race lap helps align conditions. It does not measure fuel load or correct for fuel, car performance, strategy, or driver intent. The gap rule is a proxy for traffic. Drivers on different strategies may have very few comparable laps. This is a lap-time comparison, not a driver ranking or a raw telemetry importer.

## Contributing

Run the tests from this directory. For filter changes, include a small synthetic example and a test showing which laps should survive.
