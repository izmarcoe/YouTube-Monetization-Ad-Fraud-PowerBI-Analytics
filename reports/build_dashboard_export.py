"""Build the four-page portfolio dashboard export from the dated CSV snapshot."""
from pathlib import Path
import csv
from collections import defaultdict, Counter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "backup" / "2026-12-14"
OUT = ROOT / "reports" / "YouTube Monetization & Ad Fraud Analytics.pdf"
W, H = 1476, 846
BG = HexColor("#F4F7FB"); INK = HexColor("#14243A"); MUTED = HexColor("#718096")
BLUE = HexColor("#3668F5"); TEAL = HexColor("#12B8A6"); RED = HexColor("#F06464")
LINE = HexColor("#E2E8F0"); CARD = white; PALE = HexColor("#EAF0FF")
CATS = {1:"Film & Animation", 2:"Autos & Vehicles", 10:"Music", 15:"Pets & Animals", 17:"Sports", 20:"Gaming", 22:"People & Blogs", 23:"Comedy", 24:"Entertainment", 25:"News & Politics", 26:"Howto & Style", 27:"Education", 28:"Science & Tech"}

def read(name):
    with (DATA/name).open(encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))
videos=read("SILVER.CLEAN_YOUTUBE_METRICS.csv")
payouts=read("GOLD.DAILY_CREATOR_PAYOUTS.csv")
clean=read("SILVER.CLEAN_AD_CLICKS.csv")
flagged=read("SILVER.FRAUD_QUARANTINE.csv")
events=clean + flagged
views=sum(int(x['VIEW_COUNT']) for x in videos)
likes=sum(int(x['LIKE_COUNT']) for x in videos); comments=sum(int(x['COMMENT_COUNT']) for x in videos)
eng=(likes+comments)/views*100
pay=sum(float(x['ESTIMATED_PAYOUT_USD']) for x in payouts)
blocked=sum(float(x['AD_COST_USD']) for x in flagged)
rate=len(flagged)/len(events)*100

def money(v): return f"${v:,.0f}"
def kpi(c,x,y,w,label,value,sub=""):
    c.setFillColor(CARD); c.roundRect(x,y,w,96,12,fill=1,stroke=0)
    c.setFillColor(BLUE); c.roundRect(x,y+90,w,6,3,fill=1,stroke=0)
    c.setFillColor(MUTED); c.setFont("Helvetica-Bold",10); c.drawString(x+18,y+68,label.upper())
    c.setFillColor(INK); c.setFont("Helvetica-Bold",25); c.drawString(x+18,y+35,value)
    if sub:
        c.setFillColor(MUTED); c.setFont("Helvetica",9); c.drawString(x+18,y+15,sub)

def base(c, page, title, subtitle):
    c.setFillColor(BG); c.rect(0,0,W,H,fill=1,stroke=0)
    c.setFillColor(INK); c.setFont("Helvetica-Bold",25); c.drawString(54,H-55,title)
    c.setFillColor(MUTED); c.setFont("Helvetica",11); c.drawString(54,H-77,subtitle)
    c.setFillColor(BLUE); c.roundRect(W-257,H-69,203,28,14,fill=1,stroke=0)
    c.setFillColor(white); c.setFont("Helvetica-Bold",9); c.drawCentredString(W-155,H-59,"SNAPSHOT  ·  07 DEC 2026")
    c.setStrokeColor(LINE); c.line(54,36,W-54,36)
    c.setFillColor(MUTED); c.setFont("Helvetica",8); c.drawString(54,20,"YOUTUBE MONETIZATION  /  AD FRAUD  ·  SNAPSHOT ANALYSIS")
    c.drawRightString(W-54,20,f"{page}  /  4")

def panel(c,x,y,w,h,title,desc=""):
    c.setFillColor(CARD); c.roundRect(x,y,w,h,12,fill=1,stroke=0)
    c.setFillColor(INK); c.setFont("Helvetica-Bold",12); c.drawString(x+18,y+h-27,title)
    if desc:
        c.setFillColor(MUTED); c.setFont("Helvetica",9); c.drawString(x+18,y+h-44,desc)

def hbars(c, rows, x, y, w, row_h=27, color=BLUE, fmt=None):
    if not rows:return
    maxv=max(v for _,v in rows) or 1
    for i,(label,val) in enumerate(rows):
        yy=y-i*row_h
        c.setFillColor(MUTED); c.setFont("Helvetica",9); c.drawRightString(x+205,yy+4,label[:34])
        bx=x+220; bw=w-270
        c.setFillColor(LINE); c.roundRect(bx,yy,bw,10,5,fill=1,stroke=0)
        c.setFillColor(color); c.roundRect(bx,yy,max(4,bw*val/maxv),10,5,fill=1,stroke=0)
        c.setFillColor(INK); c.setFont("Helvetica-Bold",9); c.drawRightString(x+w,yy+2,fmt(val) if fmt else f"{val:,.0f}")

