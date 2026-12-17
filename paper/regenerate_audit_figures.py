from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import fitz
from PIL import Image, ImageDraw, ImageFont, ImageChops

OUT = Path(__file__).parent / "figures"
mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.03,
})

BLUE = "#0b4f7a"
LIGHT = "#edf6fc"
ORANGE = "#fff0df"
GREEN = "#e7f7f1"


def box(ax, xy, wh, title, items, rq, letter=None):
    x, y = xy
    w, h = wh
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.012,rounding_size=0.02",
                 fc="white", ec=BLUE, lw=1.5))
    if letter:
        ax.text(x + .025*w, y + h - .13*h, letter, ha="center", va="center",
                weight="bold", color=BLUE,
                bbox=dict(boxstyle="circle,pad=.22", fc=LIGHT, ec=BLUE, lw=1))
        tx = x + .07*w
    else:
        tx = x + .035*w
    ax.text(tx, y + h - .11*h, title, va="center", weight="bold", fontsize=11.5)
    ax.text(tx, y + h - .22*h, rq, va="center", weight="bold", color=BLUE, fontsize=9)
    start = y + h - .35*h
    step = .13*h if len(items) <= 3 else .105*h
    for i, item in enumerate(items):
        yy = start - i*step
        ax.plot([x+.035*w, x+.965*w], [yy+.035*h, yy+.035*h], color="#9bc8e8", lw=.65)
        ax.text(x+.045*w, yy, item, va="center", fontsize=8.6)
    ax.text(x+.045*w, y+.06*h, "Rating D / P / N–NR", va="center", weight="bold",
            fontsize=8.8, bbox=dict(boxstyle="round,pad=.25", fc=LIGHT, ec="#8dc5e8", lw=.8))


def figure4():
    fig, ax = plt.subplots(figsize=(14, 6.7))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    box(ax, (.015,.60),(.31,.37), "Runtime compression",
        ["Compression technique", "Compression target", "Adaptation signal"], "RQ1", "A")
    box(ax, (.345,.60),(.31,.37), "Model-mismatch convergence",
        ["Aggregation rule", "Aggregation locus and timing", "Convergence evidence"], "RQ2", "B")
    box(ax, (.675,.60),(.31,.37), "Contribution-integrity verification",
        ["Threat type", "Defense mechanism", "Security evidence"], "RQ3", "C")
    box(ax, (.04,.07),(.44,.43), "Operation-specific verification cost",
        ["Blockchain role", "Ledger platform", "Consensus mechanism", "Verified object", "Overhead reporting"], "RQ4", "D")
    box(ax, (.52,.07),(.44,.43), "Hardware evaluation",
        ["Evaluation setting", "Device class", "Device role and measurement", "Application domain and data", "Heterogeneity evaluated"], "RQ5", "E")
    ax.add_patch(FancyBboxPatch((.35,.515),.30,.06, boxstyle="round,pad=.01,rounding_size=.015",
                               fc=LIGHT, ec=BLUE, lw=1.3))
    ax.text(.50,.545,"RQ6 · Capability co-occurrence",ha="center",va="center",weight="bold",fontsize=11)
    for a,b in [((.17,.60),(.39,.575)),((.50,.60),(.50,.575)),((.83,.60),(.61,.575)),((.26,.50),(.42,.515)),((.74,.50),(.58,.515))]:
        ax.plot([a[0],b[0]],[a[1],b[1]],color=BLUE,lw=1.2,zorder=-1)
    ax.text(.5,.015,"D: Demonstrated     P: Partially demonstrated     N–NR: Not demonstrated/reported",
            ha="center",va="bottom",fontsize=8.2,weight="bold")
    fig.savefig(OUT/"Figure_4_Capability_Assessment_DPNNR_No_Icons.png", dpi=600)
    plt.close(fig)


def flow_box(ax, x, y, w, h, text, fc):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.012,rounding_size=.018",fc=fc,ec="#78a9c8",lw=1.0))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",weight="bold",fontsize=10)


