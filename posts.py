import json,re
LINK="github.com/Dionlucil/diamonds-carat-heaping"
p1="""Part 1 of 4. Why do diamond weights pile up at round carats?

The diamonds table from ggplot2 lists 53,940 stones with weight, cut, colour, clarity and price. Nearly a quarter of them (24.8%) weigh exactly a multiple of 0.10 ct, where a flat spread over hundredths would give 10%. At 1.00 ct there are 3.6 times as many stones as at its neighbouring weights.

Prices tend to step up at those round weights too. I wanted to measure both the heaping and the price gap, and see how far each can be trusted. Method next.

#DataScience #Statistics #DataAnalysis #Python"""
p2="""Part 2 of 4. Method and equations.

Heaping ratio at a round weight T: the count at T divided by the mean count at the 12 nearest other hundredths, rho = n_T / mean(n_neighbours), with a Poisson interval on the log scale.

Price gap: within a bandwidth h of T, regress log price on a step 1[carat >= T], a linear trend on each side, and dummies for cut, colour and clarity. The jump is exp(tau) - 1, with heteroskedasticity-robust standard errors.

Checks: placebo thresholds, dropping stones within 0.005 ct of T, no controls, and 1,000 bootstrap resamples.

#Statistics #DataScience #Python"""
p3="""Part 3 of 4. Heaps at round weights, a step near 1.00.

Left: stones per hundredth of a carat between 0.90 and 1.10. The counts spike at 0.90, 1.00 and 1.01. Right: median price by weight, which rises through the window and steps up around 1.00 ct.

Stones just under 1.00 ct are scarce, so the median price there is noisy, and that is part of why the step is hard to pin down.

#DataVisualization #Statistics #DataScience"""
p4="""Part 4 of 4. Results.

Heaping ratios: 3.60 at 1.00 ct (95% interval 3.40 to 3.81), 6.49 at 0.70 ct, 3.59 at 0.30 ct.

Price jump with a 0.10 ct bandwidth and controls: 13.5% at 0.50 ct (11.7 to 15.3), 4.6% at 1.00 ct (bootstrap 2.4 to 6.8), 2.2% at 1.50 ct (-2.8 to 7.4). At 1.00 ct with a 0.05 bandwidth it is -2.4% (-7.0 to 2.4), so that estimate is fragile. Five of six placebo thresholds were within 0.4%, one (1.20 ct, also a heap) gave 3.3%.

Caveats: one retailer's listings. Sellers may steer stones to round weights, so these are price gaps, not the effect of the label.

Notebook, README and cards: """+LINK+"""

#DataScience #Statistics #Python"""
x=["Part 1 of 4. 24.8% of 53,940 diamonds weigh exactly a multiple of 0.10 ct, against 10% for a flat spread. At 1.00 ct there are 3.6 times as many stones as at the neighbouring weights. Does price step up there too? #DataScience #Statistics",
"Part 2 of 4. Heaping ratio rho = n_T / mean(neighbour counts). Price gap: regress log price on 1[carat >= T], a trend on each side and cut, colour, clarity dummies. Robust SEs, placebo thresholds, bootstrap. #Statistics #Python",
"Part 3 of 4. Stones per hundredth of a carat spike at 0.90, 1.00 and 1.01. Median price rises with weight and steps up around 1.00 ct, though few stones sit just under it, so that point is noisy. #DataVisualization #Statistics",
"Part 4 of 4. Price jump with controls: 13.5% at 0.50 ct, 4.6% at 1.00 ct (bootstrap 2.4 to 6.8), but -2.4% with a narrower bandwidth. Heaping is solid, the 1.00 ct step is fragile. "+LINK+" #Statistics"]
th=["Part 1 of 4. Why do diamond weights pile up at round carats? In a table of 53,940 stones, 24.8% weigh exactly a multiple of 0.10 ct, where a flat spread would give 10%. At 1.00 ct there are 3.6 times as many stones as at its neighbouring weights. I wanted to measure that heaping and the price gap at those weights.",
"Part 2 of 4. The heaping ratio is the count at a round weight divided by the mean count at the 12 nearest other hundredths. For the price gap I regress log price within a bandwidth of the threshold on a step, a trend on each side, and cut, colour and clarity dummies, with robust standard errors. Checks: placebo thresholds, a donut, and 1,000 bootstrap resamples.",
"Part 3 of 4. The counts per hundredth of a carat spike at 0.90, 1.00 and 1.01, and the median price rises with weight and steps up around 1.00 ct. Few stones sit just under 1.00 ct, so the median there is noisy, which is part of why the step is hard to pin down.",
"Part 4 of 4. With controls and a 0.10 ct bandwidth the price jump is 13.5% at 0.50 ct, 4.6% at 1.00 ct (bootstrap 2.4 to 6.8) and 2.2% at 1.50 ct, which is not clearly different from zero. With a 0.05 bandwidth the 1.00 ct jump is -2.4%. Heaping is solid, the 1.00 ct step is fragile. One retailer's listings. Notebook: "+LINK]
li=[p1,p2,p3,p4]
json.dump({str(i+1):{"li":li[i],"x":x[i],"th":th[i],"ig":li[i]} for i in range(4)},open("posts.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
for i in range(4): print(i+1,"x",len(re.sub(r"github\.com\S+","x"*23,x[i])),"th",len(th[i]),"li",len(li[i]))
body=[re.sub(r"\n\n#.*$","",t,flags=re.S) for t in li]
body=[re.sub(r"^Part \d of 4\. ","",t) for t in body]
body[3]=body[3].split("\n\nNotebook, README")[0].replace("Results.\n\n","")
body[1]=body[1].replace("Method and equations.\n\n","")
body[0]=body[0].replace("Why do diamond weights pile up at round carats?\n\n","")
body[2]=body[2].replace("Heaps at round weights, a step near 1.00.\n\n","")
open("README.md","w",encoding="utf-8").write("# Why do diamond weights pile up at round carats?\n\n"+"\n\n".join(["## "+h+"\n\n"+b for h,b in zip(["Question and data","Method","Heaps and the price step","Results"],body)])
+"\n\nTables: `heaping_ratios.csv`, `price_jumps.csv`, `placebo_jumps.csv`.\n\n## Files\n\n- `diamonds_carat_heaping.ipynb` notebook with equations and all outputs\n- `build.py` builds the notebook, `cards.py` draws the cards, `posts.py` writes the post text\n- `data/diamonds.csv`\n- `figures/`, `cards/`\n\nRun: `python build.py`, then `python -m jupyter nbconvert --to notebook --execute --inplace diamonds_carat_heaping.ipynb`.\n\n## Data\n\nThe `diamonds` table from the ggplot2 R package: 53,940 round-cut diamonds with carat, cut, colour, clarity, depth, table, price and dimensions. Copy used: https://github.com/mwaskom/seaborn-data\n")
