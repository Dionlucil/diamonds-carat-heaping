import nbformat as nbf
nb=nbf.v4.new_notebook(); C=[]
M=lambda s:C.append(nbf.v4.new_markdown_cell(s)); P=lambda s:C.append(nbf.v4.new_code_cell(s))
M("""# Diamonds: why do prices jump at round carat weights?
Data: 53,940 round-cut diamonds, carat, cut, colour, clarity and price in US dollars, the `diamonds` table from the ggplot2 package (originally scraped from a diamond retailer's listings), via the seaborn-data copy, https://github.com/mwaskom/seaborn-data""")
P("""import numpy as np, pandas as pd, matplotlib.pyplot as plt
d=pd.read_csv("data/diamonds.csv"); d["c2"]=d.carat.round(2)
print(d.shape[0],"diamonds; carat from %.2f to %.2f; price from %d to %d dollars"%(d.carat.min(),d.carat.max(),d.price.min(),d.price.max()))
print("median price %d dollars, median carat %.2f"%(d.price.median(),d.carat.median()))
cnt=d.c2.value_counts().sort_index()
plt.figure(figsize=(8,3.5)); sel=cnt[(cnt.index>=0.2)&(cnt.index<=2.1)]; plt.bar(sel.index,sel.values,width=0.008); plt.xlabel("carat"); plt.ylabel("diamonds"); plt.show()""")
M(r"""## 1. Heaping of the weight
If weights were smooth, the count at a round value such as 1.00 ct would be close to the counts at its neighbours. Take the count $n_T$ at a round value $T$ and the mean $\bar n_{T}$ of the counts at the 6 values on each side (0.01 ct apart, excluding $T$). The heaping ratio is $\rho_T=n_T/\bar n_T$. For a rough interval treat the counts as Poisson, so $\mathrm{SE}(\log\rho_T)\approx\sqrt{1/n_T+1/(12\bar n_T)}$.
Then the share of all diamonds sitting exactly on a multiple of 0.10 ct, against the 10% a smooth spread over hundredths would give.""")
P("""rows=[]
for T in [0.30,0.40,0.50,0.70,0.90,1.00,1.20,1.50,2.00]:
    nT=cnt.get(T,0); nb_=np.mean([cnt.get(round(T+k*0.01,2),0) for k in list(range(-6,0))+list(range(1,7))])
    r=nT/nb_; se=np.sqrt(1/nT+1/(12*nb_)); rows.append((T,nT,nb_,r,r*np.exp(-1.96*se),r*np.exp(1.96*se)))
H=pd.DataFrame(rows,columns=["carat","count","neighbour mean","ratio","lo","hi"]).set_index("carat"); print(H.round(2).to_string()); H.round(3).to_csv("heaping_ratios.csv")
tenth=(np.round(d.c2*100)%10==0)
print("share of diamonds at a multiple of 0.10 ct: %.1f%% (a flat spread would give 10%%)"%(100*tenth.mean()))
print("share exactly at 0.30, 0.40, 0.50, 0.70, 1.00, 1.50, 2.00: %.1f%%"%(100*d.c2.isin([0.3,0.4,0.5,0.7,1.0,1.5,2.0]).mean()))""")
M(r"""## 2. Price just below and just above a round weight
Weight is a strong driver of price, so compare diamonds close to a threshold $T$. For diamonds within a bandwidth $h$ of $T$ fit
$$\log p_i=\alpha+\tau\,\mathbf 1[c_i\ge T]+\beta_1(c_i-T)+\beta_2(c_i-T)\,\mathbf 1[c_i\ge T]+\gamma^\top z_i+\varepsilon_i,$$
where $c_i$ is the carat weight and $z_i$ are dummies for cut, colour and clarity. The jump is $e^{\tau}-1$ in percent. Standard errors use the heteroskedasticity-robust form $\widehat V=(X^\top X)^{-1}\Big(\sum_i \hat\varepsilon_i^2x_ix_i^\top\Big)(X^\top X)^{-1}\cdot\frac{n}{n-k}$.
**Caution.** If sellers can nudge a stone up to exactly 1.00 ct, the diamonds just above the line are not comparable with those just below, so this is a description of the price gap, not a causal effect of the label.""")
P("""Z=pd.get_dummies(d[["cut","color","clarity"]],drop_first=True).astype(float)
lp=np.log(d.price.to_numpy()); c=d.carat.to_numpy()
def jump(T,h,donut=0.0,cov=True):
    m=(np.abs(c-T)<=h)&(np.abs(c-T)>donut-1e-9) if donut==0 else (np.abs(c-T)<=h)&(np.abs(c-T)>donut)
    if donut==0: m=(np.abs(c-T)<=h)
    t=(c[m]>=T-1e-9).astype(float); u=c[m]-T
    X=np.c_[np.ones(m.sum()),t,u,u*t]
    if cov: X=np.c_[X,Z.to_numpy()[m]]
    y=lp[m]; XtXi=np.linalg.pinv(X.T@X); b=XtXi@X.T@y; e=y-X@b; k=X.shape[1]; n=len(y)
    V=XtXi@((X*(e**2)[:,None]).T@X)@XtXi*n/(n-k); return b[1],np.sqrt(V[1,1]),n,int(t.sum())
rows=[]
for T in [0.5,1.0,1.5,2.0]:
    for h in [0.05,0.10]:
        tau,se,n,nt=jump(T,h); rows.append((T,h,n,nt,100*(np.exp(tau)-1),100*(np.exp(tau-1.96*se)-1),100*(np.exp(tau+1.96*se)-1)))
J=pd.DataFrame(rows,columns=["threshold","bandwidth","n","n above","jump %","lo %","hi %"]); print(J.round(2).to_string(index=False)); J.round(2).to_csv("price_jumps.csv",index=False)""")
M(r"""## 3. Checks
- **Placebo thresholds** at weights with no heap, using the same bandwidth of 0.10 ct.
- **Donut**: drop diamonds within 0.005 ct of the threshold (that removes the heap itself).
- **Without covariates**.
- **Bootstrap**: 1,000 resamples of the diamonds in the window around 1.00 ct, bandwidth 0.10.""")
P("""rows=[]
for T in [0.6,0.8,1.2,1.3,1.7,1.8]:
    tau,se,n,nt=jump(T,0.10); rows.append((T,n,100*(np.exp(tau)-1),100*(np.exp(tau-1.96*se)-1),100*(np.exp(tau+1.96*se)-1)))
PL=pd.DataFrame(rows,columns=["placebo threshold","n","jump %","lo %","hi %"]); print("placebo thresholds, bandwidth 0.10"); print(PL.round(1).to_string(index=False)); PL.round(2).to_csv("placebo_jumps.csv",index=False)
print()
for T in [0.5,1.0,1.5]:
    a=jump(T,0.10); b=jump(T,0.10,donut=0.005); n0=jump(T,0.10,cov=False)
    print("T=%.1f  with covariates %.1f%%   donut %.1f%%   no covariates %.1f%%"%(T,100*(np.exp(a[0])-1),100*(np.exp(b[0])-1),100*(np.exp(n0[0])-1)))""")
