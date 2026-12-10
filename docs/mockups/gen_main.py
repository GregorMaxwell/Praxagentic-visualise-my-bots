import html
rows=[
 # name, sched-line, state, left lines, right lines, in_state, out_state
 ("Morning brief","EXECUTIVE · DAILY 06:53 · RAN OK 06:53","ok",
  ["GitHub: Main-Workspace, Agent-Operations","OneDrive: Inbox, Task Board, Registers","Web: FCA, ICO, Intelliflo news"],
  ["OneDrive: TODAY.md, Briefs/2026-12-10","Outlook Drafts: 0 ready to send","Summary email: first send 11 Dec"],"ok","ok"),
 ("B2B Sales","WORKER · DAILY 05:37 · FAILED AT SET-UP","fail",
  ["✕ GitHub: Agent-Operations not reachable","✕ Web: FCA Register blocked (0 of 175)","Companies House"],
  ["OneDrive: IFA Tracker, account briefs","Outlook Drafts: outreach (none yet)","Summary email to gregor@praxagentic.com"],"broken","idle"),
 ("Investor Relations","WORKER · DAILY 06:07 · FAILED AT SET-UP","fail",
  ["✕ GitHub: Agent-Operations not reachable","GitHub: Main-Workspace, fact base","Web: funder and investor pages"],
  ["OneDrive: Grants tracker, IR tracker","Outlook Drafts: investor emails (none yet)","Summary email to gregor@praxagentic.com"],"broken","idle"),
 ("Monday scan","WORKER · MONDAY 05:13 · RAN OK 7 DEC","ok",
  ["Web: competitor sites, funder pages","OneDrive: whole Maxwell & Partners tree","GitHub: Main-Workspace"],
  ["Competitor watch, Grants tracker","Three Monday plans for approval","Task Board note, summary email"],"ok","ok"),
 ("Performance review","OVERSIGHT · SUNDAY 19:23 · RAN OK 6 DEC","ok",
  ["Run notes, briefs, run-health files","Agent summary emails and replies","GitHub: Advisor-Ai-Assistant PRs"],
  ["Weekly review in Agents/Performance","Top 3 fixes to Task Board","Summary email"],"ok","ok"),
 ("Agent Ops Monitor","OVERSIGHT · DAILY 06:41 · FIRST RUN 11 DEC","new",
  ["Claude: all scheduled tasks and runs","Outlook: Sent Items (summaries)","OneDrive: Task Board, outputs"],
  ["Run-health file in Agents/Performance","Run health note for the morning brief","Summary email, RED alert first"],"new","new"),
 ("Board and Advisory Panel","ADVISORY · FRIDAY 15:37 · FIRST RUN 11 DEC","new",
  ["Briefs, registers, Go-Live Plan","Run-health and performance files","GitHub: open PRs and checks"],
  ["Session file in Maxwell.AI Go-Live","Proposed decisions (pending file)","Summary email"],"new","new"),
 ("Customer Advisory Panel","ADVISORY · WEDNESDAY 14:19 · FIRST RUN 16 DEC","new",
  ["Pilot pack T-037, product overview","Decision Register (pricing)","Public sources: FCA, ICO, trade press"],
  ["Panel file (simulated personas)","Proposed tasks for CMO and B2B","Summary email"],"new","new"),
 ("Dev PM email","WORKER · DAILY 07:23 · PAUSED BY YOU 10 DEC","paused",
  ["GitHub: Advisor-Ai-Assistant backlog","GitHub: Main-Workspace role file"],
  ["Dev delivery status file","Email to gregor@maxwellpartner.ai"],"paused","paused"),
 ("Zoe PA and Dev build agents","OUTSIDE CLAUDE SCHEDULED TASKS","hidden",
  ["Not visible: runs from the desktop app","or another service, so links unknown"],
  ["Zoe summaries reach your inbox","Dev runs fire empty (GitHub token invalid)"],"hidden","hidden"),
]
TOP0=392; PITCH=112; H=96
LX,LW=48,400; AX,AW=520,400; RX,RW=992,400
out=[]; arrows=[]; labels=[]; mk=[1]
def arrow(x,y,n,state,label):
    i=mk[0]; mk[0]+=1
    dash={"broken":"stroke-dasharray: 6 6; ","paused":"stroke-dasharray: 2 6; ","hidden":"stroke-dasharray: 2 6; ","idle":"stroke-dasharray: 6 6; "}.get(state,"")
    col="#0A0A0A" if state in("ok","broken","new") else "#767676"
    arrows.append(f'<svg role="img" aria-label="{html.escape(label)}" width="{n}" height="8" viewBox="0 0 {n} 8" preserveAspectRatio="none" style="position: absolute; left: {x}px; top: {y-4}px; width: {n}px; height: 8px; overflow: visible; fill: none; stroke: {col}; stroke-width: 2; {dash}stroke-linecap: square; stroke-linejoin: miter"><defs><marker id="dc-arrow-head-filled-{i}" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible"><path d="M0 0 L4 2 L0 4 Z" fill="{col}" stroke="none" style="stroke: none; fill: {col}; fill: context-stroke"></path></marker></defs><path d="M 0 4 L {n-4} 4" marker-end="url(#dc-arrow-head-filled-{i})"></path></svg>')
