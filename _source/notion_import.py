import re,json,csv,os,shutil,subprocess,base64,datetime
W="/sessions/lucid-practical-meitnerd901a2/mnt/261222_MOTION HIGHWAY_EXPLORATIONS/WEBSITE"
N="/tmp/notion/Private & Shared/Inspiration Inbox"
rows=list(csv.DictReader(open("/tmp/notion/Private & Shared/Inspiration Inbox ca1840fc94114e18aa2e95a07bbb024e_all.csv",encoding="utf-8-sig")))
b64=lambda p: base64.b64encode(open(p,'rb').read()).decode()
def thumb_video(src,pos=0.25):
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]).decode())
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(d*pos),"-i",src,"-frames:v","1","-vf","scale=720:-2","-q:v","4","/tmp/t.jpg"],check=True)
    return "data:image/jpeg;base64,"+b64("/tmp/t.jpg")
def thumb_img(src):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",src,"-vf","scale=720:-2","-q:v","4","/tmp/t.jpg"],check=True)
    return "data:image/jpeg;base64,"+b64("/tmp/t.jpg")
G="Grok Bot 1 1 тАФ shared, collaborative bots/grokbot-1-1.mp4"
# title -> (new title, sub, author, video, image, flag)
M={
 "Benji Taylor tweet (X)":("Benji Taylor","socials",None,None,None,True),
 "Spell Book  Product Video ":("Spell Book — product video","brand",None,None,"Spell Book Product Video/Screenshot_2026-11-26_at_10.27.28.png",False),
 "The Island Agentic Enterprise Control Plane":("Island — Agentic Enterprise Control Plane","brand",None,None,None,False),
 "Tweet (X): benjaminakar":("benjaminakar","socials",None,None,None,True),
 "X inspiration: punnkam":("punnkam","creative",None,None,None,True),
 "Google tools that grow with you (video)":("Google — tools that grow with you","brand",None,None,None,False),
 "Google - What’s New in Search":("Google — What’s New in Search","brand",None,None,None,False),
 "Introducing Muse: your personal AI agent":("Introducing Muse — your personal AI agent","brand",None,None,None,False),
 "Launch Ad Video | LangEase":("LangEase — launch ad","brand",None,None,None,False),
 "SKUVE":("SKUVE","creative",None,None,None,True),
 "Vimeo — inspiration":("Vimeo inspiration","creative",None,None,None,True),
 "Wix Built Ai tools":("Wix — built AI tools","brand",None,None,None,False),
 "Figma - Meet figma agent":("Figma — Meet Figma agent","brand",None,None,None,False),
 "Generative plugins, now in Figma":("Figma — Generative plugins","brand",None,None,None,False),
 "YouTube video reference":("YouTube reference — LBHJhT6ziuU","creative",None,None,None,True),
 "YouTube reference — l3HuAYXyOTo":("YouTube reference — l3HuAYXyOTo","creative",None,None,None,True),
 "X reference — Varcyyyy":("Varcyyyy","socials",None,None,None,True),
 "X reference — After Magics":("After Magics","creative","After Magics",None,None,False),
 "Talksign Motion ":("Talksign","brand",None,"Talksign Motion/linkedin-video.mp4",None,False),
 "What we make of this moment, will make this moment.":("What we make of this moment, will make this moment","brand","Anthropic",None,"What we make of this moment, will make this moment/image.png",False),
 "Tech Brand Video":("Fern — brand video for tech","brand",None,"Tech Brand Video/Brand_Video_for_Tech_XClient__Fern.mp4",None,False),
 "Firecrawl — X reference":("Firecrawl — Universal Scrape","socials","Firecrawl","Firecrawl тАФ X reference/Firecrawl_surX_Introducing_Universal_Scrape_Give_your_agents_context_from_web_pages_PDFs_and_images_(1).mp4",None,False),
 "Red Hackathon Summit opening":("Red Hackathon Summit — opening","creative","RedNote",None,"Red Hackathon Summit opening/Screenshot_2026-11-26_at_10.23.51.png",False),
 "Allow for grok bot launch":("Allo × Grok Bot — storyboard to screen","socials","Bitmap Studio","Allow for grok bot launch/Bitmap_surX_From_storyboard_to_screen_Selected_scenes_from_the_Grok_Bot_amp_Allo_launch_video_brough.mp4",None,False),
 "Bitstack ":("Bitstack — spec launch film","creative","Adrian in Motion","Bitstack/Adrian_surX_Most_launch_videos_explain_how_the_feature_works_Nobody_remembers_them_We_made_a_spec_fi.mp4",None,False),
 "Grok Bot 1.0":("Grok Bot 1.0","brand","SpaceX SI",G,None,False),
 "JD — Furniture Festival":("JD — Furniture Festival","creative","flatwhitemotion","JD тАФ Furniture Festival/Video_by_flatwhitemotion.mp4",None,False),
 "Grok Bot 1.1 — shared, collaborative bots":("Grok Bot 1.1 — shared, collaborative bots","brand",None,G,None,False),
 "GPT Astra Explains Building the Pantheon":("GPT Astra explains building the Pantheon","brand",None,"GPT Astra Explains Building the Pantheon/astra-pantheon-explainer.mp4",None,False),
 "Runway Inside View: Video Models Control Robots":("Runway Inside View — video models control robots","brand","Runway","Runway Inside View Video Models Control Robots/runway-robot-launch.mp4",None,False),
}
FIX={"Introducing Muse: your personal AI agent":"YouTube reference about a “personal AI agent” product concept (Muse).",
     "Launch Ad Video | LangEase":"Launch ad video for LangEase.",
     "Google - What’s New in Search":"Google product video presenting what’s new in Search."}
