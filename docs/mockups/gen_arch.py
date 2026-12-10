import html
E=html.escape
els_bg=[];arrows=[];cards=[];labels=[]
mk=[1]
MONO="font-family: 'IBM Plex Mono', ui-monospace, monospace"
MUTED="#A6A6A6"
def region(x,y,w,h,name,style="dashed"):
    els_bg.append(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; border: 1px {style} #8C8C8C"></div>')
    labels.append(f'<div style="position: absolute; left: {x+16}px; top: {y+10}px; {MONO}; font-size: 12px; line-height: 16px; font-weight: 500; letter-spacing: 0.08em; color: #FFFFFF">{E(name)}</div>')
def card(x,y,w,h,title,sub,kind="normal"):
    if kind=="slab": st="background: #FFFFFF; color: #0A0A0A; border: 6px double #0A0A0A"; sc="#595959"
    elif kind=="fail": st="background: #FFFFFF; color: #0A0A0A; border: 3px solid #0A0A0A; outline: 3px solid #FFFFFF; outline-offset: 3px"; sc="#0A0A0A"
    elif kind=="paused": st="background: #FFFFFF; color: #0A0A0A; border: 2px dashed #0A0A0A"; sc="#595959"
    elif kind=="hidden": st="background: #FFFFFF; color: #0A0A0A; border: 2px dotted #0A0A0A"; sc="#595959"
    else: st="background: #FFFFFF; color: #0A0A0A; border: 1px solid #FFFFFF"; sc="#595959"
    cards.append(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; padding: 12px 16px; display: flex; align-items: center; justify-content: center; text-align: center; {st}"><span><b style="font-size: 16px; line-height: 22px; font-weight: 600">{E(title)}</b><br><span style="{MONO}; font-size: 11px; line-height: 14px; letter-spacing: 0.08em; color: {sc}">{E(sub)}</span></span></div>')
def seg(x1,y1,x2,y2,head=True,aria=None,style="solid",col=MUTED):
    dash={"dashed":"stroke-dasharray: 6 6; ","dotted":"stroke-dasharray: 2 6; "}.get(style,"")
    h=4 if head else 0
    if y1==y2:
        x=min(x1,x2); n=abs(x2-x1); left=x; top=y1-4; W,Hh=n,8
        path=f"M 0 4 L {n-h} 4" if x2>x1 else f"M {n} 4 L {h} 4"
    else:
        y=min(y1,y2); n=abs(y2-y1); left=x1-4; top=y; W,Hh=8,n
        path=f"M 4 0 L 4 {n-h}" if y2>y1 else f"M 4 {n} L 4 {h}"
    a=f'role="img" aria-label="{E(aria)}"' if aria else 'aria-hidden="true"'
    if head:
        i=mk[0]; mk[0]+=1
        defs=f'<defs><marker id="dc-arrow-head-filled-{i}" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible"><path d="M0 0 L4 2 L0 4 Z" fill="{col}" stroke="none" style="stroke: none; fill: {col}; fill: context-stroke"></path></marker></defs>'
        me=f' marker-end="url(#dc-arrow-head-filled-{i})"'
    else: defs="";me=""
    arrows.append(f'<svg {a} width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" preserveAspectRatio="none" style="position: absolute; left: {left}px; top: {top}px; width: {W}px; height: {Hh}px; overflow: visible; fill: none; stroke: {col}; stroke-width: 2; {dash}stroke-linecap: square; stroke-linejoin: miter">{defs}<path d="{path}"{me}></path></svg>')
def lab(x,y,w,text,col=MUTED,center=True):
    ta="text-align: center; " if center else ""
    labels.append(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; {ta}{MONO}; font-size: 11px; line-height: 14px; letter-spacing: 0.06em; color: {col}">{E(text)}</div>')

# regions
region(720,136,816,152,"ADVISORY")
region(440,376,560,168,"EXECUTIVE")
region(1080,376,456,168,"OVERSIGHT")
region(64,616,1472,168,"WORKERS")
region(64,896,1472,176,"SYSTEMS")
# cards
card(64,176,280,88,"Gregor · founder","GREGOR@PRAXAGENTIC.COM","slab")
card(64,424,280,88,"Company Brain · OneDrive","TASK BOARD · INBOX · REGISTERS · TODAY","slab")
card(760,176,320,88,"Board and Advisory Panel","FRIDAYS 15:37 · NEW")
card(1176,176,320,88,"Customer Advisory Panel","WEDNESDAYS · SIMULATED PERSONAS")
card(480,424,480,88,"Morning brief and executives","CEO · CFO · CMO · CRO · CTO · DAILY 06:53")
card(1112,424,192,88,"Agent Ops Monitor","DAILY 06:41 · NEW")
card(1320,424,192,88,"Performance review","SUNDAYS 19:23")
W=[("B2B Sales","✕ FAILED 05:37 · DAILY","fail"),("Investor Relations","✕ FAILED 06:07 · DAILY","fail"),("Monday scan","■ OK 7 DEC · MONDAYS","normal"),("Dev PM email","‖ PAUSED · DAILY 07:23","paused"),("Zoe PA, Dev build","? NOT VISIBLE","hidden")]
S=[("GitHub repos","MAIN-WORKSPACE · AGENT-OPERATIONS","normal"),("Microsoft 365","OUTLOOK DRAFTS · SENT ITEMS","normal"),("FCA Register","WEB · BLOCKED","fail"),("Companies House, funders","WEB · PUBLIC SOURCES","normal"),("Claude scheduled tasks","RUNS EVERY BOT","normal")]
xs=[104,392,680,968,1256]
for x,(t,s,k) in zip(xs,W): card(x,672,256,88,t,s,k)
for x,(t,s,k) in zip(xs,S): card(x,952,256,88,t,s,k)
# arrows
seg(920,264,920,423,aria="From Board and Advisory Panel to Morning brief and executives: advice"); lab(932,336,56,"ADVICE",center=False)
seg(1176,220,1081,220,aria="From Customer Advisory Panel to Board: findings"); lab(1092,192,72,"FINDINGS")
seg(700,424,700,235,head=False)
seg(700,235,345,235,aria="From Morning brief and executives to Gregor: summaries and TODAY"); lab(420,207,200,"SUMMARIES · TODAY.MD")
seg(204,264,204,423,aria="From Gregor to Company Brain: Inbox lines and email replies"); lab(216,336,170,"INBOX LINES · REPLIES",center=False)
seg(480,453,345,453,aria="From Morning brief to Company Brain: writes"); lab(384,425,56,"WRITES")
seg(344,483,479,483,aria="From Company Brain to Morning brief: reads"); lab(384,495,56,"READS")
seg(600,512,600,615,aria="From Morning brief and executives to Workers: tasks and directions"); lab(612,555,90,"TASKS",center=False)
seg(1112,468,961,468,aria="From Agent Ops Monitor to Morning brief: run health"); lab(988,440,88,"RUN HEALTH")
seg(1208,512,1208,615,aria="From Agent Ops Monitor to Workers: watches every run"); lab(1220,555,150,"WATCHES EVERY RUN",center=False)
seg(232,671,232,513,aria="From Workers to Company Brain: run notes"); lab(244,584,90,"RUN NOTES",center=False)
cs=[232,520,808,1096,1384]
stl=["solid","solid","solid","dotted","dotted"]
for c,st in zip(cs,stl): seg(c,760,c,840,head=False,style=st)
seg(232,840,1384,840,head=False)
sl=[("✕ RULES REPO","dashed","#FFFFFF","From workers to GitHub repos: Agent-Operations repo broken for B2B and IR"),("DRAFTS ONLY","solid",MUTED,"From workers to Microsoft 365: drafts only"),("✕ BLOCKED","dashed","#FFFFFF","From workers to FCA Register: blocked"),("READS","solid",MUTED,"From workers to Companies House and funders: reads"),("SCHEDULES","solid",MUTED,"Between workers and Claude scheduled tasks: schedules")]
for c,(t,st,col,ar) in zip(cs,sl):
    seg(c,840,c,951,aria=ar,style=st,col=col); lab(c+12,856,130,t,col=col,center=False)
title=f'<div style="position: absolute; left: 64px; top: 48px; font-family: \'Inter Tight\', \'Helvetica Neue\', Arial, sans-serif; font-size: 32px; line-height: 38px; font-weight: 600; letter-spacing: -0.02em; color: #FFFFFF">Praxagentic bot architecture</div><div style="position: absolute; left: 64px; top: 94px; {MONO}; font-size: 12px; line-height: 16px; letter-spacing: 0.08em; color: {MUTED}">ALL BOTS AND HOW THEY CONNECT · AS AT 16:30 · 10 DEC 2026</div>'
legend=f'<div style="position: absolute; left: 64px; top: 1104px; width: 1472px; {MONO}; font-size: 11px; line-height: 16px; letter-spacing: 0.06em; color: {MUTED}">KEY: DOUBLE BORDER = YOU AND SHARED MEMORY · OUTER WHITE RING + ✕ = FAILED OR BROKEN · DASHED LINE = BROKEN LINK · DASHED BORDER = PAUSED · DOTTED = NOT VISIBLE TO MONITORING</div>'
body="\n".join(els_bg+arrows+cards+[title]+labels+[legend])
doc=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Bot architecture</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&amp;family=Instrument+Serif:ital@0;1&amp;family=Inter+Tight:wght@400;500;600&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#FFFFFF}}a:hover{{color:#A6A6A6}}
</style>
</helmet>
<div style="position: relative; width: 1600px; height: 1160px; background: #0A0A0A; font-family: 'Inter Tight', 'Helvetica Neue', Arial, sans-serif; color: #FFFFFF">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1600,"height":1160}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('project/Architecture.dc.html','w').write(doc); print(len(doc))
