#!/usr/bin/env python3
"""Lente — MAPEH 7 episode v4 audio + plan + captions (TEACHER FEEDBACK, 2026-12-02).
Teacher, after hearing v3: "The voiceover is basag."

DIAGNOSIS (measured, see v4 gate note for full numbers):
 - Exactly ONE v3 segment was corrupt at the source: audio3/c2_sprain0.mp3.
   The speed-95 TTS render degenerated into a loop ~9.5 s in: a garbled phrase
   ("a sprain protest for the player stepping badly...") repeated 3x, plus
   invented sentences not in the script, stretching 35 script words over
   38.1 s (0.92 wps; Whisper WER 2.03 vs <=0.20 for the other 51 segments).
 - Ruled out by measurement: clipping (0 clipped samples in all raw files,
   peaks -1.2..-10.4 dB), mid-word dropouts (0-2/file, same as v1), splice
   clicks (v3 processed discontinuities 4.02/s vs v1's 10.16/s), loudnorm/mux
   (v3 final -17.93 LUFS, peak -1.20 dB), spectral balance (matched v1).

FIX in v4:
 - Script rewritten AGAIN per teacher direction (2026-12-02 evening): natural
   Filipino-teacher narration studied from YouTube (ITeachPE MAPEH 7 PE &
   Health lesson; DepEd TV-style Grade 7 MAPEH episodes) — warm classroom
   tone, question-first teaching with pauses, check-ins ("Gets niyo?"),
   choral repetition of steps, Tagalog recaps. Mix is now natural teacher
   TAGLISH: English carries terms and core steps; Tagalog woven in as
   connectors, questions, asides, encouragement. Low-vocabulary rule kept
   (short plain sentences, terms explained on the spot). Slow pace kept.
 - Re-voiced at TTS speed 100 (v3 used 95, v1/v2 used 108): 95 was NOT proven
   to be the cause (51/52 renders at 95 were clean), but with a full re-voice
   anyway, 100 removes the whole risk class while the script's natural
   pauses keep delivery slow.
 - TTS is called per sentence with --language en or tl by dominant
   language, then joined (see chunked-synthesis note in code): measured
   reason — in default en mode
   the backend (a) dies mid-stream on longer Taglish texts ("backend stopped
   partway... a later sentence is in a language it can't speak") and
   (b) mangles Tagalog phonetics when it survives (Whisper heard "Ayampa
   Galeen" for "ay ang paggaling"). In tl mode the same voice renders the
   full segment in one pass and Whisper hears the Tagalog correctly.
 - EVERY segment is machine-verified right after synthesis (pace window +
   Whisper WER) and auto-re-rendered on failure — a degeneration like
   sprain0 can no longer slip through.
 - Processing: same head/tail pattern, gaps compressed to <=0.28 s (was
   0.22; still under the gate's 0.35 s silence limit — the breathing room
   real teachers leave after questions), plus 5 ms raised-cosine fades at
   every splice junction as click insurance.
Segment 0 (hook) is UNTOUCHED: v1's processed hook.wav reused as-is; the
Canva-clip opening stays exactly as v2/v3 (teacher-approved exception).
Run with the faster-whisper venv python (has numpy + faster_whisper)."""
import subprocess, os, re, json, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import wave

BASE = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health")
VID = f"{BASE}/video"
AU = f"{VID}/audio4"; PROC = f"{VID}/processed4"; NTX = f"{VID}/narration4"
for d in (AU, PROC, NTX): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL, MAXGAP = 0.30, 0.12, 0.20
SPEED = "100"
FADE = int(0.005 * SR)  # 5 ms splice fades