for k,(name,sched,state,L,R,ins,outs) in enumerate(rows):
    top=TOP0+k*PITCH; y=top+H//2
    # left card
    lt="<br>".join(html.escape(s) for s in L)
    out.append(f'<div style="position: absolute; left: {LX}px; top: {top}px; width: {LW}px; height: {H}px; box-sizing: border-box; padding: 12px 16px; display: flex; align-items: center; background: #F4F4F4; font-size: 14px; line-height: 20px; color: #0A0A0A"><span>{lt}</span></div>')
    rt="<br>".join(html.escape(s) for s in R)
    out.append(f'<div style="position: absolute; left: {RX}px; top: {top}px; width: {RW}px; height: {H}px; box-sizing: border-box; padding: 12px 16px; display: flex; align-items: center; background: #F4F4F4; font-size: 14px; line-height: 20px; color: #0A0A0A"><span>{rt}</span></div>')
    if state=="fail":
        st="background: #0A0A0A; color: #FFFFFF; border: 2px solid #0A0A0A"; mc="#FFFFFF"
    elif state=="paused":
        st="background: #FFFFFF; color: #0A0A0A; border: 2px dashed #0A0A0A"; mc="#595959"
    elif state=="hidden":
        st="background: #FFFFFF; color: #0A0A0A; border: 2px dotted #767676"; mc="#595959"
    else:
        st="background: #FFFFFF; color: #0A0A0A; border: 2px solid #0A0A0A"; mc="#595959"
    mark={"ok":"■ ","new":"□ ","fail":"✕ ","paused":"‖ ","hidden":"? "}[state]
    out.append(f'<div style="position: absolute; left: {AX}px; top: {top}px; width: {AW}px; height: {H}px; box-sizing: border-box; padding: 12px 20px; display: flex; align-items: center; {st}"><span><b style="font-size: 18px; line-height: 24px; font-weight: 600">{mark}{html.escape(name)}</b><br><span style="font-family: \'IBM Plex Mono\', ui-monospace, monospace; font-size: 12px; line-height: 16px; letter-spacing: 0.08em; color: {mc}">{html.escape(sched)}</span></span></div>')
    arrow(LX+LW,y,AX-(LX+LW)-1,ins,f"Inputs into {name}"+(" (broken)" if ins=="broken" else ""))
    arrow(AX+AW,y,RX-(AX+AW)-1,outs,f"{name} outputs")
    if ins=="broken":
        labels.append(f'<div style="position: absolute; left: {LX+LW+8}px; top: {y-26}px; width: 56px; text-align: center; font-family: \'IBM Plex Mono\', ui-monospace, monospace; font-size: 11px; line-height: 14px; font-weight: 500; letter-spacing: 0.08em; color: #0A0A0A">BROKEN</div>')
    if outs=="idle":
        labels.append(f'<div style="position: absolute; left: {AX+AW+8}px; top: {y-26}px; width: 56px; text-align: center; font-family: \'IBM Plex Mono\', ui-monospace, monospace; font-size: 11px; line-height: 14px; font-weight: 500; letter-spacing: 0.08em; color: #595959">NO RUN</div>')