c=canvas.Canvas(str(OUT),pagesize=(W,H))

# 1 — overview
base(c,1,"Executive overview","Reach and traffic quality across the December 7 snapshot")
for i,(label,value,sub) in enumerate([("Total views",f"{views/1e6:.1f}M","48 videos · cumulative views"),("Engagement",f"{eng:.2f}%","likes + comments / views"),("Modeled payout",f"${pay/1000:,.1f}K","$3.50 RPM · snapshot estimate"),("Flagged traffic",f"{rate:.2f}%",f"{len(flagged):,} of {len(events):,} events")]): kpi(c,54+i*342,683,320,label,value,sub)
panel(c,54,365,665,286,"Channel payout leaders","Estimated cumulative payout · top 10 channels")
tops=sorted(payouts,key=lambda r:float(r['ESTIMATED_PAYOUT_USD']),reverse=True)[:10]
hbars(c,[(r['CHANNEL_TITLE'],float(r['ESTIMATED_PAYOUT_USD'])) for r in tops],75,584,620,23,BLUE,lambda v:f"${v/1000:.1f}K")
panel(c,741,365,681,286,"Event quality","Flagged share by event type · counts shown for context")
ev=defaultdict(lambda:[0,0])
for r in events: ev[r['EVENT_TYPE']][0]+=1; ev[r['EVENT_TYPE']][1]+=r in flagged
hbars(c,[(f"{k}  ·  {v[1]}/{v[0]} flagged",v[1]/v[0]*100) for k,v in sorted(ev.items())],762,584,637,54,RED,lambda v:f"{v:.1f}%")
panel(c,54,70,1368,260,"What stands out","A snapshot, not a growth trend")
c.setFillColor(INK); c.setFont("Helvetica-Bold",15); c.drawString(80,275,"2.01%")
c.setFillColor(MUTED); c.setFont("Helvetica",10); c.drawString(80,255,"overall video engagement")
c.setFillColor(INK); c.setFont("Helvetica-Bold",15); c.drawString(390,275,"36.55%")
c.setFillColor(MUTED); c.setFont("Helvetica",10); c.drawString(390,255,"click events flagged · 144 of 394")
c.setFillColor(INK); c.setFont("Helvetica-Bold",15); c.drawString(740,275,"$29.47")
c.setFillColor(MUTED); c.setFont("Helvetica",10); c.drawString(740,255,"simulated cost blocked")
c.setFillColor(MUTED); c.setFont("Helvetica",10)
for i,line in enumerate(["Views are cumulative counts from one observation date. Payout is an estimate at $3.50 per 1,000 views.","Ad events are simulated and cover about 99 minutes. Fraud rates describe this simulation, not real-world prevalence."]): c.drawString(80,208-i*20,line)
c.showPage()

# 2 — creators
base(c,2,"Creator monetization","Compare modeled creator payouts, reach and engagement")
for i,(label,value,sub) in enumerate([("Creators",f"{len(payouts)}","one payout row per channel"),("Estimated payout",f"${pay/1000:,.1f}K","cumulative snapshot estimate"),("Views",f"{views/1e6:.1f}M","across 48 videos"),("Engagement",f"{eng:.2f}%","likes + comments / views")]): kpi(c,54+i*342,683,320,label,value,sub)
panel(c,54,90,820,555,"Top creators by modeled payout","Ranked by estimated USD · payout is not actual income")
hbars(c,[(r['CHANNEL_TITLE'],float(r['ESTIMATED_PAYOUT_USD'])) for r in tops],76,578,772,43,BLUE,lambda v:f"${v:,.0f}")
panel(c,898,90,524,555,"Creator snapshot","Top 8 · reach and engagement")
c.setFillColor(MUTED); c.setFont("Helvetica-Bold",8)
for x,t in [(920,"CHANNEL"),(1220,"VIEWS"),(1360,"ENG.")]: c.drawString(x,592,t)
for i,r in enumerate(tops[:8]):
    yy=559-i*53
    c.setStrokeColor(LINE); c.line(920,yy-14,1398,yy-14)
    c.setFillColor(INK); c.setFont("Helvetica-Bold",9); c.drawString(920,yy,r['CHANNEL_TITLE'][:27])
    c.setFillColor(MUTED); c.setFont("Helvetica",9); c.drawRightString(1220,yy,f"{int(r['VERIFIED_VIEWS']):,}")
    c.setFillColor(BLUE); c.setFont("Helvetica-Bold",9); c.drawRightString(1360,yy,f"{float(r['ENGAGEMENT_RATE_PCT']):.2f}%")