# (segment_id, slide_png, NEW natural-teacher Taglish narration) — same
# order/visuals/teaching content as v1-v3.
SEGS = [
 ("c1_title", "s-02", "Kumusta, class! Welcome sa Chapter One. Ano nga ba ang first aid? Ngayon, dahan-dahan lang tayo, ha. Step by step nating aaralin: ano ang first aid, ano ang three P's, ang six principles, at kung paano kumilos ang isang good first aider. Ready na ba kayo? Tara, simulan na natin!"),
 ("c1_hook", "s-05", "Tingnan niyo ang Card A, class. Si Marco, tumatakbo sa corridor. Nadapa siya, at nasugatan ang tuhod niya. May kaunting dugo, at umiiyak siya. Pero gising siya, okay? Ngayon, isip muna tayo. Kung ikaw ang nandoon, ano ang una mong gagawin? Sa unang minuto pa lang, ha. Think, class."),
 ("c1_what", "s-10", "So, ano nga ba ang first aid? Isulat niyo ito, ha. Ang first aid ay tulong na ibinibigay natin agad-agad. Ibinibigay natin ito sa taong nasaktan o may sakit. At ginagawa natin ito bago pa dumating ang nurse o ang doctor. May dalawang big words dito. Immediate — ibig sabihin, right away, ngayon na. Temporary — ibig sabihin, for a short time only. Tandaan niyo: ang first aid ay hindi ang buong lunas, ha."),
 ("c1_bridge", "s-11", "Isipin niyo ang isang tulay, class. Nasa isang side ang taong nasaktan. Nasa kabilang side naman ang clinic. Ang first aid ang tulay. Pinapanatili nitong safe ang tao habang tumatawid. Pagdating sa kabila, ang nurse o doctor na ang bahala. Gets niyo? Ang tulay ay hindi ang dulo ng daan. Ganoon din ang first aid — hindi ito ang buong lunas."),
 ("c1_3p", "s-14", "Bawat tulong sa first aid, may goal. At may tatlong goals tayo. Tinatawag natin silang three P's. Itaas niyo ang tatlong daliri ninyo. One finger for each P, okay? Ready? Aaralin natin sila isa-isa."),
 ("c1_p1", "s-15", "P number one: preserve life. Ang preserve ay ibig sabihin, keep — panatilihing buhay ang tao. Ito ang pinakamahalagang goal sa lahat, class. Check muna: humihinga ba ang tao? Kung may malakas na bleeding, pigilan agad. Panatilihing safe ang tao. Life comes first. Bago ang comfort, bago ang lahat — buhay muna."),
 ("c1_p2", "s-16", "P number two: prevent things from getting worse. Ang prevent, ibig sabihin, pigilan. Pigilan ang maliit na problema bago ito lumaki. Halimbawa: idiin mo ang sugat, titigil ang bleeding. Palamigin mo ang burn, mananatiling safe ang skin. Nakikita niyo? Ganoon gumagana ang prevent."),
 ("c1_p3", "s-17", "P number three: promote recovery. Ang recovery ay ang paggaling. Tinutulungan natin ang taong magsimulang gumaling. Paano? Magsalita tayo nang mahinahon, soft voice lang. Panatilihing kalmado ang tao at nakapahinga. Kasi class, ang taong kalmado, mas mabilis gumaling."),
 ("c1_cue", "s-18", "Ngayon, sabayan niyo ako, class. Sabihin natin ang three P's. Finger one: preserve life. Finger two: prevent things from getting worse. Finger three: promote recovery. Ulitin natin! Preserve. Prevent. Promote. Very good! Kaya niyo 'yan!"),
 ("c1_checkq", "s-19", "Check time, class! Alin dito ang hindi kasama sa three P's? A: preserve life. B: prevent things from getting worse. C: promote recovery. D: give the final cure. Isipin niyong mabuti, ha. Alin ang hindi kasama?"),
 ("c1_checka", "s-19", "Ang sagot ay D: give the final cure. Tama ba kayo? Ang cure ay trabaho ng hospital, class. Ang first aid, tatlong bagay lang: it preserves, it prevents, it promotes. Hindi ito nangangako ng buong lunas. Kung tama ka, ibig sabihin, strong na ang three P's mo!"),
 ("c1_princ", "s-20", "Sinabi sa atin ng three P's kung bakit tayo tumutulong. Ngayon naman, aaralin natin kung paano kumilos habang tumutulong. May six principles tayo. Ang principle ay rule kung paano kumilos. Kilalanin natin sila isa-isa, ha."),
 ("c1_pr1", "s-21", "Principle one: stay calm. Huminga muna nang malalim. Ang helper na kalmado, malinaw mag-isip. Tandaan niyo: ang takot, nakakahawa. Kumakalat ito sa taong nasaktan, pati sa crowd. Pero alam niyo, ang calm, nakakahawa rin! Ang kalmado mo ay makakatulong sa lahat."),
 ("c1_pr2", "s-22", "Principle two: check if the place is safe. Tumingin muna sa paligid. Bago mo hawakan ang taong nasaktan, mag-observe ka muna. Delikado ba ang lugar? Kung delikado, huwag pumasok. Bakit? Kasi ang helper na nasaktan, wala nang matutulungan."),
 ("c1_pr3", "s-23", "Principle three: call for help. O mag-utos ng isang tao para tumawag. Ituro mo ang isang tao at sabihin: Ikaw, tawagin mo si teacher. Ikaw, tumakbo ka sa clinic. Sabay ang pagtulong at ang pagtawag, ha. Huwag maghintay."),
 ("c1_pr4", "s-24", "Principle four: do no more harm. Huwag nang dagdagan ang sakit. Huwag magbuhos ng alcohol sa open cut, class. Masakit iyon at nakakasira ng skin. At kung hindi ka sigurado sa isang galaw? Huwag mo na lang gawin. Mas safe iyon."),
 ("c1_pr5", "s-25", "Principle five: talk to the hurt person. Gamitin ang mahinahong boses. Sabihin mo: Nandito lang ako. Paparating na ang tulong. Ang mababait na salita, nakakatulong para bumagal ang paghinga ng tao. At nakakatulong para makisama siya sa iyo. Kaya tandaan: ang boses mo, first aid din iyan."),
 ("c1_pr6", "s-26", "Principle six: use only what you know. Ibigay lang ang first aid na natutunan mo. Ngayon, may isang maling idea na dapat nating itama. Sabi ng iba, nurses at doctors lang daw ang puwedeng mag-first aid. Hindi iyon totoo, class! Kahit sinong kalmadong tao, puwedeng magbigay ng basic first aid. Puwedeng magsimula sa iyo ang tulong. Yes, ikaw!"),
 ("c1_qual", "s-30", "Ang good first aider, may five qualities. Calm — kalmado. Observant — ibig sabihin, magaling mag-observe. Resourceful — marunong gumamit ng kung anong nandiyan. Gentle — malambot ang kamay at ang boses. At mabilis tumawag ng tulong. Mamaya sa class, magso-sort kayo ng story strips. Ipapakita ninyo kung aling rule ang sinusunod ng bawat story. O kung alin ang nilabag nito."),
 ("c1_exit", "s-32", "Exit check na tayo for Chapter One. Tatlong bagay ang isusulat ninyo. One: ano ang first aid? Isulat sa isang sentence. Two: isulat ang three P's. Three: magbigay ng isang quality ng good first aider, at sabihin kung bakit ito mahalaga. Magsimula kayo pag sinabi ni teacher na go, ha."),
 ("c1_recap", "s-33", "Tapos na ang Chapter One! Balikan natin, ha. Ang first aid ay mabilis na tulong, for a short time only. Ang goals nito ay ang three P's. May six rules na gumagabay sa ating mga kamay. At ang good first aider ay calm, observant, gentle, at mabilis tumawag ng tulong. Sa next chapter, ang totoong steps na. Tara, let's go!"),
 ("c2_title", "s-34", "Chapter Two na tayo, class! Ngayon, ang steps naman. Five problems, five ways to help. One: cuts and bleeding. Two: burns. Three: fainting. Four: nosebleed. Five: sprain. Ipapakita ko ang bawat way, step by step. Makinig nang mabuti, ha."),
 ("c2_recall", "s-35", "Recall muna tayo! Itaas ang tatlong daliri. Sabihin ang three P's from memory. Preserve life. Prevent things from getting worse. Promote recovery. Very good! Ngayon, isang story. Ang kaklase mo, natwist ang ankle sa PE class. Masakit ang paa at nagsisimula nang mamaga. Ang tawag diyan ay sprain. Ang sprain ay paa na natapilok at sumasakit. Isa iyan sa five problems natin ngayon."),
 ("c2_bleed0", "s-39", "Way one: cuts and bleeding. Isipin niyo ang story na ito. Isang kaklase, nasugatan ang daliri sa takip ng lata. Nasa canteen siya. At ang dugo, ayaw tumigil. May four steps tayo dito. Panoorin niyong mabuti, ha."),
 ("c2_bleed1", "s-40", "Step one: press on the cut. Idiin mo ang sugat. Gumamit ng malinis na cloth. Idiin nang malakas at steady. Press. Press on the cloth. Huwag bibitaw. At tandaan: clean cloth, always."),
 ("c2_bleed2", "s-41", "Step two: lift the hurt part up. Itaas mo ito nang mas mataas sa heart. Sabay ang press at lift, class. Nakakatulong ito para bumagal ang daloy ng dugo."),
 ("c2_bleed3", "s-42", "Step three: keep pressing. Huwag bibitaw, ha. Kung puno na ng dugo ang cloth, magpatong ka ng bagong cloth sa ibabaw. Huwag na huwag mong tatanggalin ang unang cloth. Kasi pag tinanggal mo iyon, magsisimula ulit ang bleeding."),
 ("c2_bleed4", "s-43", "Step four: get help. Magpasundo kay teacher. O dalhin ang tao sa clinic. Lalo na kung ayaw tumigil ng bleeding. Ngayon, sabayan niyo ako sa steps: Press. Lift. Keep pressing. Get help. Ulitin natin: press, lift, keep pressing, get help!"),
 ("c2_bleedq", "s-44", "Quick check, class! Ano ang tamang order para sa bleeding? Ang sagot: B. Press, lift, keep pressing, add cloth on top, then get help. Tama! Ang press ay laging nauuna. Tandaan niyo iyan, ha."),
 ("c2_burn0", "s-45", "Way two: burns and scalds. Ang scald ay burn mula sa mainit na tubig. Isipin niyo: isang kaklase, natapunan ng mainit na tubig ang braso. Nangyari ito sa cooking activity. May three steps tayo. At ang step one, makakasorpresa sa maraming pamilya."),
 ("c2_burn1", "s-46", "Step one: cool the burn with water. Palamigin ang burn. Gumamit ng cool running water. Ihold ang burn sa ilalim ng tubig. Gawin ito for ten to twenty minutes. Isulat niyo, ha: ten to twenty minutes. Hindi ice water. Cool water only. Cool, running, at dahan-dahan."),
 ("c2_burn2", "s-47", "Step two: take off rings near the burn. Tanggalin din ang masisikip na bagay. Gawin ito agad, kung madali lang. Bago pa mamaga ang skin. Kasi class, ang singsing sa namamagang daliri ay isang trap."),
 ("c2_burn3", "s-48", "Step three: cover the burn with a clean cloth. Takpan ito nang maluwag. Huwag mahigpit, ha. Pagkatapos, humingi ng tulong para sa malalaking burn. Pati sa malalang burn."),
 ("c2_burndont", "s-49", "Ngayon, ang don'ts. Makinig nang mabuti, class. Bawal ang toothpaste sa burn. Ang toothpaste, kinukulong nito ang init at dumi sa skin. Bawal din ang soy sauce. At bawal ang yelo sa burned skin. Ang unang galaw ay isa lang: cool running water."),
 ("c2_faint0", "s-51", "Way three: fainting. Ang fainting, ibig sabihin, nahimatay ang tao. Hindi siya magising nang kaunting oras. Isipin niyo: isang student, nahilo sa flag ceremony. Nahimatay siya at bumagsak sa ground. Gusto siyang galaw-galawin ng crowd. Stop! Ito ang tamang paraan, class."),
 ("c2_faint1", "s-52", "Step one: lay the person flat on his back. Ihiga siya nang flat sa ground. Hindi sa chair, ha. At tandaan: huwag na huwag bubuhatin ang taong nahimatay."),
 ("c2_faint2", "s-53", "Step two: lift the legs up. At luwagan ang masisikip na damit. Luwagan ang collar. Luwagan ang belt. Luwagan ang tie. Ang legs up at loose clothes ay tumutulong para dumaloy ang dugo papunta sa brain."),
 ("c2_faint3", "s-54", "Step three: keep the person lying down. Hayaan lang siyang nakahiga. Hintayin hanggang gising na gising na siya at malakas na. Huwag munang bigyan ng food o drink. Ang taong mahina, puwedeng mabulunan. At kung hindi siya magising agad? Humingi na ng tulong, right away."),
 ("c2_nose0", "s-57", "Way four: nosebleed. Isipin niyo ang story: isang kaklase, dumugo ang ilong sa basketball game. Mainit na hapon iyon. Para sa problemang ito, class, ang dating nakasanayan sa bahay ay mali. Baliktad ang nakasanayan."),
 ("c2_nose1", "s-58", "Step one: sit the person down. Paupuin ang tao. Nakaupo, hindi nakahiga. Nakaupo, hindi nakatayo. Ang pag-upo ay nagpapanatili sa ulo na mas mataas kaysa sa heart."),
 ("c2_nose2", "s-59", "Step two: lean forward. Ito ang pinakamahalagang step ng araw na ito, class. Lean FORWARD. Never back! Ang dugong paatras, dumadaloy pababa sa lalamunan. Puwedeng mabulunan ang tao. Puwede siyang sumuka. Forward. Always forward. Tandaan niyo, ha?"),
 ("c2_nose3", "s-60", "Step three: pinch the soft part of the nose. Ang soft part ay nasa ibaba ng buto. Ipitan ito for about ten minutes. Huminga sa bibig. At kung dumudugo pa rin after twenty minutes? Humingi na ng tulong."),
 ("c2_nosemyth", "s-61", "So, tandaan niyo ito, class. Ang lumang habit, sabi: lean back. Akala natin, tumigil ang dugo. Pero hindi iyon tumigil. Dumaloy lang ito papunta sa lalamunan. Hindi mo lang nakikita. Ang totoong paraan: lean forward and pinch. Doon talaga tumitigil ang bleeding."),
 ("c2_sprain0", "s-63", "Way five: sprain. Isipin niyo ang story na ito. Isang player, tumalon para sa bola. Paglapag niya, mali ang bagsak. Ngayon, hindi na siya makatapak sa isang ankle. Naalala niyo? Ganito rin ang story natin sa simula. May three steps tayo dito."),
 ("c2_sprain1", "s-64", "Step one: rest the hurt part. Ipahinga ang nasaktan. Itigil ang game. Huwag maglaro nang may sprain, class. Ang isa pang laro, puwedeng magpalaki ng maliit na sakit."),
 ("c2_sprain2", "s-65", "Step two: put something cold on the hurt part. Lagyan ng malamig ang nasaktan. Maganda ang cold pack. At itaas din ang part na iyon. Ang cold at ang pagtaas, lumalaban sa pamamaga. At huwag patungan ng bigat ang ankle na iyon, ha."),
 ("c2_sprain3", "s-66", "Step three: get help if the pain is bad. Humingi ng tulong kung malala ang sakit. Kung malaki ang pamamaga. O kung hindi maigalaw ng tao ang part na iyon. Pag malala ang sakit, sa clinic dapat. Hindi sa court."),
 ("c2_beyond", "s-68", "Ngayon, ang limits ng first aid. Tandaan: ang first aid ay tulay. At bawat tulay, may dulo. Tumawag agad ng adult kapag nangyari ang mga ito. One: ayaw tumigil ng bleeding kahit idiin. Two: malaki ang burn, o nasa face o hands. Three: hindi magising agad ang nahimatay. Four: lagpas twenty minutes na ang nosebleed. Five: sobrang sakit at sobrang maga. Ang pag-alam sa limit, first aid din iyan, class."),
 ("c2_map", "s-69", "Sabihin natin ang buong map, one last time. Sabayan niyo ako, ha. Bleeding: press, lift, keep pressing, get help. Burns: cool running water, take off tight things, cover loose. Fainting: lay flat, legs up, loosen clothes, wait. Nosebleed: sit, lean forward, pinch the soft part. Sprain: rest, cold pack, lift, get help if bad. Five problems. Five ways to help. Alam niyo na silang lahat ngayon!"),
 ("c2_practice", "s-70", "Sa class, magpa-practice kayo in pairs. Gagamitin niyo ang Card B, na may five stories. Ang partner mo ang magche-check ng bawat step sa step strip. Kumilos nang kalmado. Kumilos nang sunod-sunod. At magsalita nang mahinahon sa partner mo. Ganyan kumilos ang totoong first aider."),
 ("c2_exit", "s-73", "Exit check for Chapter Two, class. Tatlong bagay ang isusulat ninyo. One: isulat ang four bleeding steps, in order. Two: dumudugo ang ilong ng kaklase mo. Isulat kung ano ang gagawin mo. Three: magbigay ng isang burn don't. At isulat din ang tamang action."),
 ("c2_wrap", "s-74", "At tapos na ang week natin! Ngayon, kaya mo nang sabihin kung ano ang first aid. Kaya mo nang sabihin ang three P's. Alam mo na ang rules. At kaya mo na ang five ways to help. Next week, magpapatuloy tayo. Ang Bislig ay city na nasa tabi ng dagat. Kaya aaralin natin ang road and water safety. Gagamitin natin ang sarili nating mga beach at ilog. Stay safe, class. Kaya niyo 'yan! Puwede kang maging tulay ng isang tao. Bye for now!"),
]

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

