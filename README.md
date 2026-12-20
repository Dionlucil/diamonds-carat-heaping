# Why do diamond weights pile up at round carats?

## Question and data

The diamonds table from ggplot2 lists 53,940 stones with weight, cut, colour, clarity and price. Nearly a quarter of them (24.8%) weigh exactly a multiple of 0.10 ct, where a flat spread over hundredths would give 10%. At 1.00 ct there are 3.6 times as many stones as at its neighbouring weights.

Prices tend to step up at those round weights too. I wanted to measure both the heaping and the price gap, and see how far each can be trusted. Method next.

## Method

Heaping ratio at a round weight T: the count at T divided by the mean count at the 12 nearest other hundredths, rho = n_T / mean(n_neighbours), with a Poisson interval on the log scale.

Price gap: within a bandwidth h of T, regress log price on a step 1[carat >= T], a linear trend on each side, and dummies for cut, colour and clarity. The jump is exp(tau) - 1, with heteroskedasticity-robust standard errors.

Checks: placebo thresholds, dropping stones within 0.005 ct of T, no controls, and 1,000 bootstrap resamples.

## Heaps and the price step

Left: stones per hundredth of a carat between 0.90 and 1.10. The counts spike at 0.90, 1.00 and 1.01. Right: median price by weight, which rises through the window and steps up around 1.00 ct.

Stones just under 1.00 ct are scarce, so the median price there is noisy, and that is part of why the step is hard to pin down.

## Results

Heaping ratios: 3.60 at 1.00 ct (95% interval 3.40 to 3.81), 6.49 at 0.70 ct, 3.59 at 0.30 ct.

Price jump with a 0.10 ct bandwidth and controls: 13.5% at 0.50 ct (11.7 to 15.3), 4.6% at 1.00 ct (bootstrap 2.4 to 6.8), 2.2% at 1.50 ct (-2.8 to 7.4). At 1.00 ct with a 0.05 bandwidth it is -2.4% (-7.0 to 2.4), so that estimate is fragile. Five of six placebo thresholds were within 0.4%, one (1.20 ct, also a heap) gave 3.3%.

Caveats: one retailer's listings. Sellers may steer stones to round weights, so these are price gaps, not the effect of the label.

Tables: `heaping_ratios.csv`, `price_jumps.csv`, `placebo_jumps.csv`.

## Files

- `diamonds_carat_heaping.ipynb` notebook with equations and all outputs
- `build.py` builds the notebook, `cards.py` draws the cards, `posts.py` writes the post text
- `data/diamonds.csv`
- `figures/`, `cards/`

Run: `python build.py`, then `python -m jupyter nbconvert --to notebook --execute --inplace diamonds_carat_heaping.ipynb`.

## Data

The `diamonds` table from the ggplot2 R package: 53,940 round-cut diamonds with carat, cut, colour, clarity, depth, table, price and dimensions. Copy used: https://github.com/mwaskom/seaborn-data