def figure5():
    fig, ax = plt.subplots(figsize=(9.2, 6.7))
    ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.5,.965,"PRISMA 2020 Study Selection",ha="center",va="top",fontsize=18,weight="bold")
    left_x,right_x,w,h=.08,.63,.43,.125
    ys=[.77,.57,.37,.19,.03]
    left=["Records identified\nn = 4,475\nDatabase searches",
          "Records screened\nn = 3,117",
          "Full-text entries retrieved\nn = 323",
          "Distinct reports assessed\nn = 321",
          "Studies included\nn = 290"]
    right=["Duplicates removed\nn = 1,358\nZotero 1,346 · Rayyan 12",
           "Records excluded\nn = 2,794\nTitle 715 · Abstract 2,071 · Reconciliation 8",
           "Duplicate full-text entries\nn = 2",
           "Full-text exclusions\nn = 31\nAD 22 · EV 7 · TS 1 · NP 1"]
    for i,y in enumerate(ys):
        flow_box(ax,left_x,y,w,h,left[i],GREEN if i==4 else LIGHT)
        if i<4:
            flow_box(ax,right_x,y,.32,h,right[i],ORANGE)
            ax.annotate("",xy=(right_x,y+h/2),xytext=(left_x+w,y+h/2),arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#9b5715"))
        if i<4:
            ax.annotate("",xy=(left_x+w/2,ys[i+1]+h),xytext=(left_x+w/2,y),arrowprops=dict(arrowstyle="-|>",lw=1.1,color=BLUE))
    fig.savefig(OUT/"Figure_5_PRISMA_Study_Selection_290.png", dpi=600)
    plt.close(fig)


def preserve_pdf_as_tight_png(source, destination, zoom=6):
    """Preserve the original artwork exactly while embedding no PDF fonts."""
    doc = fitz.open(OUT / source)
    pix = doc[0].get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    bg = Image.new("RGB", im.size, "white")
    bbox = ImageChops.difference(im, bg).getbbox()
    if bbox:
        pad = 18
        bbox = (max(0,bbox[0]-pad), max(0,bbox[1]-pad),
                min(im.width,bbox[2]+pad), min(im.height,bbox[3]+pad))
        im = im.crop(bbox)
    im.save(OUT / destination, optimize=True)


def figure5_preserve_icons():
    """Change only the reconciled numbers; retain every original PRISMA pictogram."""
    im = Image.open(OUT / "Figure_5_PRISMA_Study_Selection_Corrected.png").convert("RGB")
    d = ImageDraw.Draw(im)
    serif_bold = "C:/Windows/Fonts/timesbd.ttf"
    serif = "C:/Windows/Fonts/times.ttf"
    fb = lambda n: ImageFont.truetype(serif_bold, n)
    fr = lambda n: ImageFont.truetype(serif, n)

    # Rewrite only the text area of the full-text-exclusion box, retaining its left icon.
    exclusion_fill = (254, 238, 215)
    d.rectangle((1040, 700, 1450, 820), fill=exclusion_fill)
    lines=[("Full-text exclusions",fb(30)),("n = 31",fb(39)),("AD 22 · EV 7 · TS 1 · NP 1",fr(24))]
    ys=[704,744,794]
    for (txt,font),y in zip(lines,ys):
        bb=d.textbbox((0,0),txt,font=font); d.text((1245-(bb[2]-bb[0])/2,y),txt,font=font,fill="#111827")

    # Change only the old 291 count; preserve the original heading and pictograms.
    for y in range(955, 1002):
        d.line((485, y, 725, y), fill=im.getpixel((820, y)))
    txt="n = 290"; font=fb(39); bb=d.textbbox((0,0),txt,font=font)
    d.text((605-(bb[2]-bb[0])/2,955),txt,font=font,fill="#111827")
    im.save(OUT / "Figure_5_PRISMA_Study_Selection_290_Preserved_Icons.png", optimize=True)


def stacked_bar():
    labels=["A: Live-resource compression","B: Mismatch convergence","C: Contribution integrity","D: Verification cost","E: Physical multi-tier evaluation"]
    D=np.array([0,1,34,3,5]); P=np.array([1,57,12,79,46]); N=np.array([289,232,244,208,239])
    y=np.arange(5)
    fig,ax=plt.subplots(figsize=(7.0,3.7))
    ax.barh(y,D/290*100,color="#234f6d",label="Demonstrated",edgecolor="#234f6d")
    ax.barh(y,P/290*100,left=D/290*100,color="#efb84f",label="Partially demonstrated",edgecolor="#d5a23f")
    ax.barh(y,N/290*100,left=(D+P)/290*100,color="#dce6ed",label="Not demonstrated/reported",edgecolor="#517491")
    for i in range(5):
        for val,left in [(D[i],0),(P[i],D[i]),(N[i],D[i]+P[i])]:
            pct=val/290*100
            if pct>=7: ax.text((left+val/2)/290*100,i,f"{val} ({pct:.1f}%)",ha="center",va="center",fontsize=7.5,weight='bold',color="#17354a")
            elif val: ax.text((left+val/2)/290*100,i-.31,f"{val} ({pct:.1f}%)",ha='center',fontsize=7.0,weight='bold',color="#17354a")
    ax.set_yticks(y,labels); ax.invert_yaxis(); ax.set_xlim(0,100); ax.set_xlabel("Share of included studies (n = 290)")
    ax.set_xticks(np.arange(0,101,20),[f"{v}%" for v in range(0,101,20)])
    ax.legend(ncol=3,loc="lower center",bbox_to_anchor=(.5,1.0),frameon=False,fontsize=8)
    ax.grid(axis='x',alpha=.25); ax.set_axisbelow(True)
    ax.spines[['top','right']].set_visible(False)
    fig.savefig(OUT/"Figure_7_Capability_Coverage_290.pdf")
    plt.close(fig)


def years():
    years=[2022,2023,2024,2025,2026]; vals=[9,27,63,110,81]
    fig,ax=plt.subplots(figsize=(6.4,3.1)); bars=ax.bar(years,vals,color=["#9ecae1","#6baed6","#4292c6","#2171b5","#6baed6"])
    ax.bar_label(bars,padding=2,fontsize=9); ax.set_ylabel("Included studies"); ax.set_ylim(0,122); ax.set_xticks(years)
    ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',alpha=.2)
    fig.savefig(OUT/"Figure_11_Publication_Year_Distribution_290.pdf"); plt.close(fig)


def years_preserve_pictograms():
    years=[2022,2023,2024,2025,2026]; vals=[9,27,63,110,81]
    colors=["#8cb6d0","#dca43c","#2d8c89","#294c6e","#6c8ba8"]
    fig,ax=plt.subplots(figsize=(7.2,4.1)); ax.axis('equal'); ax.axis('off')
    ax.pie(vals,colors=colors,startangle=105,counterclock=False,wedgeprops=dict(width=.34,edgecolor='white'))
    ax.text(0,0,"n = 290",ha='center',va='center',fontsize=18,weight='bold')
    labels=[(2022,9,"3.10%",(-1.65,.82),LIGHT),(2023,27,"9.31%",(.88,.88),ORANGE),
            (2024,63,"21.72%",(.88,.35),GREEN),(2025,110,"37.93%",(.88,-.83),LIGHT),
            (2026,81,"27.93%",(-1.65,-.52),"#edf1f4")]
    for yr,v,pct,(x,y),fc in labels:
        ax.add_patch(FancyBboxPatch((x,y),.78,.34,boxstyle='round,pad=.025,rounding_size=.05',fc=fc,ec='none'))
        # Calendar pictogram retained for each year label.
        ax.add_patch(plt.Rectangle((x+.045,y+.205),.09,.085,fc='white',ec=BLUE,lw=1))
        ax.plot([x+.045,x+.135],[y+.265,y+.265],color=BLUE,lw=1)
        ax.plot([x+.065,x+.065],[y+.29,y+.31],color=BLUE,lw=1.2)
        ax.plot([x+.115,x+.115],[y+.29,y+.31],color=BLUE,lw=1.2)
        ax.text(x+.17,y+.245,f"{yr}" + (" (partial)" if yr==2026 else ""),ha='left',va='center',weight='bold',fontsize=9)
        ax.text(x+.17,y+.105,f"{v} studies ({pct})",ha='left',va='center',fontsize=7.6)
    ax.set_xlim(-1.8,1.8); ax.set_ylim(-1.25,1.3)
    fig.savefig(OUT/"Figure_11_Publication_Year_Distribution_290_Preserved_Icons.pdf"); plt.close(fig)


def overlap():
    fig,ax=plt.subplots(figsize=(6.2,2.4)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
    ax.add_patch(plt.Circle((.42,.52),.27,fc="#7fcdbb",ec="#16836b",alpha=.72))
    ax.add_patch(plt.Circle((.58,.52),.27,fc="#80b1d3",ec="#276b91",alpha=.72))
    ax.text(.29,.52,"C\nContribution\nintegrity",ha='center',va='center',weight='bold',fontsize=9)
    ax.text(.71,.52,"D\nVerification\ncost",ha='center',va='center',weight='bold',fontsize=9)
    ax.text(.5,.52,"3",ha='center',va='center',weight='bold',fontsize=18)
    ax.text(.5,.10,"Only observed Demonstrated–Demonstrated overlap",ha='center',fontsize=8.5)
    fig.savefig(OUT/"Figure_12_Observed_Capability_Overlaps_290.pdf"); plt.close(fig)


def paper_structure():
    fig, ax = plt.subplots(figsize=(11, 3.3)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
    sections=["Introduction","Background","Method","Results","Discussion /\nOpen issues","Limitations","Conclusion"]
    xs=np.linspace(.07,.93,len(sections))
    for i,(x,s) in enumerate(zip(xs,sections)):
        ax.add_patch(FancyBboxPatch((x-.06,.66),.12,.18,boxstyle="round,pad=.01",fc=LIGHT,ec=BLUE,lw=1.1))
        ax.text(x,.75,s,ha='center',va='center',weight='bold',fontsize=8)
        if i<len(xs)-1: ax.annotate('',xy=(xs[i+1]-.062,.75),xytext=(x+.062,.75),arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=1))
    stages=["Planning","Search","Screening","Extraction","Assessment","Synthesis","Research agenda"]
    for i,(x,s) in enumerate(zip(xs,stages)):
        ax.add_patch(FancyBboxPatch((x-.06,.18),.12,.18,boxstyle="round,pad=.01",fc=GREEN,ec="#2a8c79",lw=1.1))
        ax.text(x,.27,s,ha='center',va='center',weight='bold',fontsize=8)
        if i<len(xs)-1: ax.annotate('',xy=(xs[i+1]-.062,.27),xytext=(x+.062,.27),arrowprops=dict(arrowstyle='-|>',color="#2a8c79",lw=1))
    ax.text(.015,.75,"Paper",rotation=90,va='center',weight='bold',color=BLUE)
    ax.text(.015,.27,"Review",rotation=90,va='center',weight='bold',color="#2a8c79")
    fig.savefig(OUT/"Figure_1_Paper_Structure_Embedded.pdf"); plt.close(fig)


def architecture():
    fig,ax=plt.subplots(figsize=(7.2,4.1)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
    nodes=[(.10,.70,"Heterogeneous\ndevices","e"),(.31,.70,"Measured\nresources",""),(.52,.70,"Compression","a"),(.75,.70,"Local update",""),
           (.75,.30,"Aggregation","b"),(.52,.30,"Contribution\nclaim","c"),(.29,.30,"Blockchain\nverification","d"),(.09,.30,"Accepted\nglobal update","")]
    for x,y,t,l in nodes:
        ax.add_patch(FancyBboxPatch((x-.075,y-.09),.15,.18,boxstyle='round,pad=.01',fc=LIGHT,ec=BLUE,lw=1.2))
        ax.text(x,y,t,ha='center',va='center',weight='bold',fontsize=8.5)
        if l: ax.text(x-.065,y+.08,l,ha='center',va='center',color=BLUE,weight='bold',bbox=dict(boxstyle='circle,pad=.15',fc='white',ec=BLUE))
    order=list(range(4))+[4,5,6,7]
    for i in range(len(order)-1):
        x1,y1,_,_=nodes[order[i]]; x2,y2,_,_=nodes[order[i+1]]
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=1.1,connectionstyle='arc3,rad=0'))
    ax.annotate('next round',xy=(.10,.61),xytext=(.09,.39),ha='center',fontsize=7.5,arrowprops=dict(arrowstyle='-|>',color='#2a8c79',lw=1.1))
    fig.savefig(OUT/"Figure_3_Architecture_Embedded.pdf"); plt.close(fig)


def verification_heatmap():
    rows=["ID 97","ID 98","ID 121","ID 188","ID 293","ID 296","ID 299","ID 330"]
    cols=["Scaling\nvariable","Proof\ngeneration","Proof\nchecking","Gas","Storage","Finality","Total round\ncost"]
    # Values transcribed from the reconciled operation-specific evidence table.
    vals=np.array([
      ["D","NR","D","NR","P","NR","NR"],
      ["D","NR","D","NR","P","NR","NR"],
      ["P","D","P","P","P","NR","NR"],
      ["P","P","D","P","P","NR","NR"],
      ["P","NR","NR","P","NR","NR","NR"],
      ["P","NR","NR","NR","NR","NR","P"],
      ["NR","NR","NR","D","NR","P","NR"],
      ["D","D","D","D","P","NR","D"],
    ],dtype=object)
    colors={"D":"#1b9e77","P":"#e6ab02","NR":"#eeeeee"}
    fig,ax=plt.subplots(figsize=(7.1,4.0)); ax.set_xlim(0,7); ax.set_ylim(0,8); ax.invert_yaxis()
    for i in range(8):
        for j in range(7):
            ax.add_patch(plt.Rectangle((j,i),1,1,fc=colors[vals[i,j]],ec='white',lw=1.2))
            ax.text(j+.5,i+.5,vals[i,j],ha='center',va='center',weight='bold',fontsize=8)
    ax.set_xticks(np.arange(7)+.5,cols); ax.xaxis.tick_top(); ax.tick_params(axis='x',length=0,labelsize=7)
    ax.set_yticks(np.arange(8)+.5,rows); ax.tick_params(axis='y',length=0,labelsize=8)
    for s in ax.spines.values(): s.set_visible(False)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(fc=colors[k],label={"D":"Demonstrated","P":"Partially demonstrated","NR":"Not reported"}[k]) for k in ["D","P","NR"]],ncol=3,loc='upper center',bbox_to_anchor=(.5,-.04),frameon=False,fontsize=8)
    fig.savefig(OUT/"Figure_9_Verification_Evidence_Heat_Map_Vector.pdf"); plt.close(fig)