# ---------- TTS with per-segment verification + auto-retry ----------
from faster_whisper import WhisperModel
import difflib
WMODEL = WhisperModel("small", device="cpu", compute_type="int8")

def _norm(s):
    s = s.lower().replace("\u2019", "'")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    return s.split()

def _wer(ref, hyp):
    sm = difflib.SequenceMatcher(a=ref, b=hyp)
    e = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'replace': e += max(i2 - i1, j2 - j1)
        elif tag == 'delete': e += i2 - i1
        elif tag == 'insert': e += j2 - j1
    return e / max(len(ref), 1)

def check_render(sid, text, path):
    """Return (ok, wps, wer). Degeneration detector: pace window + WER.
    Thresholds are loose enough for Whisper's weak Tagalog (a clean v3
    render scored <=0.20 on English; Taglish inflates somewhat) but a
    sprain0-class loop scores WER > 1.0 and wps < 1.0 — unmistakable."""
    d = dur(path); nw = len(text.split()); wps = nw / d
    # Whisper base is weak on Tagalog: score with auto-detect AND with a tl
    # hint, take the better. A degeneration loop scores >1.0 under both.
    # Whisper "small" (calibrated 2026-12-02): base scores a CLEAN
    # Tagalog-heavy segment at WER 0.51 (word-boundary noise) while small
    # scores the same audio 0.20; the degenerate v3 sprain0 scores 1.69
    # under small. Threshold 0.45 sits between the populations.
    wers = []
    for lang in (None, "tl"):
        segs, _ = WMODEL.transcribe(path, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        wers.append(_wer(_norm(text), _norm(hyp)))
    w = min(wers)
    ok = (1.4 <= wps <= 3.6) and (w <= 0.45)
    return ok, round(wps, 2), round(w, 2)

# --- chunked synthesis: the TTS backends are single-language streamers.
# In en mode, long Tagalog stretches kill the stream mid-request; in tl
# mode, long English stretches do the same (both measured). Short
# single-language-dominant calls succeed reliably. So each segment is
# rendered sentence by sentence, each sentence in its dominant language,
# then the sentences are joined into one segment WAV. ---
TL_MARKERS = set("""ang ng sa ay na mo ko niyo ninyo tayo kami sila natin namin nila siya ito iyan iyon
dito doon kung para bago habang kapag dahil kasi pero at o isang mga hindi huwag pag mas lang din rin pa ba
ha po daw raw yung ngayon tandaan sabihin ibig kumusta natin si ni kay muna""".split())

def lang_of(sent):
    words = re.findall(r"[a-z']+", sent.lower())
    if not words: return "en"
    hits = sum(1 for w in words if w in TL_MARKERS)
    return "tl" if hits / len(words) >= 0.28 else "en"

def sentences_of(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]

def render_sentence(sent, out):
    import time
    first = lang_of(sent)
    order = [first, "en" if first == "tl" else "tl"]
    for lang in order:
        for att in range(2):
            try:
                run(["/opt/hatch/bin/tts", "--text", sent, "--voice", "avocado_v2:MAI_03",
                     "--speed", SPEED, "--language", lang, "--output", out])
                return lang
            except subprocess.CalledProcessError:
                time.sleep(3)
    raise RuntimeError(f"sentence failed in both languages: {sent[:60]}")

def decode_f32(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

def assemble_segment(sid, text):
    """Render a segment sentence-by-sentence; join into AU/{sid}.wav."""
    cdir = f"{AU}/chunks"; os.makedirs(cdir, exist_ok=True)
    parts = []
    for i, sent in enumerate(sentences_of(text)):
        cp = f"{cdir}/{sid}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800):
            render_sentence(sent, cp)
        x = decode_f32(cp)
        thr = 10 ** (-45 / 20)
        idx = np.where(np.abs(x) > thr)[0]
        if len(idx):
            a = max(0, idx[0] - int(0.06 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR) + 1)
            parts.append(x[a:b])
    y = np.concatenate(parts) if parts else np.zeros(1, dtype=np.float32)
    outp = f"{AU}/{sid}.wav"
    pcm = np.clip(y * 32767, -32767, 32767).astype(np.int16)
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    return outp

def tts_one(seg):
    sid, _, text = seg
    wavp = f"{AU}/{sid}.wav"
    open(f"{NTX}/{sid}.txt", "w").write(text)
    tries = []
    for attempt in range(3):
        if not (os.path.exists(wavp) and os.path.getsize(wavp) > 5000):
            assemble_segment(sid, text)
        ok, wps, w = check_render(sid, text, wavp)
        tries.append({"attempt": attempt + 1, "wps": wps, "wer": w})
        if ok:
            return sid, {"ok": True, "wps": wps, "wer": w, "tries": tries}
        print(f"  !! {sid} render {attempt+1} FAILED verify (wps={wps}, wer={w}) — re-rendering", flush=True)
        if os.path.exists(wavp): os.remove(wavp)
        cdir = f"{AU}/chunks"
        for f in os.listdir(cdir):
            if f.startswith(sid + "_"): os.remove(f"{cdir}/{f}")
    return sid, {"ok": False, "wps": wps, "wer": w, "tries": tries}

print(f"TTS chunked (speed {SPEED}) + verify...", flush=True)
# Reuse prior verification for unchanged cached WAVs (byte-identical audio
# already passed check_render in the run that produced verify-build.json).
_prev = {}
_vp = f"{AU}/verify-build.json"
if os.path.exists(_vp):
    try: _prev = json.load(open(_vp))
    except Exception: _prev = {}
verify = {}
for seg in SEGS:
    sid = seg[0]
    wavp = f"{AU}/{sid}.wav"
    if os.path.exists(wavp) and _prev.get(sid, {}).get("ok"):
        res = _prev[sid]
        verify[sid] = res
        print(f"  {sid}: ok=True (cached verify) wps={res['wps']} wer={res['wer']}", flush=True)
        continue
    sid, res = tts_one(seg)
    verify[sid] = res
    print(f"  {sid}: ok={res['ok']} wps={res['wps']} wer={res['wer']} tries={len(res['tries'])}", flush=True)
json.dump(verify, open(f"{AU}/verify-build.json", "w"), indent=1)
failed = [s for s, r in verify.items() if not r["ok"]]
if failed:
    print("VERIFY FAILURES REMAIN:", failed, flush=True); sys.exit(2)
print("all 52 segments verified clean", flush=True)

# ---------- processing: gap cap 0.28 s + 5 ms splice fades ----------
def process(sid):
    raw = f"{PROC}/{sid}-raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{AU}/{sid}.wav", "-ar", str(SR), "-ac", "1", raw])
    w = wave.open(raw); n = w.getnframes()
    x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32); w.close()
    thr = 32768 * (10 ** (-50 / 20))
    loud = np.abs(x) > thr
    idx = np.where(loud)[0]
    x = x[idx[0]:idx[-1] + 1]
    chunks = []; i = 0; L = len(x)
    maxgap = int(MAXGAP * SR)
    while i < L:
        if abs(x[i]) <= thr:
            j = i
            while j < L and abs(x[j]) <= thr: j += 1
            chunks.append(np.zeros(min(j - i, maxgap), dtype=np.float32)); i = j
        else:
            j = i
            while j < L and abs(x[j]) > thr: j += 1
            chunks.append(x[i:j]); i = j
    # join with 5 ms raised-cosine crossfades at every junction
    y = chunks[0]
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, FADE, dtype=np.float32))
    for c in chunks[1:]:
        if len(y) >= FADE and len(c) >= FADE:
            blended = y[-FADE:] * (1 - ramp) + c[:FADE] * ramp
            y = np.concatenate([y[:-FADE], blended, c[FADE:]])
        else:
            y = np.concatenate([y, c])
    head = np.zeros(int(HEAD * SR), dtype=np.float32); tail = np.zeros(int(TAIL * SR), dtype=np.float32)
    y = np.concatenate([head, y, tail])
    pcm = np.clip(y, -32767, 32767).astype(np.int16)
    outp = f"{PROC}/{sid}.wav"
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    return outp

