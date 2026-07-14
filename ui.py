"""
🎬 Local Video Clipper — Full Featured UI
Run: streamlit run ui.py
"""

import streamlit as st
import os, sys, json, time, shutil, subprocess
from datetime import datetime

st.set_page_config(page_title="Video Clipper", page_icon="🎬", layout="wide", initial_sidebar_state="expanded")

# ── CSS ──────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap');
@import url('https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@latest/tabler-icons.min.css');
html,body,[class*="css"]{font-family:'Inter',sans-serif;}
#MainMenu,footer,header{visibility:hidden;}
.stApp{background:#08080f;color:#e2e2f0;}
[data-testid="stSidebar"]{background:#0d0d1c;border-right:1px solid #1c1c30;}
[data-testid="stSidebar"] label,[data-testid="stSidebar"] .stMarkdown p{color:#a0a0c0!important;font-size:13px;}
.app-header{background:#0d0d1c;border:1px solid #1c1c30;border-top:2px solid #6c63ff;border-radius:14px;padding:28px 32px 24px;margin-bottom:24px;}
.app-title{font-family:'Space Grotesk',sans-serif;font-size:26px;font-weight:700;color:#fff;margin-bottom:4px;}
.app-sub{font-size:13px;color:#5a5a80;}
.badge-row{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap;}
.bdg{font-size:11px;padding:3px 10px;border-radius:20px;font-weight:600;border:1px solid;}
.bdg-purple{background:#1a1640;color:#a78bfa;border-color:#3730a3;}
.bdg-teal{background:#042c20;color:#34d399;border-color:#065f46;}
.bdg-amber{background:#2a1800;color:#fbbf24;border-color:#78350f;}
.bdg-blue{background:#0c1f3a;color:#60a5fa;border-color:#1e3a6e;}
.bdg-red{background:#2a0808;color:#f87171;border-color:#7f1d1d;}
.bdg-pink{background:#2a0820;color:#f472b6;border-color:#9d174d;}
.section-card{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;padding:16px 20px;margin-bottom:14px;}
.section-title{font-size:11px;font-weight:700;color:#4a4a70;letter-spacing:.1em;text-transform:uppercase;margin-bottom:10px;}
.vid-card{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;padding:16px 20px;display:flex;align-items:center;gap:16px;margin-bottom:16px;}
.vid-thumb{width:56px;height:40px;background:#1a1a2e;border-radius:8px;display:flex;align-items:center;justify-content:center;flex-shrink:0;}
.vid-thumb i{font-size:20px;color:#6c63ff;}
.vid-name{font-size:14px;font-weight:600;color:#e2e2f0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.vid-meta{font-size:12px;color:#5a5a80;margin-top:3px;}
.overall-wrap{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;padding:16px 20px;margin-bottom:16px;}
.overall-row{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px;}
.overall-label{font-size:13px;color:#a0a0c0;}
.overall-pct{font-size:22px;font-weight:700;font-family:'Space Grotesk',sans-serif;color:#fff;}
.bar-track{height:6px;background:#1c1c30;border-radius:3px;overflow:hidden;}
.bar-fill{height:6px;border-radius:3px;background:linear-gradient(90deg,#6c63ff,#34d399);transition:width .5s ease;}
.pipeline-card{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;overflow:hidden;margin-bottom:16px;}
.pipeline-hdr{padding:12px 20px;border-bottom:1px solid #1c1c30;display:flex;align-items:center;justify-content:space-between;}
.pipeline-hdr-title{font-size:12px;font-weight:600;color:#5a5a80;letter-spacing:.08em;text-transform:uppercase;}
.time-chip{font-size:12px;color:#5a5a80;background:#131325;border:1px solid #1c1c30;border-radius:20px;padding:2px 12px;}
.step-row{display:flex;align-items:center;gap:14px;padding:14px 20px;border-bottom:1px solid #1c1c30;transition:background .3s;}
.step-row:last-child{border-bottom:none;}
.step-row.st-active{background:#0e0e28;}
.step-row.st-done{background:#091a12;}
.step-row.st-pending{background:transparent;}
.step-icon{width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0;border:1px solid #1c1c30;background:#131325;transition:background .3s,border-color .3s;}
.st-active .step-icon{background:#3730a3;border-color:#6c63ff;}
.st-done .step-icon{background:#065f46;border-color:#34d399;}
.step-icon i{font-size:16px;color:#5a5a80;}
.st-active .step-icon i{color:#a78bfa;}
.st-done .step-icon i{color:#34d399;}
.step-body{flex:1;min-width:0;}
.step-name{font-size:14px;font-weight:600;color:#5a5a80;}
.st-active .step-name{color:#e2e2f0;}
.st-done .step-name{color:#34d399;}
.step-desc{font-size:12px;color:#3a3a60;margin-top:2px;}
.st-active .step-desc{color:#7c6fff;}
.st-done .step-desc{color:#065f46;}
.step-right{display:flex;flex-direction:column;align-items:flex-end;gap:5px;min-width:80px;}
.step-pct{font-size:14px;font-weight:700;font-family:'Space Grotesk',sans-serif;color:#3a3a60;}
.st-active .step-pct{color:#a78bfa;}
.st-done .step-pct{color:#34d399;}
.mini-track{width:72px;height:4px;background:#1c1c30;border-radius:2px;overflow:hidden;}
.mini-fill{height:4px;border-radius:2px;background:#6c63ff;transition:width .4s ease;}
.st-done .mini-fill{background:#34d399;width:100%!important;}
.step-eta{font-size:11px;color:#3a3a60;}
.st-done .step-eta{color:#065f46;}
.pulse-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#6c63ff;margin-right:6px;vertical-align:middle;animation:pulseAnim 1.2s ease-in-out infinite;}
@keyframes pulseAnim{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.3;transform:scale(.6)}}
.stats-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-bottom:16px;}
.stat-card{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;padding:14px 16px;text-align:center;}
.stat-val{font-size:22px;font-weight:700;font-family:'Space Grotesk',sans-serif;color:#e2e2f0;display:block;}
.stat-lbl{font-size:10px;color:#3a3a60;margin-top:3px;text-transform:uppercase;letter-spacing:.08em;}
.clips-card{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;overflow:hidden;margin-bottom:16px;}
.clips-hdr{padding:12px 20px;border-bottom:1px solid #1c1c30;font-size:12px;font-weight:600;color:#5a5a80;text-transform:uppercase;letter-spacing:.08em;}
.clip-row{display:flex;align-items:center;gap:12px;padding:14px 20px;border-bottom:1px solid #1c1c30;opacity:.3;transition:opacity .4s;}
.clip-row:last-child{border-bottom:none;}
.clip-row.cl-active{opacity:1;}
.clip-row.cl-done{opacity:1;}
.clip-num{width:26px;height:26px;border-radius:50%;background:#131325;border:1px solid #1c1c30;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;color:#3a3a60;flex-shrink:0;transition:background .3s,color .3s;}
.cl-done .clip-num{background:#065f46;border-color:#34d399;color:#34d399;}
.cl-active .clip-num{background:#3730a3;border-color:#6c63ff;color:#a78bfa;}
.clip-info{flex:1;}
.clip-title-txt{font-size:13px;font-weight:600;color:#e2e2f0;}
.clip-sub-txt{font-size:11px;color:#3a3a60;margin-top:2px;}
.cl-active .clip-sub-txt,.cl-done .clip-sub-txt{color:#5a5a80;}
.score-wrap{display:flex;flex-direction:column;align-items:flex-end;gap:4px;}
.score-val{font-size:12px;font-weight:700;}
.score-track{width:52px;height:3px;background:#1c1c30;border-radius:2px;overflow:hidden;}
.score-fill{height:3px;border-radius:2px;}
.clip-status-badge{font-size:11px;padding:3px 10px;border-radius:20px;border:1px solid;font-weight:600;white-space:nowrap;}
.cs-wait{background:#131325;color:#3a3a60;border-color:#1c1c30;}
.cs-cutting{background:#0e0e28;color:#a78bfa;border-color:#3730a3;}
.cs-done{background:#091a12;color:#34d399;border-color:#065f46;}
.done-banner{background:#091a12;border:1px solid #065f46;border-left:3px solid #34d399;border-radius:12px;padding:16px 20px;display:flex;align-items:center;gap:14px;margin-bottom:16px;}
.done-banner i{font-size:28px;color:#34d399;}
.done-title{font-size:15px;font-weight:600;color:#34d399;}
.done-sub{font-size:12px;color:#065f46;margin-top:3px;}
.err-banner{background:#1a0808;border:1px solid #7f1d1d;border-left:3px solid #ef4444;border-radius:12px;padding:14px 18px;margin-bottom:14px;font-size:13px;color:#fca5a5;}
.info-banner{background:#0c1f3a;border:1px solid #1e3a6e;border-left:3px solid #60a5fa;border-radius:12px;padding:14px 18px;margin-bottom:14px;font-size:13px;color:#93c5fd;}
.dl-progress{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;padding:16px 20px;margin-bottom:16px;}
.dl-title{font-size:14px;font-weight:600;color:#e2e2f0;margin-bottom:8px;display:flex;align-items:center;gap:8px;}
.file-path{background:#131325;border:1px solid #1c1c30;border-radius:8px;padding:8px 14px;font-family:'Courier New',monospace;font-size:12px;color:#a78bfa;word-break:break-all;margin-top:8px;}
.sidebar-label{font-size:10px;font-weight:700;color:#3a3a60;letter-spacing:.1em;text-transform:uppercase;margin:16px 0 6px;}
.sub-preview{background:#0a0a12;border:1px solid #1c1c30;border-radius:8px;padding:10px 14px;font-size:12px;color:#7c6fff;font-style:italic;margin-top:6px;line-height:1.7;}
.stButton>button{background:linear-gradient(135deg,#6c63ff,#5b54e8)!important;color:#fff!important;border:none!important;border-radius:10px!important;font-weight:600!important;font-size:14px!important;padding:10px 20px!important;width:100%!important;transition:opacity .2s!important;}
.stButton>button:hover{opacity:.85!important;}
.stSelectbox>div>div{background:#0d0d1c!important;border-color:#1c1c30!important;color:#e2e2f0!important;}
.transcript-box{background:#0a0a12;border:1px solid #1c1c30;border-radius:10px;padding:16px;font-family:'Courier New',monospace;font-size:12px;color:#5a5a80;max-height:320px;overflow-y:auto;line-height:1.9;white-space:pre-wrap;}
.stTabs [data-baseweb="tab-list"]{background:#0d0d1c;border-radius:10px;border:1px solid #1c1c30;padding:4px;gap:4px;}
.stTabs [data-baseweb="tab"]{background:transparent!important;color:#5a5a80!important;border-radius:8px!important;font-size:13px;font-weight:500;}
.stTabs [aria-selected="true"]{background:#1c1c30!important;color:#e2e2f0!important;}
.result-clip-card{background:#0d0d1c;border:1px solid #1c1c30;border-radius:12px;overflow:hidden;margin-bottom:16px;}
.result-clip-header{padding:16px 20px;border-bottom:1px solid #1c1c30;display:flex;align-items:center;justify-content:space-between;}
</style>
""", unsafe_allow_html=True)


# ── HTML builders ─────────────────────────────────────────
def step_html(state, icon, name, desc, pct, eta):
    pulse   = '<span class="pulse-dot"></span>' if state=='active' else ''
    pct_txt = f"{pct}%" if state=='active' else ("100%" if state=='done' else "—")
    bar_w   = pct if state=='active' else (100 if state=='done' else 0)
    eta_txt = "Done ✓" if state=='done' else eta
    return f"""<div class="step-row st-{state}">
        <div class="step-icon"><i class="ti ti-{icon}"></i></div>
        <div class="step-body"><div class="step-name">{name}</div><div class="step-desc">{pulse}{desc}</div></div>
        <div class="step-right">
            <span class="step-pct">{pct_txt}</span>
            <div class="mini-track"><div class="mini-fill" style="width:{bar_w}%"></div></div>
            <span class="step-eta">{eta_txt}</span>
        </div></div>"""

def clip_row_html(num, state, title, sub, score, color):
    num_txt    = "✓" if state=='done' else ("…" if state=='active' else str(num))
    score_html = (f'<span class="score-val" style="color:{color}">{score}/100</span>'
                  f'<div class="score-track"><div class="score-fill" style="width:{score}%;background:{color}"></div></div>'
                  if score else '<span class="score-val" style="color:#3a3a60">—</span>')
    sc, st_txt = {'done':('cs-done','Done ✓'),'active':('cs-cutting','Processing…')}.get(state,('cs-wait','Pending'))
    return f"""<div class="clip-row cl-{state}">
        <div class="clip-num">{num_txt}</div>
        <div class="clip-info"><div class="clip-title-txt">{title}</div><div class="clip-sub-txt">{sub}</div></div>
        <div class="score-wrap">{score_html}</div>
        <span class="clip-status-badge {sc}">{st_txt}</span></div>"""

def stat_card(val, lbl):
    return f'<div class="stat-card"><span class="stat-val">{val}</span><span class="stat-lbl">{lbl}</span></div>'

def render_overall(ph, pct, label):
    ph.markdown(f"""<div class="overall-wrap">
      <div class="overall-row"><span class="overall-label">{label}</span><span class="overall-pct">{int(pct)}%</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div>
    </div>""", unsafe_allow_html=True)

def render_pipeline(ph, s1,s2,s3,s4, d1,d2,d3,d4, p1,p2,p3,p4, elapsed):
    m,s=divmod(int(elapsed),60)
    ph.markdown(f"""<div class="pipeline-card">
      <div class="pipeline-hdr"><span class="pipeline-hdr-title">Processing pipeline</span><span class="time-chip">{m}:{s:02d} elapsed</span></div>
      {step_html(s1,'waveform','Transcription',d1,p1,'~4–5 min')}
      {step_html(s2,'brain','AI analysis',d2,p2,'~1–2 min')}
      {step_html(s3,'cut','Clip cutting + processing',d3,p3,'~1–2 min')}
      {step_html(s4,'photo','Thumbnail generation',d4,p4,'~30s')}
    </div>""", unsafe_allow_html=True)

def render_stats(ph, segs, words, done_n, total_n, gpu):
    ph.markdown(f"""<div class="stats-row">
      {stat_card(segs,'Segments')}{stat_card(words,'Words')}
      {stat_card(f"{done_n}/{total_n}",'Clips done')}{stat_card(f"{gpu}%",'GPU')}
    </div>""", unsafe_allow_html=True)

def render_clips_panel(ph, clip_titles, clip_subs, clip_states, clip_scores, num_clips):
    COLORS=["#4ade80","#60a5fa","#fbbf24","#f472b6","#a78bfa","#fb923c","#2dd4bf"]
    rows="".join(clip_row_html(i+1,clip_states[i],clip_titles[i],clip_subs[i],
                               clip_scores[i],COLORS[i%len(COLORS)]) for i in range(num_clips))
    ph.markdown(f'<div class="clips-card"><div class="clips-hdr">Output clips</div>{rows}</div>',
                unsafe_allow_html=True)


# ── Helpers ───────────────────────────────────────────────
def get_video_info_local(path):
    cmd=['ffprobe','-v','quiet','-print_format','json','-show_streams','-show_format',path]
    r=subprocess.run(cmd,capture_output=True,text=True)
    try:
        d=json.loads(r.stdout); dur=float(d['format']['duration'])
        size=int(d['format']['size'])/(1024*1024); m,s=int(dur//60),int(dur%60)
        return {'duration':dur,'size_mb':round(size,1),'dur_str':f"{m}m {s}s"}
    except: return {'duration':0,'size_mb':0,'dur_str':'Unknown'}

def save_uploaded(f, folder="input_videos"):
    os.makedirs(folder,exist_ok=True)
    p=os.path.join(folder,f.name)
    with open(p,'wb') as out: out.write(f.getbuffer())
    return p

def check_ffmpeg():
    try: return subprocess.run(['ffmpeg','-version'],capture_output=True).returncode==0
    except: return False

def check_ollama():
    try:
        import requests as req
        return req.get("http://localhost:11434/api/tags",timeout=3).status_code==200
    except: return False

def get_yt_info(url):
    import yt_dlp
    with yt_dlp.YoutubeDL({'quiet':True,'no_warnings':True}) as ydl:
        info=ydl.extract_info(url,download=False)
        dur=info.get('duration',0); m,s=divmod(int(dur),60)
        return {'title':info.get('title','Unknown'),'channel':info.get('uploader','Unknown'),
                'duration':dur,'dur_str':f"{m}m {s}s",'views':info.get('view_count',0),
                'thumbnail':info.get('thumbnail','')}

def download_yt(url, folder="input_videos", progress_ph=None):
    import yt_dlp
    os.makedirs(folder,exist_ok=True)
    def hook(d):
        if d['status']=='downloading' and progress_ph:
            total=d.get('total_bytes') or d.get('total_bytes_estimate',0)
            dl=d.get('downloaded_bytes',0); speed=d.get('speed',0) or 0; eta=d.get('eta',0) or 0
            pct=int((dl/total)*100) if total else 0
            spd=round(speed/(1024*1024),1) if speed else 0
            eta_s=f"{eta//60}m {eta%60}s" if eta else "…"
            progress_ph.markdown(f"""<div class="dl-progress">
              <div class="dl-title"><span class="pulse-dot"></span>Downloading from YouTube…</div>
              <div class="bar-track" style="margin:8px 0"><div class="bar-fill" style="width:{pct}%"></div></div>
              <div style="font-size:12px;color:#5a5a80">{pct}% · {spd} MB/s · ETA {eta_s}</div>
            </div>""", unsafe_allow_html=True)
    opts={'format':'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
          'outtmpl':os.path.join(folder,'%(title)s.%(ext)s'),
          'merge_output_format':'mp4','quiet':True,'progress_hooks':[hook]}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info=ydl.extract_info(url,download=True)
        fn=ydl.prepare_filename(info)
        if not fn.endswith('.mp4'): fn=os.path.splitext(fn)[0]+'.mp4'
        return fn


# ── Full pipeline ─────────────────────────────────────────
def run_full_pipeline(video_path, settings,
                      overall_ph, pipeline_ph, stats_ph, clips_ph, done_ph):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from transcriber        import transcribe_video, format_transcript, save_transcript
    from analyzer           import find_best_moments, score_clips
    from cutter             import cut_and_process_clip

    num_clips     = settings['num_clips']
    clip_duration = settings['clip_duration']
    platform      = settings['platform']
    speed         = settings['speed']
    whisper_model = settings['whisper_model']
    output_folder = settings['output_folder']
    add_subtitles = settings['add_subtitles']
    add_thumbnail = settings['add_thumbnail']

    COLORS=["#4ade80","#60a5fa","#fbbf24","#f472b6","#a78bfa","#fb923c","#2dd4bf"]

    vid_name = os.path.splitext(os.path.basename(video_path))[0]
    ts       = datetime.now().strftime("%Y%m%d_%H%M%S")
    session  = os.path.join(output_folder, f"{vid_name}_{ts}")
    thumb_folder = os.path.join(session, "thumbnails")
    clips_folder = os.path.join(session, "clips")
    os.makedirs(session, exist_ok=True)

    clip_titles = [f"Clip {i+1}" for i in range(num_clips)]
    clip_subs   = ["Waiting…"    for i in range(num_clips)]
    clip_states = ["pending"     for i in range(num_clips)]
    clip_scores = [None          for i in range(num_clips)]

    def rc(p,l):   render_overall(overall_ph, p, l)
    def rp(*a):    render_pipeline(pipeline_ph, *a)
    def rs(*a):    render_stats(stats_ph, *a)
    def rcp():     render_clips_panel(clips_ph, clip_titles, clip_subs, clip_states, clip_scores, num_clips)

    rc(0,"Starting…"); rp('pending','pending','pending','pending',
       'Whisper Large · GTX 1660Ti','Ollama Llama3','FFmpeg + processing','Thumbnail gen',
       0,0,0,0, 0)
    rs("—","—",0,num_clips,0); rcp()
    start=time.time()

    # ══ STEP 1: Transcribe ═══════════════════════════
    rc(5,"📝 Transcribing with Whisper…")
    rp('active','pending','pending','pending',
       'Loading model into VRAM…','Ollama Llama3','FFmpeg + processing','Thumbnail gen',
       8,0,0,0, time.time()-start)
    rs("…","…",0,num_clips,72)

    segments   = transcribe_video(video_path, model_size=whisper_model)
    transcript = format_transcript(segments)
    save_transcript(segments, os.path.join(session,"transcript.txt"))
    st.session_state.transcript = transcript

    n_segs  = len(segments)
    n_words = sum(len(s['text'].split()) for s in segments)
    elapsed = time.time()-start

    rc(45,"✅ Transcription complete")
    rp('done','pending','pending','pending',
       f"Done · {n_segs} segments · {n_words:,} words",
       'Ollama Llama3','FFmpeg + processing','Thumbnail gen',
       100,0,0,0, elapsed)
    rs(n_segs, f"{n_words:,}", 0, num_clips, 10)

    # ══ STEP 2: AI Analysis ══════════════════════════
    rc(48,"🤖 AI finding best moments…")
    rp('done','active','pending','pending',
       f"Done · {n_segs} segments · {n_words:,} words",
       'Reading transcript…','FFmpeg + processing','Thumbnail gen',
       100,20,0,0, time.time()-start)
    rs(n_segs, f"{n_words:,}", 0, num_clips, 35)

    clips = find_best_moments(transcript, num_clips=num_clips, clip_duration=clip_duration)
    clips = score_clips(clips)

    for i,c in enumerate(clips):
        clip_titles[i] = c.get('title', f"Clip {i+1}")
        clip_subs[i]   = (f"{c['start']}s → {c['end']}s · "
                          f"{int(c['end']-c['start'])}s · "
                          f"{platform} · {settings['speed_label']}")
        clip_scores[i] = c.get('virality_score', 50)

    elapsed = time.time()-start
    rc(65,"✅ AI analysis complete")
    rp('done','done','pending','pending',
       f"Done · {n_segs} segments · {n_words:,} words",
       f"Done · {len(clips)} moments found",
       'FFmpeg + processing','Thumbnail gen',
       100,100,0,0, elapsed)
    rs(n_segs, f"{n_words:,}", 0, num_clips, 8); rcp()

    # ══ STEP 3: Cut + Process clips ══════════════════
    successful = []
    for i, clip in enumerate(clips):
        clip_states[i] = 'active'
        p3 = int((i/num_clips)*100)
        rc(65 + int(25*(i/num_clips)), f"✂️ Processing clip {i+1} of {num_clips}…")
        rp('done','done','active','pending',
           f"Done · {n_segs} segments · {n_words:,} words",
           f"Done · {len(clips)} moments found",
           f"Clip {i+1} of {num_clips} — speed · subtitles · platform…",
           'Thumbnail gen',
           100,100,p3,0, time.time()-start)
        rs(n_segs, f"{n_words:,}", i, num_clips, 55); rcp()

        result = cut_and_process_clip(
            input_video   = video_path,
            clip          = clip,
            clips_folder  = clips_folder,
            segments      = segments,
            speed         = speed,
            platform      = platform,
            add_subtitles = add_subtitles,
            font_name     = settings.get('font_name','Arial'),
            font_size     = settings.get('font_size','Medium'),
            font_color    = settings.get('font_color','White'),
            outline_color = settings.get('outline_color','Black'),
            position      = settings.get('position','Bottom Center'),
            bold          = settings.get('bold', False),
            add_thumbnail = False,   # thumbnails in step 4
            thumb_folder  = thumb_folder,
        )

        clip_states[i] = 'done' if result.get('output_path') else 'pending'
        if result.get('output_path'):
            successful.append(result)
        rs(n_segs, f"{n_words:,}", i+1, num_clips, 40); rcp()

    # ══ STEP 4: Thumbnails ════════════════════════════
    elapsed = time.time()-start
    rc(90,"🖼️ Generating thumbnails…")
    rp('done','done','done','active',
       f"Done · {n_segs} segments · {n_words:,} words",
       f"Done · {len(clips)} moments found",
       f"Done · {len(successful)} clips saved",
       f"Generating {len(successful)} thumbnails…",
       100,100,100,30, elapsed)
    rs(n_segs, f"{n_words:,}", len(successful), num_clips, 15)

    if add_thumbnail:
        from thumbnailer import generate_thumbnail
        os.makedirs(thumb_folder, exist_ok=True)
        for clip in successful:
            if clip.get('output_path') and os.path.exists(clip['output_path']):
                num   = clip.get('clip_number',1)
                safe  = "".join(c for c in clip.get('title','clip')
                                if c.isalnum() or c in ' -_').strip().replace(' ','_')[:28]
                t_out = os.path.join(thumb_folder, f"thumb_{num:02d}_{safe}.jpg")
                clip['thumbnail_path'] = generate_thumbnail(
                    clip_path      = clip['output_path'],
                    title          = clip.get('title', f"Clip {num}"),
                    clip_number    = num,
                    virality_score = clip.get('virality_score', 70),
                    platform       = platform,
                    output_path    = t_out,
                )

    # ══ Done ══════════════════════════════════════════
    elapsed = time.time()-start
    m2,s2   = divmod(int(elapsed),60)
    rc(100,"🎉 All done!")
    rp('done','done','done','done',
       f"Done · {n_segs} segments · {n_words:,} words",
       f"Done · {len(clips)} moments found",
       f"Done · {len(successful)} clips saved",
       "Done ✓",
       100,100,100,100, elapsed)
    rs(n_segs, f"{n_words:,}", len(successful), num_clips, 0); rcp()

    with open(os.path.join(session,'results.json'),'w') as f:
        json.dump({'video':os.path.basename(video_path),'clips':successful},f,indent=2)
    st.session_state.results = {'successful':successful,'session_folder':session}

    done_ph.markdown(f"""<div class="done-banner">
      <i class="ti ti-circle-check"></i>
      <div>
        <div class="done-title">All {len(successful)} clips ready in {m2}m {s2}s</div>
        <div class="done-sub">{session} · No watermark · No expiry · Check Results tab ➜</div>
      </div></div>""", unsafe_allow_html=True)


# ── Session state ─────────────────────────────────────────
for k,v in [('results',None),('transcript',None),('yt_info',None),('sys_status',None)]:
    if k not in st.session_state: st.session_state[k]=v

# ── Imports for option lists ──────────────────────────────
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from subtitler          import get_font_options, get_color_options, get_outline_options, get_size_options, get_position_options
    from platform_optimizer import get_platform_names, get_speed_options, get_speed_value
    MODULES_OK = True
except:
    MODULES_OK = False
    def get_font_options():     return ["Arial","Impact","Roboto","Comic Sans","Bebas Neue"]
    def get_color_options():    return ["White","Yellow","Black","Red","Green","Blue"]
    def get_outline_options():  return ["Black","White","None"]
    def get_size_options():     return ["Small","Medium","Large"]
    def get_position_options(): return ["Bottom Center","Top Center","Middle Center"]
    def get_platform_names():   return ["Normal","YouTube Shorts","Instagram Reels"]
    def get_speed_options():    return ["0.5x — Slow motion","0.75x — Slightly slow","1x — Normal","1.5x — Slightly fast","2x — Fast"]
    def get_speed_value(l):     return {"0.5x — Slow motion":0.5,"0.75x — Slightly slow":0.75,"1x — Normal":1.0,"1.5x — Slightly fast":1.5,"2x — Fast":2.0}.get(l,1.0)


# ══════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════
with st.sidebar:
    # ── Whisper ───────────────────────────────────────
    st.markdown('<div class="sidebar-label">Whisper model</div>', unsafe_allow_html=True)
    whisper_model = st.selectbox("Model",["tiny","base","small","medium","large"],index=4,label_visibility="collapsed")
    st.caption({"tiny":"⚡ Fastest","base":"🚀 Fast","small":"⚖️ Balanced","medium":"🎯 Accurate","large":"🏆 Best"}[whisper_model])

    # ── Clip settings ─────────────────────────────────
    st.markdown('<div class="sidebar-label">Clip settings</div>', unsafe_allow_html=True)
    num_clips     = st.slider("Clips",1,15,5)
    clip_duration = st.slider("Clip length (s)",15,180,60,step=5)

    # ── Speed ─────────────────────────────────────────
    st.markdown('<div class="sidebar-label">⚡ Speed control</div>', unsafe_allow_html=True)
    speed_label = st.selectbox("Speed", get_speed_options(), index=2, label_visibility="collapsed")
    speed_val   = get_speed_value(speed_label)

    # ── Platform ──────────────────────────────────────
    st.markdown('<div class="sidebar-label">📱 Platform optimizer</div>', unsafe_allow_html=True)
    platform = st.selectbox("Platform", get_platform_names(), index=0, label_visibility="collapsed")
    platform_desc = {
        "Normal":           "🎬 Original resolution",
        "YouTube Shorts":   "▶️ 1080×1920 · max 60s · 8Mbps",
        "Instagram Reels":  "◉ 1080×1920 · max 90s · 3.5Mbps",
    }
    st.caption(platform_desc.get(platform,""))

    # ── Subtitles ─────────────────────────────────────
    st.markdown('<div class="sidebar-label">📝 Subtitles</div>', unsafe_allow_html=True)
    add_subtitles = st.toggle("Burn subtitles into clips", value=False)
    if add_subtitles:
        font_name     = st.selectbox("Font style",    get_font_options(),     label_visibility="collapsed")
        font_color    = st.selectbox("Font color",    get_color_options(),    label_visibility="collapsed")
        outline_color = st.selectbox("Outline color", get_outline_options(),  label_visibility="collapsed")
        font_size     = st.selectbox("Font size",     get_size_options(),     index=1, label_visibility="collapsed")
        position      = st.selectbox("Position",      get_position_options(), label_visibility="collapsed")
        bold          = st.checkbox("Bold text", value=False)
        st.markdown(f"""<div class="sub-preview">
            Preview: <strong style="font-size:{'12px' if font_size=='Small' else '15px' if font_size=='Medium' else '18px'};
            color:{'#fff' if font_color=='White' else '#fbbf24' if font_color=='Yellow' else '#4ade80' if font_color=='Green' else '#f87171' if font_color=='Red' else '#60a5fa'}">
            This is how your subtitles will look</strong>
            <br><span style="font-size:11px;color:#4a4a70">Font: {font_name} · {font_size} · {position}</span>
        </div>""", unsafe_allow_html=True)
    else:
        font_name="Arial"; font_color="White"; outline_color="Black"
        font_size="Medium"; position="Bottom Center"; bold=False

    # ── Thumbnails ────────────────────────────────────
    st.markdown('<div class="sidebar-label">🖼️ Thumbnails</div>', unsafe_allow_html=True)
    add_thumbnail = st.toggle("Generate thumbnails", value=True)

    # ── Output folder ─────────────────────────────────
    st.markdown('<div class="sidebar-label">Output folder</div>', unsafe_allow_html=True)
    output_folder = st.text_input("Folder", value="output_clips", label_visibility="collapsed")

    # ── System check ──────────────────────────────────
    st.markdown('<div class="sidebar-label">System check</div>', unsafe_allow_html=True)
    if st.button("Check system", use_container_width=True):
        import torch
        st.session_state.sys_status = {
            'ffmpeg': check_ffmpeg(), 'whisper': True,
            'cuda': torch.cuda.is_available(),
            'gpu': torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU',
            'ollama': check_ollama(),
        }
    if st.session_state.sys_status:
        s=st.session_state.sys_status
        for name,ok in [("FFmpeg",s['ffmpeg']),("Whisper",s['whisper']),("CUDA GPU",s['cuda']),("Ollama",s['ollama'])]:
            st.markdown(f"{'🟢' if ok else '🔴'} **{name}**")
        st.caption(f"GPU: {s['gpu']}")


# ══════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════
st.markdown("""
<div class="app-header">
  <div>
    <div class="app-title">🎬 Video Clipper Pro</div>
    <div class="app-sub">Local · Free · No watermark · No expiry</div>
    <div class="badge-row">
      <span class="bdg bdg-purple">Whisper AI</span>
      <span class="bdg bdg-teal">Ollama LLM</span>
      <span class="bdg bdg-amber">FFmpeg</span>
      <span class="bdg bdg-blue">YouTube</span>
      <span class="bdg bdg-pink">Subtitles</span>
      <span class="bdg bdg-red">Thumbnails</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📤  Upload & Generate",
    "🔗  YouTube Link",
    "📋  Transcript",
    "🎬  Results"
])

# Build shared settings dict
def get_settings():
    return {
        'whisper_model': whisper_model,
        'num_clips':     num_clips,
        'clip_duration': clip_duration,
        'platform':      platform,
        'speed':         speed_val,
        'speed_label':   speed_label,
        'output_folder': output_folder,
        'add_subtitles': add_subtitles,
        'font_name':     font_name,
        'font_size':     font_size,
        'font_color':    font_color,
        'outline_color': outline_color,
        'position':      position,
        'bold':          bold,
        'add_thumbnail': add_thumbnail,
    }

def launch_pipeline(video_path):
    overall_ph=st.empty(); pipeline_ph=st.empty()
    stats_ph=st.empty();   clips_ph=st.empty(); done_ph=st.empty()
    run_full_pipeline(video_path, get_settings(),
                      overall_ph, pipeline_ph, stats_ph, clips_ph, done_ph)


# ══════════════════════════════════════════════════════════
# TAB 1 — Upload
# ══════════════════════════════════════════════════════════
with tab1:

    # ── Row 1: Upload ─────────────────────────────────
    uploaded = st.file_uploader("Drop video here", type=["mp4","mkv","avi","mov","webm","m4v"])
    manual   = st.text_input("Or enter full file path",
                             placeholder="E:\\AI VideoClipper\\input_videos\\video.mp4")
    video_path=None
    if uploaded:       video_path=save_uploaded(uploaded)
    elif manual and os.path.exists(manual): video_path=manual
    elif manual: st.markdown('<div class="err-banner">❌ File not found</div>',unsafe_allow_html=True)
    if video_path: st.markdown(f'<div class="file-path">📁 {video_path}</div>',unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 2: Clip Settings (sliders defined FIRST) ──
    st.markdown("""<div style="font-size:11px;font-weight:700;color:#4a4a70;
    letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px;">
    ⚙️ Clip Settings</div>""", unsafe_allow_html=True)

    cs1, cs2, cs3, cs4 = st.columns(4, gap="medium")

    with cs1:
        st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
        border-radius:12px;padding:16px 18px;">
        <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
        letter-spacing:.08em;margin-bottom:8px;">🎬 Number of clips</div>""",
        unsafe_allow_html=True)
        main_num_clips = st.slider("Clips", 1, 15, num_clips,
                                   label_visibility="collapsed", key="main_num_clips")
        st.markdown(f"""<div style="font-size:28px;font-weight:700;
        font-family:'Space Grotesk',sans-serif;color:#a78bfa;
        margin-top:4px;">{main_num_clips}</div>
        <div style="font-size:11px;color:#4a4a70;">clips will be generated</div>
        </div>""", unsafe_allow_html=True)

    with cs2:
        st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
        border-radius:12px;padding:16px 18px;">
        <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
        letter-spacing:.08em;margin-bottom:8px;">⏱️ Clip duration</div>""",
        unsafe_allow_html=True)
        main_clip_dur = st.slider("Duration", 15, 180, clip_duration, step=5,
                                  label_visibility="collapsed", key="main_clip_dur")
        st.markdown(f"""<div style="font-size:28px;font-weight:700;
        font-family:'Space Grotesk',sans-serif;color:#34d399;
        margin-top:4px;">{main_clip_dur}s</div>
        <div style="font-size:11px;color:#4a4a70;">per clip</div>
        </div>""", unsafe_allow_html=True)

    with cs3:
        st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
        border-radius:12px;padding:16px 18px;">
        <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
        letter-spacing:.08em;margin-bottom:8px;">📱 Platform</div>""",
        unsafe_allow_html=True)
        main_platform = st.selectbox("Platform", get_platform_names(),
                                     index=get_platform_names().index(platform),
                                     label_visibility="collapsed", key="main_platform")
        plat_icon = {"Normal":"🎬","YouTube Shorts":"▶️","Instagram Reels":"◉"}.get(main_platform,"🎬")
        plat_desc_short = {"Normal":"Original resolution","YouTube Shorts":"1080×1920 · max 60s","Instagram Reels":"1080×1920 · max 90s"}.get(main_platform,"")
        st.markdown(f"""<div style="font-size:18px;margin-top:8px;font-weight:600;color:#e2e2f0;">{plat_icon} {main_platform}</div>
        <div style="font-size:11px;color:#4a4a70;margin-top:4px;">{plat_desc_short}</div>
        </div>""", unsafe_allow_html=True)

    with cs4:
        st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
        border-radius:12px;padding:16px 18px;">
        <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
        letter-spacing:.08em;margin-bottom:8px;">⚡ Speed</div>""",
        unsafe_allow_html=True)
        main_speed_label = st.selectbox("Speed", get_speed_options(),
                                        index=get_speed_options().index(speed_label),
                                        label_visibility="collapsed", key="main_speed")
        main_speed_val = get_speed_value(main_speed_label)
        spd_color = "#fbbf24" if main_speed_val != 1.0 else "#34d399"
        st.markdown(f"""<div style="font-size:28px;font-weight:700;
        font-family:'Space Grotesk',sans-serif;color:{spd_color};
        margin-top:4px;">{main_speed_val}x</div>
        <div style="font-size:11px;color:#4a4a70;">playback speed</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 3: Video info card (reads correct slider values) ──
    if video_path and os.path.exists(video_path):
        info = get_video_info_local(video_path)
        total_s = main_num_clips * main_clip_dur
        plat_badge = {"Normal":"bdg-amber","YouTube Shorts":"bdg-red","Instagram Reels":"bdg-pink"}.get(main_platform,"bdg-amber")
        st.markdown(f"""<div class="vid-card">
          <div class="vid-thumb"><i class="ti ti-video"></i></div>
          <div style="flex:1;min-width:0">
            <div class="vid-name">{os.path.basename(video_path)}</div>
            <div class="vid-meta">{info['dur_str']} · {info['size_mb']} MB</div>
            <div class="badge-row" style="margin-top:8px">
              <span class="bdg bdg-purple">🎬 {main_num_clips} clips</span>
              <span class="bdg bdg-teal">⏱️ {main_clip_dur}s each</span>
              <span class="bdg {plat_badge}">📱 {main_platform}</span>
              <span class="bdg bdg-blue">⚡ {main_speed_val}x</span>
              <span class="bdg bdg-blue">🕐 {total_s}s total output</span>
            </div>
          </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 3: Subtitle + Thumbnail toggles ──────────
    st.markdown("""<div style="font-size:11px;font-weight:700;color:#4a4a70;
    letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px;">
    🎨 Output Options
    </div>""", unsafe_allow_html=True)

    oo1, oo2, oo3 = st.columns(3, gap="medium")

    with oo1:
        st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
        border-radius:12px;padding:16px 18px;">
        <div style="font-size:13px;font-weight:600;color:#e2e2f0;margin-bottom:10px;">
        📝 Subtitles</div>""", unsafe_allow_html=True)
        main_add_subs = st.toggle("Burn subtitles", value=add_subtitles, key="main_subs")
        if main_add_subs:
            main_font_name  = st.selectbox("Font",     get_font_options(),    key="m_font",    label_visibility="collapsed")
            main_font_color = st.selectbox("Color",    get_color_options(),   key="m_fcolor",  label_visibility="collapsed")
            main_outline    = st.selectbox("Outline",  get_outline_options(), key="m_outline", label_visibility="collapsed")
            main_font_size  = st.selectbox("Size",     get_size_options(),    index=1, key="m_fsize", label_visibility="collapsed")
            main_position   = st.selectbox("Position", get_position_options(),key="m_pos",     label_visibility="collapsed")
            main_bold       = st.checkbox("Bold", key="m_bold")
            fc_preview = {'White':'#fff','Yellow':'#fbbf24','Red':'#f87171','Green':'#4ade80','Blue':'#60a5fa','Black':'#333','Cyan':'#2dd4bf','Pink':'#f472b6'}.get(main_font_color,'#fff')
            fs_preview = {'Small':'12px','Medium':'15px','Large':'19px'}.get(main_font_size,'15px')
            fw_preview = 'bold' if main_bold else 'normal'
            st.markdown(f"""<div style="background:#0a0a12;border:1px solid #1c1c30;
            border-radius:8px;padding:8px 12px;margin-top:8px;font-size:{fs_preview};
            color:{fc_preview};font-weight:{fw_preview};font-style:italic;">
            Sample subtitle text</div>""", unsafe_allow_html=True)
        else:
            main_font_name="Arial"; main_font_color="White"; main_outline="Black"
            main_font_size="Medium"; main_position="Bottom Center"; main_bold=False
            st.markdown("""<div style="font-size:12px;color:#3a3a60;margin-top:4px;">
            Toggle on to add styled subtitles</div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with oo2:
        st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
        border-radius:12px;padding:16px 18px;">
        <div style="font-size:13px;font-weight:600;color:#e2e2f0;margin-bottom:10px;">
        🖼️ Thumbnails</div>""", unsafe_allow_html=True)
        main_add_thumb = st.toggle("Generate thumbnails", value=add_thumbnail, key="main_thumb")
        if main_add_thumb:
            st.markdown("""<div style="font-size:12px;color:#34d399;margin-top:8px;">
            ✅ Auto-generates a styled thumbnail for each clip with title + virality score badge
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""<div style="font-size:12px;color:#3a3a60;margin-top:4px;">
            Toggle on to generate thumbnails</div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with oo3:
        st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
        border-radius:12px;padding:16px 18px;">
        <div style="font-size:13px;font-weight:600;color:#e2e2f0;margin-bottom:10px;">
        📊 Summary</div>""", unsafe_allow_html=True)
        total_dur = main_num_clips * main_clip_dur
        plat_icon2 = {"Normal":"🎬","YouTube Shorts":"▶️","Instagram Reels":"◉"}.get(main_platform,"🎬")
        st.markdown(f"""
        <div style="font-size:12px;color:#a0a0c0;line-height:2;">
          🎬 <b style="color:#e2e2f0">{main_num_clips}</b> clips<br>
          ⏱️ <b style="color:#e2e2f0">{main_clip_dur}s</b> each
          = <b style="color:#34d399">{total_dur}s total</b><br>
          {plat_icon2} <b style="color:#e2e2f0">{main_platform}</b><br>
          ⚡ <b style="color:#fbbf24">{main_speed_val}x</b> speed<br>
          📝 Subtitles: <b style="color:#{'34d399' if main_add_subs else '3a3a60'}">{'ON' if main_add_subs else 'OFF'}</b><br>
          🖼️ Thumbnails: <b style="color:#{'34d399' if main_add_thumb else '3a3a60'}">{'ON' if main_add_thumb else 'OFF'}</b>
        </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Generate button ───────────────────────────────
    if video_path and os.path.exists(video_path):
        if st.button("🚀  Generate clips", use_container_width=True, key="btn_upload"):
            # Override settings with main screen values
            num_clips     = main_num_clips
            clip_duration = main_clip_dur
            platform      = main_platform
            speed_val     = main_speed_val
            speed_label   = main_speed_label
            add_subtitles = main_add_subs
            font_name     = main_font_name
            font_size     = main_font_size
            font_color    = main_font_color
            outline_color = main_outline
            position      = main_position
            bold          = main_bold
            add_thumbnail = main_add_thumb
            launch_pipeline(video_path)
    else:
        st.markdown("""<div style="text-align:center;padding:40px 0;color:#3a3a60">
          <div style="font-size:52px;margin-bottom:12px">📹</div>
          <div>Upload a video or paste a file path above to get started</div></div>""",
          unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# TAB 2 — YouTube
# ══════════════════════════════════════════════════════════
with tab2:
    st.markdown("""<div class="info-banner">
      ℹ️ Paste a YouTube URL → Fetch info → set clip options below → Download & Generate
    </div>""", unsafe_allow_html=True)

    # ── URL input ─────────────────────────────────────
    yt_url = st.text_input("YouTube URL", placeholder="https://www.youtube.com/watch?v=...",
                           label_visibility="collapsed")
    if yt_url:
        if st.button("🔍  Fetch video info", key="btn_fetch"):
            try:
                with st.spinner("Fetching…"):
                    st.session_state.yt_info = get_yt_info(yt_url)
            except Exception as e:
                st.markdown(f'<div class="err-banner">❌ {e}</div>', unsafe_allow_html=True)

    if st.session_state.yt_info:
        info=st.session_state.yt_info

        # Video preview row
        c1,c2=st.columns([1,2],gap="large")
        with c1:
            if info['thumbnail']: st.image(info['thumbnail'],use_container_width=True)
        with c2:
            st.markdown(f"""<div class="vid-card" style="flex-direction:column;align-items:flex-start">
              <div class="vid-name" style="white-space:normal">{info['title']}</div>
              <div class="vid-meta" style="margin-top:6px">
                📺 {info['channel']} · ⏱️ {info['dur_str']} · 👁️ {info['views']:,} views
              </div></div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Clip settings for YouTube tab ─────────────
        st.markdown("""<div style="font-size:11px;font-weight:700;color:#4a4a70;
        letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px;">
        ⚙️ Clip Settings</div>""", unsafe_allow_html=True)

        yc1, yc2, yc3, yc4 = st.columns(4, gap="medium")

        with yc1:
            st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
            border-radius:12px;padding:16px 18px;">
            <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
            letter-spacing:.08em;margin-bottom:8px;">🎬 Number of clips</div>""",
            unsafe_allow_html=True)
            yt_num_clips = st.slider("YT Clips", 1, 15, num_clips,
                                     label_visibility="collapsed", key="yt_num_clips")
            st.markdown(f"""<div style="font-size:22px;font-weight:700;
            font-family:'Space Grotesk',sans-serif;color:#a78bfa;">{yt_num_clips}</div>
            <div style="font-size:11px;color:#4a4a70;">clips</div></div>""",
            unsafe_allow_html=True)

        with yc2:
            st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
            border-radius:12px;padding:16px 18px;">
            <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
            letter-spacing:.08em;margin-bottom:8px;">⏱️ Clip duration</div>""",
            unsafe_allow_html=True)
            yt_clip_dur = st.slider("YT Duration", 15, 180, clip_duration, step=5,
                                    label_visibility="collapsed", key="yt_clip_dur")
            st.markdown(f"""<div style="font-size:22px;font-weight:700;
            font-family:'Space Grotesk',sans-serif;color:#34d399;">{yt_clip_dur}s</div>
            <div style="font-size:11px;color:#4a4a70;">per clip</div></div>""",
            unsafe_allow_html=True)

        with yc3:
            st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
            border-radius:12px;padding:16px 18px;">
            <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
            letter-spacing:.08em;margin-bottom:8px;">📱 Platform</div>""",
            unsafe_allow_html=True)
            yt_platform = st.selectbox("YT Platform", get_platform_names(),
                                       index=get_platform_names().index(platform),
                                       label_visibility="collapsed", key="yt_platform")
            plat_icon_yt = {"Normal":"🎬","YouTube Shorts":"▶️","Instagram Reels":"◉"}.get(yt_platform,"🎬")
            plat_desc_yt = {"Normal":"Original res","YouTube Shorts":"1080×1920","Instagram Reels":"1080×1920"}.get(yt_platform,"")
            st.markdown(f"""<div style="font-size:16px;margin-top:6px;">{plat_icon_yt}</div>
            <div style="font-size:11px;color:#4a4a70;">{plat_desc_yt}</div></div>""",
            unsafe_allow_html=True)

        with yc4:
            st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
            border-radius:12px;padding:16px 18px;">
            <div style="font-size:11px;color:#4a4a70;text-transform:uppercase;
            letter-spacing:.08em;margin-bottom:8px;">⚡ Speed</div>""",
            unsafe_allow_html=True)
            yt_speed_label = st.selectbox("YT Speed", get_speed_options(),
                                          index=get_speed_options().index(speed_label),
                                          label_visibility="collapsed", key="yt_speed")
            yt_speed_val = get_speed_value(yt_speed_label)
            spd_color_yt = "#fbbf24" if yt_speed_val != 1.0 else "#5a5a80"
            st.markdown(f"""<div style="font-size:22px;font-weight:700;
            font-family:'Space Grotesk',sans-serif;color:{spd_color_yt};">{yt_speed_val}x</div>
            <div style="font-size:11px;color:#4a4a70;">speed</div></div>""",
            unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Output options ────────────────────────────
        st.markdown("""<div style="font-size:11px;font-weight:700;color:#4a4a70;
        letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px;">
        🎨 Output Options</div>""", unsafe_allow_html=True)

        yo1, yo2, yo3 = st.columns(3, gap="medium")

        with yo1:
            st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
            border-radius:12px;padding:16px 18px;">
            <div style="font-size:13px;font-weight:600;color:#e2e2f0;margin-bottom:10px;">
            📝 Subtitles</div>""", unsafe_allow_html=True)
            yt_add_subs = st.toggle("Burn subtitles", value=add_subtitles, key="yt_subs")
            if yt_add_subs:
                yt_font_name  = st.selectbox("Font",     get_font_options(),    key="yt_font",    label_visibility="collapsed")
                yt_font_color = st.selectbox("Color",    get_color_options(),   key="yt_fcolor",  label_visibility="collapsed")
                yt_outline    = st.selectbox("Outline",  get_outline_options(), key="yt_outline", label_visibility="collapsed")
                yt_font_size  = st.selectbox("Size",     get_size_options(),    index=1, key="yt_fsize", label_visibility="collapsed")
                yt_position   = st.selectbox("Position", get_position_options(),key="yt_pos",     label_visibility="collapsed")
                yt_bold       = st.checkbox("Bold", key="yt_bold")
                fc_yt = {'White':'#fff','Yellow':'#fbbf24','Red':'#f87171','Green':'#4ade80','Blue':'#60a5fa','Black':'#333','Cyan':'#2dd4bf','Pink':'#f472b6'}.get(yt_font_color,'#fff')
                fs_yt = {'Small':'12px','Medium':'15px','Large':'19px'}.get(yt_font_size,'15px')
                fw_yt = 'bold' if yt_bold else 'normal'
                st.markdown(f"""<div style="background:#0a0a12;border:1px solid #1c1c30;
                border-radius:8px;padding:8px 12px;margin-top:8px;font-size:{fs_yt};
                color:{fc_yt};font-weight:{fw_yt};font-style:italic;">
                Sample subtitle text</div>""", unsafe_allow_html=True)
            else:
                yt_font_name="Arial"; yt_font_color="White"; yt_outline="Black"
                yt_font_size="Medium"; yt_position="Bottom Center"; yt_bold=False
                st.markdown("""<div style="font-size:12px;color:#3a3a60;margin-top:4px;">
                Toggle on to add subtitles</div>""", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with yo2:
            st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
            border-radius:12px;padding:16px 18px;">
            <div style="font-size:13px;font-weight:600;color:#e2e2f0;margin-bottom:10px;">
            🖼️ Thumbnails</div>""", unsafe_allow_html=True)
            yt_add_thumb = st.toggle("Generate thumbnails", value=add_thumbnail, key="yt_thumb")
            st.markdown("""<div style="font-size:12px;color:#34d399;margin-top:8px;">
            ✅ Auto thumbnail per clip</div>""" if yt_add_thumb else
            """<div style="font-size:12px;color:#3a3a60;margin-top:4px;">Toggle on</div>""",
            unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with yo3:
            st.markdown("""<div style="background:#0d0d1c;border:1px solid #1c1c30;
            border-radius:12px;padding:16px 18px;">
            <div style="font-size:13px;font-weight:600;color:#e2e2f0;margin-bottom:10px;">
            📊 Summary</div>""", unsafe_allow_html=True)
            yt_total = yt_num_clips * yt_clip_dur
            plat_icon_yt2 = {"Normal":"🎬","YouTube Shorts":"▶️","Instagram Reels":"◉"}.get(yt_platform,"🎬")
            st.markdown(f"""<div style="font-size:12px;color:#a0a0c0;line-height:2;">
              🎬 <b style="color:#e2e2f0">{yt_num_clips}</b> clips<br>
              ⏱️ <b style="color:#e2e2f0">{yt_clip_dur}s</b> each = <b style="color:#34d399">{yt_total}s total</b><br>
              {plat_icon_yt2} <b style="color:#e2e2f0">{yt_platform}</b><br>
              ⚡ <b style="color:#fbbf24">{yt_speed_val}x</b> speed<br>
              📝 Subtitles: <b style="color:#{'34d399' if yt_add_subs else '3a3a60'}">{'ON' if yt_add_subs else 'OFF'}</b><br>
              🖼️ Thumbnails: <b style="color:#{'34d399' if yt_add_thumb else '3a3a60'}">{'ON' if yt_add_thumb else 'OFF'}</b>
            </div>""", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Download + Generate button ────────────────
        if st.button("⬇️  Download & Generate clips", use_container_width=True, key="btn_yt"):
            # Override settings with YouTube tab values
            num_clips     = yt_num_clips
            clip_duration = yt_clip_dur
            platform      = yt_platform
            speed_val     = yt_speed_val
            speed_label   = yt_speed_label
            add_subtitles = yt_add_subs
            font_name     = yt_font_name
            font_size     = yt_font_size
            font_color    = yt_font_color
            outline_color = yt_outline
            position      = yt_position
            bold          = yt_bold
            add_thumbnail = yt_add_thumb

            dl_ph=st.empty()
            dl_ph.markdown("""<div class="dl-progress">
              <div class="dl-title"><span class="pulse-dot"></span>Connecting to YouTube…</div>
              <div class="bar-track" style="margin:8px 0"><div class="bar-fill" style="width:5%"></div></div>
            </div>""", unsafe_allow_html=True)
            try:
                local_path=download_yt(yt_url,progress_ph=dl_ph)
            except Exception as e:
                dl_ph.markdown(f'<div class="err-banner">❌ Download failed: {e}</div>',unsafe_allow_html=True)
                st.stop()
            dl_ph.markdown(f"""<div class="done-banner">
              <i class="ti ti-circle-check"></i>
              <div><div class="done-title">Downloaded!</div>
              <div class="done-sub">{local_path}</div></div></div>""", unsafe_allow_html=True)
            time.sleep(1)
            st.markdown("---")
            launch_pipeline(local_path)

    elif not yt_url:
        st.markdown("""<div style="text-align:center;padding:60px 0;color:#3a3a60">
          <div style="font-size:52px;margin-bottom:12px">🔗</div>
          <div>Paste a YouTube link above</div></div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# TAB 3 — Transcript
# ══════════════════════════════════════════════════════════
with tab3:
    if st.session_state.transcript:
        t=st.session_state.transcript
        c1,c2=st.columns(2)
        c1.metric("Lines", len(t.strip().splitlines()))
        c2.metric("Words", f"{len(t.split()):,}")
        st.markdown(f'<div class="transcript-box">{t}</div>', unsafe_allow_html=True)
        st.download_button("⬇️  Download transcript", data=t, file_name="transcript.txt",
                           mime="text/plain", use_container_width=True)
    else:
        st.markdown("""<div style="text-align:center;padding:60px 0;color:#3a3a60">
          <div style="font-size:52px;margin-bottom:12px">📋</div>
          <div>Transcript appears here after processing</div></div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# TAB 4 — Results
# ══════════════════════════════════════════════════════════
with tab4:
    if st.session_state.results:
        res=st.session_state.results; clips=res.get('successful',[]); session=res.get('session_folder','')
        COLORS=["#4ade80","#60a5fa","#fbbf24","#f472b6","#a78bfa","#fb923c","#2dd4bf"]

        st.markdown(f"""<div class="stats-row">
          {stat_card(len(clips),'Clips')}{stat_card(0,'Watermarks')}
          {stat_card('∞','Expiry')}{stat_card('Local','Storage')}
        </div>""", unsafe_allow_html=True)
        st.markdown(f'<div class="file-path">📁 {session}</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        for i,clip in enumerate(clips):
            score=clip.get('virality_score',50); title=clip.get('title',f"Clip {i+1}")
            start=clip.get('start',0); end=clip.get('end',0); reason=clip.get('reason','')
            opath=clip.get('output_path',''); fname=clip.get('output_filename','')
            tpath=clip.get('thumbnail_path','')
            color=COLORS[i%len(COLORS)]
            sc="#4ade80" if score>=75 else "#fbbf24" if score>=50 else "#f87171"

            st.markdown(f"""<div class="result-clip-card">
              <div class="result-clip-header">
                <div>
                  <div style="font-size:15px;font-weight:600;color:#e2e2f0">#{i+1} — {title}</div>
                  <div style="font-size:12px;color:#5a5a80;margin-top:3px">
                    {start}s → {end}s · {int(end-start)}s · {reason}
                  </div>
                </div>
                <div style="text-align:right">
                  <div style="font-size:24px;font-weight:700;font-family:'Space Grotesk',sans-serif;color:{sc}">{score}</div>
                  <div style="font-size:10px;color:#3a3a60;text-transform:uppercase">Virality score</div>
                  <div style="width:80px;height:4px;background:#1c1c30;border-radius:2px;overflow:hidden;margin-top:5px;margin-left:auto">
                    <div style="width:{score}%;height:4px;background:{sc};border-radius:2px"></div>
                  </div>
                </div>
              </div></div>""", unsafe_allow_html=True)

            # Show video + thumbnail side by side
            has_video = opath and os.path.exists(opath)
            has_thumb = tpath and os.path.exists(tpath)

            if has_video or has_thumb:
                cols = st.columns([3,2,1] if has_thumb else [3,1])
                with cols[0]:
                    if has_video: st.video(opath)
                if has_thumb:
                    with cols[1]:
                        st.image(tpath, caption="Thumbnail", use_container_width=True)
                with cols[-1]:
                    if has_video:
                        with open(opath,'rb') as f:
                            st.download_button("⬇️ Clip", data=f, file_name=fname,
                                               mime="video/mp4", key=f"dl_v_{i}",
                                               use_container_width=True)
                    if has_thumb:
                        with open(tpath,'rb') as f:
                            st.download_button("⬇️ Thumb", data=f,
                                               file_name=os.path.basename(tpath),
                                               mime="image/jpeg", key=f"dl_t_{i}",
                                               use_container_width=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # Download all ZIP
        clips_folder=os.path.join(session,'clips')
        if os.path.exists(clips_folder):
            zip_base=session+"_all"; shutil.make_archive(zip_base,'zip',session)
            if os.path.exists(zip_base+".zip"):
                with open(zip_base+".zip",'rb') as f:
                    st.download_button("⬇️  Download ALL (clips + thumbnails ZIP)",
                                       data=f,file_name="all_clips.zip",
                                       mime="application/zip",use_container_width=True)
    else:
        st.markdown("""<div style="text-align:center;padding:60px 0;color:#3a3a60">
          <div style="font-size:52px;margin-bottom:12px">🎬</div>
          <div>Your clips appear here after processing</div></div>""", unsafe_allow_html=True)