P("""rng=np.random.default_rng(7); T=1.0; win=d[np.abs(d.carat-T)<=0.10].reset_index(drop=True); B=1000; taus=[]
Zw=pd.get_dummies(win[["cut","color","clarity"]],drop_first=True).astype(float).to_numpy(); cw=win.carat.to_numpy(); yw=np.log(win.price.to_numpy())
for _ in range(B):
    ix=rng.integers(0,len(win),len(win)); t=(cw[ix]>=T-1e-9).astype(float); u=cw[ix]-T
    X=np.c_[np.ones(len(ix)),t,u,u*t,Zw[ix]]; b=np.linalg.lstsq(X,yw[ix],rcond=None)[0]; taus.append(b[1])
taus=np.array(taus); q=100*(np.exp(np.percentile(taus,[2.5,50,97.5]))-1)
print("bootstrap jump at 1.00 ct: median %.1f%%, 95%% interval %.1f%% to %.1f%%"%(q[1],q[0],q[2]))
a=jump(1.0,0.10); print("window holds %d diamonds, %d at or above 1.00 ct"%(a[2],a[3]))""")
P("""fig,ax=plt.subplots(1,2,figsize=(11,4))
w=d[np.abs(d.carat-1.0)<=0.2]; g=w.groupby(w.c2).price.median(); ax[0].plot(g.index,g.values,"o-",ms=3); ax[0].axvline(1.0,c="r",lw=.8); ax[0].set_xlabel("carat"); ax[0].set_ylabel("median price (USD)")
w=d[np.abs(d.carat-0.5)<=0.2]; g=w.groupby(w.c2).price.median(); ax[1].plot(g.index,g.values,"o-",ms=3); ax[1].axvline(0.5,c="r",lw=.8); ax[1].set_xlabel("carat"); plt.show()
for T in [0.5,1.0]:
    w=d[(d.c2>=T-0.05)&(d.c2<=T+0.05)]; g=w.groupby(w.c2).price.median()
    print("median price at %.2f ct %d, at %.2f ct %d, at %.2f ct %d"%(T-0.01,g[round(T-0.01,2)],T,g[T],T+0.01,g[round(T+0.01,2)]))""")
M("""## Limits
The `diamonds` table is a single retailer's listings scraped at one time, so it says nothing about the diamond market in general. Weight is also a choice made by the cutter: stones that land just short of 1.00 ct may be a different mix from those at or above it, and covariates only partly capture that. Cut, colour and clarity are coarse grades, and there is no information on certificates, fluorescence or the seller. The jump estimates are descriptions of price gaps within the window, not the effect of the label. Heaping ratios use a simple neighbour mean and Poisson errors, which ignore any smooth curvature in the count of diamonds by weight.""")
nb.cells=C; nbf.write(nb,"diamonds_carat_heaping.ipynb")