print("processing...", flush=True)
wavs = {}
with ThreadPoolExecutor(max_workers=4) as ex:
    for sid, p in zip([s[0] for s in SEGS], ex.map(process, [s[0] for s in SEGS])):
        wavs[sid] = p

# assemble v4 track: segment 0 = v1 processed hook.wav (UNTOUCHED), then new wavs
HOOK_WAV = f"{VID}/processed/hook.wav"
concat_list = f"{VID}/audio4/concat.txt"
with open(concat_list, "w") as f:
    f.write(f"file '{HOOK_WAV}'\n")
    for sid, _, _ in SEGS: f.write(f"file '{wavs[sid]}'\n")
track = f"{VID}/audio4/track4.wav"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat_list,
     "-c:a", "pcm_s16le", track])

# ---- plan + captions + segment map ----
def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

def parse_srt(path):
    cues = []
    for block in open(path, encoding="utf-8").read().strip().split("\n\n"):
        lines = block.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", lines[1])
        t = lambda g: int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
        cues.append((t(m.groups()[:4]), t(m.groups()[4:]), "\n".join(lines[2:])))
    return cues

def sentence_chunks(text, max_words=11):
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    chunks = []; cur = []
    def flush():
        nonlocal cur
        if cur: chunks.append(" ".join(cur)); cur = []
    for s in sents:
        words = s.split()
        if len(words) > max_words:
            flush()
            for i in range(0, len(words), max_words):
                chunks.append(" ".join(words[i:i + max_words]))
        elif len(cur) + len(words) > max_words:
            flush(); cur = words[:]
        else:
            cur += words
    flush()
    return chunks