c.setFillColor(MUTED); c.setFont("Helvetica",9); c.drawString(920,117,"Payouts follow channel and category filters.")
c.showPage()

# 3 — fraud
base(c,3,"Ad fraud analytics","Prioritize simulated events by volume, rate and blocked cost")
for i,(label,value,sub) in enumerate([("Events",f"{len(events):,}","verified + quarantined"),("Flagged",f"{len(flagged):,}","routed to quarantine"),("Flagged share",f"{rate:.2f}%","218 of 2,000 events"),("Blocked cost",f"${blocked:.2f}","simulated ad spend")]): kpi(c,54+i*342,683,320,label,value,sub)
panel(c,54,360,660,287,"Flag reasons","Quarantined event count by rule")
reason=Counter(r['FRAUD_REASON'] for r in flagged)
hbars(c,[(k.replace('_',' ').title(),v) for k,v in reason.most_common()],74,573,616,48,RED)
panel(c,738,360,684,287,"Flag rate by event type","Flagged events / all events of that type")
for i,(kind,(total,fl)) in enumerate(sorted(ev.items(),key=lambda kv:kv[1][1]/kv[1][0],reverse=True)):
    yy=573-i*55; pct=fl/total*100
    c.setFillColor(INK); c.setFont("Helvetica-Bold",10); c.drawString(762,yy,kind.title())
    c.setFillColor(MUTED); c.setFont("Helvetica",9); c.drawString(875,yy,f"{fl} / {total} flagged")
    c.setFillColor(LINE); c.roundRect(1040,yy,275,12,6,fill=1,stroke=0)
    c.setFillColor(RED); c.roundRect(1040,yy,275*pct/40,12,6,fill=1,stroke=0)
    c.setFillColor(INK); c.setFont("Helvetica-Bold",10); c.drawRightString(1388,yy+1,f"{pct:.2f}%")
panel(c,54,70,1368,252,"Review notes","Simulation context")
for i,line in enumerate(["Clicks have the highest flagged rate: 144 of 394 (36.55%). The simulation includes a click-specific fast-click rule.","The four rules cover bot user agents, fast clicks, IP flooding and watch-time overflow.","Use counts with rates when comparing event types. A rate alone can hide very different sample sizes."]):
    c.setFillColor(BLUE); c.circle(83,256-i*38,4,fill=1,stroke=0); c.setFillColor(INK); c.setFont("Helvetica",11); c.drawString(100,252-i*38,line)
c.showPage()

# 4 — video performance
base(c,4,"Video performance","Find high-reach videos and compare engagement")
for i,(label,value,sub) in enumerate([("Videos",f"{len(videos)}","one current row per video"),("Total views",f"{views/1e6:.1f}M","cumulative snapshot views"),("Engagements",f"{(likes+comments)/1e6:.2f}M","likes + comments"),("Engagement rate",f"{eng:.2f}%","summed counts ratio")]): kpi(c,54+i*342,683,320,label,value,sub)
panel(c,54,90,810,555,"Highest-reach videos","Top 10 by cumulative views")
topv=sorted(videos,key=lambda r:int(r['VIEW_COUNT']),reverse=True)[:10]
hbars(c,[(r['TITLE'],int(r['VIEW_COUNT'])) for r in topv],76,578,762,43,BLUE,lambda v:f"{v/1e6:.1f}M")
panel(c,888,90,534,555,"Video detail","Top 8 by views · engagement rate")
c.setFillColor(MUTED); c.setFont("Helvetica-Bold",8)
for x,t in [(910,"VIDEO / CHANNEL"),(1274,"VIEWS"),(1388,"ENG.")]: c.drawString(x,592,t)
for i,r in enumerate(topv[:8]):
    yy=559-i*53; v=int(r['VIEW_COUNT']); e=(int(r['LIKE_COUNT'])+int(r['COMMENT_COUNT']))/v*100 if v else 0
    c.setStrokeColor(LINE); c.line(910,yy-14,1400,yy-14)
    c.setFillColor(INK); c.setFont("Helvetica-Bold",8); c.drawString(910,yy,r['TITLE'][:49])
    c.setFillColor(MUTED); c.setFont("Helvetica",8); c.drawString(910,yy-12,r['CHANNEL_TITLE'][:30])
    c.drawRightString(1274,yy,f"{v:,}"); c.setFillColor(BLUE); c.setFont("Helvetica-Bold",8); c.drawRightString(1388,yy,f"{e:.2f}%")
c.setFillColor(MUTED); c.setFont("Helvetica",9); c.drawString(910,117,"Video filters apply to event detail.")
c.save()
print(OUT)