H_TOTAL=TOP0+len(rows)*PITCH+56
mono="font-family: 'IBM Plex Mono', ui-monospace, monospace"
stats=[("10","BOTS MAPPED"),("5","RAN OK OR NEW"),("2","FAILED TODAY"),("4","BROKEN LINKS"),("1","PAUSED"),("2","NOT VISIBLE")]
head=[]
head.append(f'<div style="position: absolute; left: 48px; top: 40px; width: 24px; height: 24px; box-sizing: border-box; border: 3px solid #0A0A0A"></div><div style="position: absolute; left: 60px; top: 52px; width: 24px; height: 24px; background: #0A0A0A; outline: 3px solid #FFFFFF; outline-offset: -1px"></div>')
head.append(f'<div style="position: absolute; left: 100px; top: 46px; {mono}; font-size: 12px; line-height: 16px; font-weight: 500; letter-spacing: 0.08em; color: #0A0A0A">PRAXAGENTIC · BOT OVERSIGHT · FLEET MAP</div>')
head.append(f'<div style="position: absolute; right: 48px; top: 46px; {mono}; font-size: 12px; line-height: 16px; letter-spacing: 0.08em; color: #595959">LIVE · CHECKED 16:30 · 10 DEC 2026</div>')
head.append(f'<h1 style="position: absolute; left: 48px; top: 88px; margin: 0; font-family: \'Instrument Serif\', Georgia, serif; font-weight: 400; font-size: 64px; line-height: 64px; letter-spacing: -0.01em; color: #0A0A0A">Every bot, <i>every link.</i></h1>')
head.append(f'<p style="position: absolute; left: 48px; top: 166px; width: 760px; margin: 0; font-size: 16px; line-height: 24px; color: #595959">What each bot reads, what it produces and where it sends it. A dashed line and a cross mark a broken link; a black card marks a bot that failed its last run.</p>')
for i,(n,l) in enumerate(stats):
    x=48+i*224
    head.append(f'<div style="position: absolute; left: {x}px; top: 224px; width: 208px; height: 88px; box-sizing: border-box; padding: 12px 16px; border-top: 2px solid #0A0A0A; display: flex; align-items: flex-start"><span><span style="font-family: \'Instrument Serif\', Georgia, serif; font-size: 44px; line-height: 46px; color: #0A0A0A">{n}</span><br><span style="{mono}; font-size: 12px; line-height: 16px; font-weight: 500; letter-spacing: 0.08em; color: #595959">{l}</span></span></div>')
for x,t in [(LX,"READS FROM"),(AX,"BOT · SCHEDULE · LAST RUN"),(RX,"PRODUCES AND SENDS")]:
    head.append(f'<div style="position: absolute; left: {x}px; top: 352px; width: 400px; padding-top: 8px; border-top: 2px solid #0A0A0A; {mono}; font-size: 12px; line-height: 16px; font-weight: 500; letter-spacing: 0.08em; color: #0A0A0A">{t}</div>')
legend=f'<div style="position: absolute; left: 48px; top: {H_TOTAL-40}px; width: 1344px; {mono}; font-size: 12px; line-height: 16px; letter-spacing: 0.08em; color: #595959">KEY: ■ RAN OK · □ NEW, NOT RUN YET · ✕ FAILED OR BROKEN · ‖ PAUSED · ? NOT VISIBLE · SOLID LINE = WORKING · DASHED = BROKEN OR NO RUN · DOTTED = PAUSED OR UNKNOWN</div>'
body="\n".join(arrows+head+out+labels+[legend])
doc=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Fleet map</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&amp;family=Instrument+Serif:ital@0;1&amp;family=Inter+Tight:wght@400;500;600&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#0A0A0A}}a:hover{{color:#595959}}
</style>
</helmet>
<div style="position: relative; width: 1440px; height: {H_TOTAL}px; background: #FFFFFF; font-family: 'Inter Tight', 'Helvetica Neue', Arial, sans-serif; color: #0A0A0A">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{H_TOTAL}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('project/Main.dc.html','w').write(doc)
print(H_TOTAL, len(doc))