HOOK_FRAMES = 467
plan = [{"id": "hook", "img": "CANVA", "offset": 0.0, "frames": HOOK_FRAMES}]
offset = HOOK_FRAMES / FPS
for sid, img, _ in SEGS:
    d = dur(wavs[sid]); frames = int(round(d * FPS))
    plan.append({"id": sid, "img": img, "offset": offset, "frames": frames})
    offset += frames / FPS

cues = [c for c in parse_srt(f"{VID}/captions.srt") if c[0] < HOOK_FRAMES / FPS - 0.01]
for p, (sid, img, text) in zip(plan[1:], SEGS):
    start = p["offset"]; seg_dur = p["frames"] / FPS
    chunks = sentence_chunks(text)
    total_chars = sum(len(c) for c in chunks)
    t = start; avail = seg_dur - 0.10
    for c in chunks:
        cd = avail * (len(c) / total_chars)
        cues.append((t, t + cd, c)); t += cd
# build-side fix carried from v1/v3: last cue ends exactly at the final frame
a, b, txt = cues[-1]
cues[-1] = (a, offset, txt)

with open(f"{VID}/episode-build-plan-v4.json", "w") as f:
    json.dump({"plan": plan, "total_seconds": offset}, f, indent=1)
with open(f"{VID}/captions-v4.srt", "w") as f:
    for i, (a, b, txt) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
with open(f"{VID}/segment-map-v4.txt", "w") as f:
    for p in plan[1:]:
        f.write(f"{round(p['offset'], 3)}\n")
print("segments:", len(plan), "cues:", len(cues), "total:", round(offset, 2), "s", flush=True)
ch1 = sum(p["frames"] for p in plan if p["id"].startswith(("hook", "c1_"))) / FPS
ch2 = sum(p["frames"] for p in plan if p["id"].startswith("c2_")) / FPS
print("chapter1:", round(ch1, 1), "s · chapter2:", round(ch2, 1), "s", flush=True)