def hardware_roles():
    fig,ax=plt.subplots(figsize=(7.0,4.0)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
    tiers=[("4","Workstation / cloud","HPC aggregator + desktop miners [283]\nCloud VM: authentication [66]","Aggregation · validation"),
           ("3","Embedded GPUs","Jetson learners [10, 179]\nJetson Nano: inference [113]","Training · inference"),
           ("2","Single-board computers","Raspberry Pi learners [10, 177]\nPi 4: signature verification [70]","Training · validation"),
           ("1","Microcontrollers","ESP32: quantized inference [113]\nArduino: simulated authentication [66]","Inference · simulation")]
    for i,(n,title,examples,roles) in enumerate(tiers):
        y=.82-i*.22
        ax.add_patch(FancyBboxPatch((.05,y-.08),.90,.16,boxstyle='round,pad=.012',fc=LIGHT if i%2==0 else GREEN,ec=BLUE,lw=1.1))
        ax.text(.09,y,n,ha='center',va='center',fontsize=15,weight='bold',color=BLUE)
        ax.text(.16,y+.035,title,ha='left',va='center',weight='bold',fontsize=10)
        ax.text(.16,y-.035,examples,ha='left',va='center',fontsize=7.5)
        ax.text(.89,y,roles,ha='right',va='center',fontsize=8,weight='bold',color=BLUE)
    fig.savefig(OUT/"Figure_10_Hardware_Tiers_and_Roles_Embedded.pdf"); plt.close(fig)


if __name__ == "__main__":
    # Figure 4 is the only figure for which pictogram removal was requested.
    figure4()
    stacked_bar()
    preserve_pdf_as_tight_png("Figure_1_Paper_Structure_Upgraded.pdf", "Figure_1_Paper_Structure_Preserved_Icons.png")
    preserve_pdf_as_tight_png("Figure_3_Architecture_Upgraded.pdf", "Figure_3_Architecture_Preserved_Icons.png")
    preserve_pdf_as_tight_png("Figure_9_Verification_Evidence_Heat_Map_Corrected.pdf", "Figure_9_Verification_Evidence_Preserved.png")
    preserve_pdf_as_tight_png("Figure_10_Hardware_Tiers_and_Roles_Upgraded.pdf", "Figure_10_Hardware_Tiers_and_Roles_Preserved_Icons.png")
    preserve_pdf_as_tight_png("Figure_12_Observed_Capability_Overlaps_Corrected.pdf", "Figure_12_Observed_Capability_Overlaps_Preserved.png")
    figure5_preserve_icons()
    years_preserve_pictograms()