EXTRA={"Bitstack ":"Two more clips in the Notion export (behind the scenes + favourite moments).",
       "Grok Bot 1.0":"Same video file as Grok Bot 1.1 in the Notion export.",
       "Grok Bot 1.1 — shared, collaborative bots":"Same video file as Grok Bot 1.0 in the Notion export."}
p=W+"/index.html"; t=open(p).read()
m=re.search(r'(<script type="application/json" id="board-data">)(.*?)(</script>)',t,re.S)
db=json.loads(m.group(2))
db["items"]=[i for i in db["items"] if i.get("source")!="notion"]   # idempotent
nid=max(i["id"] for i in db["items"])+1
os.makedirs(W+"/media/refs",exist_ok=True)
copied={}; new=[]; flags=[]
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:48]
for r in rows:
    k=r["Title"]
    if k not in M: continue
    title,sub,author,vid,img,flag=M[k]
    it={"id":nid,"section":"refs","cat":"motion","sub":sub,"title":title,"source":"notion"}; nid+=1
    url=r.get("Source URL","").strip()
    if url: it["url"]=url
    try: it["date"]=datetime.datetime.strptime(r["Captured at"].split(" (")[0],"%B %d, %Y %I:%M %p").date().isoformat()
    except Exception: pass
    if author: it["author"]=author
    summ=FIX.get(k,r.get("Summary","").strip())
    parts=[summ]
    if r.get("Why it matters"): parts.append("Why it matters: "+r["Why it matters"].strip())
    if r.get("Mood / vibe"): parts.append("Mood: "+r["Mood / vibe"])
    if k in EXTRA: parts.append(EXTRA[k])
    parts.append("Captured by "+r.get("Captured by","?")+" — Notion Inspiration Inbox")
    it["notes"]="\n\n".join(x for x in parts if x)
    if vid:
        src=N+"/"+vid
        if vid not in copied:
            name=slug(title if vid!=G else "grok-bot")+".mp4"; shutil.copy2(src,W+"/media/refs/"+name); copied[vid]=name
        it["media"]="media/refs/"+copied[vid]; it["mediaType"]="video"
        it["thumb"]=thumb_img(N+"/"+img) if img else thumb_video(src)
    elif img:
        it["thumb"]=thumb_img(N+"/"+img)
    if not url and not vid: it["platform"]="Notion"
    new.append(it)
    if flag: flags.append(title)
db["items"]+=new
t=t[:m.start(2)]+json.dumps(db,ensure_ascii=False).replace("<","\\u003c")+t[m.end(2):]
open(p,"w").write(t)
from collections import Counter
print(len(new),"added",Counter(i["sub"] for i in new)); print("flags:",flags); print(copied)
