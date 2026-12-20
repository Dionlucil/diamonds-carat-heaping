import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("cards",exist_ok=True); os.makedirs("figures",exist_ok=True)
NAVY="#111b2e"; BG="#f7f8fc"; INK="#1c2942"; GREY="#5b6b87"; OR="#e2552f"
SRC="Data: diamonds table from ggplot2 (53,940 listings), via the seaborn-data copy"
def T(f,x,y,s,size,c=INK,w="normal",ha="left"): f.text(x/1080,1-y/1080,s,fontsize=size*0.98,color=c,fontweight=w,ha=ha,va="center",linespacing=1.55)
def card(n,title,sub):
    f=plt.figure(figsize=(10.8,10.8),dpi=100,facecolor=BG)
    f.add_artist(Rectangle((0,1-38/1080),1,38/1080,color=NAVY,transform=f.transFigure))
    T(f,65,110,title,29,NAVY,"bold"); T(f,65,205,sub,17.5,GREY); T(f,65,1032,SRC,11.5,GREY); T(f,1015,1032,f"{n}/4",12.5,GREY,ha="right"); return f
def save(f,name):
    f.savefig("cards/"+name+".png",dpi=100,facecolor=BG); plt.close(f); Image.open("cards/"+name+".png").convert("RGB").save("cards/"+name+".jpg",quality=95)
def axes(f,r):
    a=f.add_axes(r,facecolor=BG); a.spines[["top","right"]].set_visible(False); a.tick_params(labelsize=13); return a
d=pd.read_csv("data/diamonds.csv"); d["c2"]=d.carat.round(2); cnt=d.c2.value_counts().sort_index()
f=card(1,"Why do diamond weights pile up\nat round carats?","Prices and counts in 53,940 listings, looked at around 0.5 and 1.0 carat.")
for xx,big,small in [(65,"53,940","diamonds in the table"),(415,"24.8%","sit at a multiple of 0.10 ct\n(a flat spread gives 10%)"),(765,"3.6x","count at 1.00 ct against\nits neighbours")]:
    T(f,xx,330,big,34,OR,"bold"); T(f,xx,420,small,16,INK)
a=axes(f,[0.1,0.14,0.82,0.36]); s=cnt[(cnt.index>=0.2)&(cnt.index<=2.1)]; a.bar(s.index,s.values,width=0.008,color=NAVY)
a.set_xlabel("carat",fontsize=14); a.set_ylabel("diamonds",fontsize=14); save(f,"card1_question")
f=card(2,"Method and equations","Heaping ratio, then the price gap at a threshold.")
def H(y_,s): T(f,65,y_,s,19.5,OR,"bold")
H(265,"Heaping ratio at a round weight T")
T(f,65,350,r"$\rho_T=\frac{n_T}{\bar n_T},\quad \mathrm{SE}(\log\rho_T)\approx\sqrt{\frac{1}{n_T}+\frac{1}{12\,\bar n_T}}$",24)
H(450,"Local regression of log price within bandwidth h")
T(f,65,540,r"$\log p_i=\alpha+\tau\,\mathbf{1}[c_i\geq T]+\beta_1(c_i-T)+\beta_2(c_i-T)\mathbf{1}[c_i\geq T]+\gamma^{\top}z_i$",19.5)
H(635,"Jump in percent, with cut, colour and clarity as controls")
T(f,65,715,r"$\mathrm{jump}=e^{\hat\tau}-1$",25)
H(800,"Robust standard errors")
T(f,65,880,r"$\hat V=(X^{\top}X)^{-1}\left(\sum_i\hat\varepsilon_i^2x_ix_i^{\top}\right)(X^{\top}X)^{-1}\frac{n}{n-k}$",22)
T(f,65,965,"Checks: placebo thresholds, a donut, no controls, 1,000 bootstrap resamples.",17)
save(f,"card2_equations")
f=card(3,"Heaps at round weights, a step at 1.00","Left: diamonds per hundredth of a carat. Right: median price.")
w=d[np.abs(d.carat-1.0)<=0.1]; g=w.groupby(w.c2).size(); p=w.groupby(w.c2).price.median()
a=axes(f,[0.09,0.2,0.38,0.55]); a.bar(g.index,g.values,width=0.008,color=NAVY); a.axvline(1.0,color=OR,lw=1.5); a.set_xlabel("carat",fontsize=14); a.set_ylabel("diamonds",fontsize=14); a.set_xticks([0.9,1.0,1.1])
b=axes(f,[0.57,0.2,0.38,0.55]); b.plot(p.index,p.values,"o-",color=NAVY,ms=4); b.axvline(1.0,color=OR,lw=1.5); b.set_xlabel("carat",fontsize=14); b.set_ylabel("median price (USD)",fontsize=14); b.set_xticks([0.9,1.0,1.1])
T(f,65,965,"Counts spike at 0.90, 1.00 and 1.01 ct. Median price steps up near 1.00.",17)
save(f,"card3_chart")
f=card(4,"Results","Heaps are large. The price step is real at 0.50, small and fragile at 1.00.")
rows=[("Heaping ratio at 1.00 ct (95% interval 3.40 to 3.81)","3.60"),("Heaping ratio at 0.70 ct / at 0.30 ct","6.49 / 3.59"),("Price jump at 0.50 ct, h = 0.10 (11.7 to 15.3)","13.5%"),("Price jump at 1.00 ct, h = 0.10 (bootstrap 2.4 to 6.8)","4.6%"),("Price jump at 1.00 ct, h = 0.05 (-7.0 to 2.4)","-2.4%"),("Price jump at 1.50 ct, h = 0.10 (-2.8 to 7.4)","2.2%"),("Placebos 0.6, 0.8, 1.3, 1.7, 1.8 (1.2 gave 3.3%)","within 0.4%")]
for i,(lab,v) in enumerate(rows):
    T(f,65,270+56*i,lab,17.5); T(f,1015,270+56*i,v,19,NAVY,"bold","right")
T(f,65,700,"Without clarity, colour and cut controls the 1.00 ct gap is 38%.",18,OR,"bold")
T(f,65,805,"Limits: one retailer's listings. Sellers may steer stones to round\nweights, so the gaps are descriptions, not the effect of the label.\nThe 1.00 ct estimate changes sign with the bandwidth.",16,GREY)
T(f,65,935,"github.com/Dionlucil/diamonds-carat-heaping",23,NAVY,"bold")
save(f,"card4_results")
fg,ax=plt.subplots(1,2,figsize=(11,4)); ax[0].bar(s.index,s.values,width=0.008); ax[0].set_xlabel("carat"); ax[0].set_ylabel("diamonds"); ax[1].plot(p.index,p.values,"o-"); ax[1].set_xlabel("carat"); ax[1].set_ylabel("median price (USD)"); fg.savefig("figures/heaping_and_price.png",dpi=120,bbox_inches="tight")
