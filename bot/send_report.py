"""Bot báo cáo SL-DT ngày VNPT S-Defender.

Mở dashboard, xuất ảnh "Báo cáo SL-DT ngày" của ngày mới nhất trên Google Sheet
rồi gửi ảnh vào nhóm Telegram qua bot.

Biến môi trường:
  TG_TOKEN    token của bot (GitHub secret TELEGRAM_BOT_TOKEN) — không bao giờ in ra log
  CHAT_TITLE  tên nhóm Telegram cần gửi (khớp gần đúng, không phân biệt hoa thường)
  FORCE       "true" để gửi lại cả khi ngày này đã gửi vào nhóm đó
  DRY_RUN     "true" để chỉ xuất ảnh, không gửi
  SITE        địa chỉ dashboard (mặc định bản trên GitHub Pages)
"""
import asyncio
import json
import html
import os
import re
import pathlib
import sys
import time
import unicodedata

SITE = os.environ.get("SITE", "https://cusuhaotihon.github.io/Sdefender/")
GATE = "9f7f7b7bc9dca3b1115a783cc90f390847c2767a117a3b33d6527812803b2a68"
STATE_DIR = pathlib.Path(os.environ.get("STATE_DIR", ".bot-state"))
OUT = pathlib.Path(os.environ.get("OUT", "bao-cao-ngay.jpg"))
TOKEN = os.environ.get("TG_TOKEN", "").strip()
CHAT_TITLE = os.environ.get("CHAT_TITLE", "").strip()
FORCE = os.environ.get("FORCE", "false").lower() == "true"
DRY = os.environ.get("DRY_RUN", "false").lower() == "true"
# Lịch tự động: chỉ gửi đúng ngày N-2; chạy tay: nếu chưa có N-2 thì dùng ngày mới nhất
STRICT = os.environ.get("STRICT_DAY", "false").lower() == "true"
# MODE=tuan: báo cáo tuần tổng hợp toàn trang (ảnh A4) — gửi 16h15 thứ 6
MODE = os.environ.get("MODE", "ngay").strip().lower()


def log(*a):
    print(*a, flush=True)


def norm(s):
    s = unicodedata.normalize("NFC", s or "").casefold().strip()
    return " ".join(s.split())


# ---------- trạng thái (lưu bằng actions/cache, không commit lên repo công khai) ----------
def load(name, default):
    try:
        return json.loads((STATE_DIR / name).read_text("utf-8"))
    except Exception:
        return default


def save(name, data):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    (STATE_DIR / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf-8")


# ---------- Telegram ----------
def tg(method, data=None, files=None):
    import requests

    r = None
    for attempt in range(4):  # mạng chập chờn: thử lại khi chưa kết nối được tới Telegram
        try:
            if files:
                for v in files.values():
                    v[1].seek(0)
            r = requests.post(f"https://api.telegram.org/bot{TOKEN}/{method}", data=data, files=files, timeout=60)
            break
        except requests.exceptions.ConnectionError as e:
            log(f"Lỗi kết nối Telegram (lần {attempt + 1}), thử lại...")
            time.sleep(5 * (attempt + 1))
    if r is None:
        return {"ok": False, "description": "Không kết nối được tới Telegram"}
    try:
        j = r.json()
    except Exception:
        j = {"ok": False, "description": f"HTTP {r.status_code}"}
    return j


def resolve_chat():
    chats = load("chats.json", {})
    j = tg("getUpdates", {"allowed_updates": json.dumps(["message", "my_chat_member", "chat_member"])})
    if not j.get("ok"):
        log("Không đọc được cập nhật của bot:", j.get("description"))
    for u in j.get("result", []):
        for k in ("message", "my_chat_member", "chat_member", "edited_message"):
            m = u.get(k)
            if not m:
                continue
            c = m.get("chat", {})
            if c.get("type") in ("group", "supergroup") and c.get("title"):
                chats[c["title"]] = c["id"]
            elif c.get("type") == "private":
                name = " ".join(x for x in (c.get("first_name"), c.get("last_name")) if x)
                chats.pop("Riêng: " + name, None)  # đưa lên cuối = gần nhất
                chats["Riêng: " + (name or str(c["id"]))] = c["id"]
            if m.get("migrate_to_chat_id") and c.get("title"):
                chats[c["title"]] = m["migrate_to_chat_id"]
    save("chats.json", chats)
    want = norm(CHAT_TITLE)
    exact = [t for t in chats if norm(t) == want]
    part = [t for t in chats if want and want in norm(t)]
    words = [t for t in chats if want and set(want.split()) <= set(norm(t).replace("riêng:", "").split())]
    privs = [t for t in chats if t.startswith("Riêng: ")]
    if want in ("riêng", "rieng", "private") and privs:
        words = [privs[-1]]
    pick = (exact or part or words or [None])[0]
    if not pick:
        log(f'Chưa thấy nhóm "{CHAT_TITLE}". Bot biết {len(chats) - len(privs)} nhóm và {len(privs)} đoạn chat riêng.')
        log("Hãy thêm bot vào nhóm (hoặc gửi một tin nhắn có @tên_bot trong nhóm) rồi chạy lại trong vòng 24 giờ.")
        sys.exit(1)
    log(f'Gửi vào: "{pick}"')
    return pick, chats[pick]


# ---------- Xuất ảnh từ dashboard ----------
async def render():
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(
            viewport={"width": 1280, "height": 900},
            accept_downloads=True,
            locale="vi-VN",
            timezone_id="Asia/Ho_Chi_Minh",
            service_workers="block",
        )
        await ctx.add_init_script(f"try{{localStorage.setItem('sd_gate_v2','{GATE}')}}catch(e){{}}")
        pg = await ctx.new_page()
        await pg.goto(f"{SITE}?bot={int(time.time())}", wait_until="networkidle", timeout=120000)
        await pg.wait_for_function("typeof drData==='function' && typeof chkRev==='function'", timeout=60000)
        await pg.evaluate("chkRev()")  # lấy số liệu mới nhất trực tiếp từ Google Sheet
        await pg.wait_for_function("(()=>{const d=drData();return !!(d&&d.days&&d.days.length)})()", timeout=60000)
        # Ngày gửi là thứ 7/CN: được dùng số liệu sheet dự phòng (giá niêm yết) khi report chưa có ngày N-2
        # Số report được ưu tiên; ngày nào report chưa có (chưa đăng nhập lấy số trước giờ gửi)
        # thì lấy từ sheet dự phòng, khi có số report thì web tự cập nhật lại theo report.
        await pg.evaluate("()=>{window.DR_NODX=false}")
        info = await pg.evaluate(
            "(t)=>{drDay=t;renderDR();const d=drData();let tb=null;try{tb=tbSum()}catch(e){}return {day:drDay,want:t,tot:d.tot,cums:d.cums,tb}}", target_day()
        )
        if info["day"] != info["want"]:
            if STRICT:
                log(f"Chưa có số liệu ngày {info['want']} (N-2) trên report lẫn sheet dự phòng nên hôm nay chưa gửi. Ngày mới nhất đang có: {info['day']}.")
                await b.close()
                return None
            log(f"Chưa có số liệu ngày {info['want']}, dùng ngày mới nhất đang có: {info['day']}.")
        async with pg.expect_download(timeout=60000) as dl:
            await pg.evaluate("drJpg()")
        d = await dl.value
        await d.save_as(str(OUT))
        await b.close()
        return info


def target_day():
    """Ngày báo cáo = N-2 (N là ngày gửi, theo giờ Việt Nam)."""
    from datetime import datetime, timedelta, timezone

    d = datetime.now(timezone(timedelta(hours=7))) - timedelta(days=2)
    return d.strftime("%d/%m/%Y")


def is_weekend():
    """Dùng sheet dự phòng khi ngày gửi là T7/CN, hoặc khi ngày số liệu (N-2) rơi vào T7/CN
    (thứ 2 gửi số thứ 7, thứ 3 gửi số chủ nhật)."""
    from datetime import datetime, timedelta, timezone

    now = datetime.now(timezone(timedelta(hours=7)))
    return now.weekday() >= 5 or (now - timedelta(days=2)).weekday() >= 5


def vnd(n):
    return f"{int(round(n)):,}".replace(",", ".")


def pct(v):
    return "–" if v is None else f"{v*100:.1f}%".replace(".", ",")


def tb_block(tb):
    if not tb:
        return []
    note = " <i>(đến nay)</i>" if tb.get("partial") else ""
    return [f"👥 <b>Tình trạng thuê bao tháng {tb['m']}</b>{note}",
            f"     ▫️ TB active: <b>{vnd(tb['cuoi'])}</b> · PTM: <b>{vnd(tb['ptm'])}</b>",
            f"     ▫️ Tỷ lệ gia hạn: <b>{pct(tb.get('rgh'))}</b> · rời gói: <b>{pct(tb.get('roi'))}</b>",
            f"     ▫️ Hủy PTM 7 ngày: <b>{pct(tb.get('r7'))}</b> · 30 ngày: <b>{pct(tb.get('r30'))}</b>",
            f"     ▫️ MAU: <b>{vnd(tb.get('mau') or 0)}</b> · tỷ lệ MAU: <b>{pct(tb.get('rmau'))}</b>"]


def caption(info):
    """Nội dung tin nhắn (HTML của Telegram)."""
    t, c = info["tot"], info["cums"]
    day = info["day"]

    def block(icon, title, note, x):
        return [
            f"{icon} <b>{title}</b>{note}",
            f"     ▫️ Sản lượng: <b>{vnd(x['sl'])}</b> gói",
            f"     ▫️ DT gói cước: <b>{vnd(x['dt'])} đ</b>",
            f"     ▫️ DT dịch vụ: <b>{vnd(x['dv'])} đ</b>",
        ]

    lines = [f"📊 <b>BÁO CÁO SL-DT NGÀY {day}</b>", "<i>Dịch vụ VNPT S-Defender</i>", ""]
    lines += block("🔹", f"Trong ngày {day[:5]}", "", t)
    if len(c) > 0:
        lines += [""] + block("🔸", f"Lũy kế tháng {int(day[3:5])}", f" <i>(đến {day[:5]})</i>", c[0])
    if len(c) > 1:
        lines += [""] + block("📈", f"Lũy kế năm {day[6:]}", f" <i>(đến {day[:5]})</i>", c[1])
    if info.get("tb"):
        lines += [""] + tb_block(info["tb"])
    lines += ["", f"🔗 Xem chi tiết: {SITE}"]
    return "\n".join(lines)


# ---------- Báo cáo tuần (tổng hợp toàn trang, ảnh A4) ----------
async def render_weekly():
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 1280, "height": 900}, accept_downloads=True, locale="vi-VN",
                                  timezone_id="Asia/Ho_Chi_Minh", service_workers="block")
        await ctx.add_init_script(f"try{{localStorage.setItem('sd_gate_v2','{GATE}')}}catch(e){{}}")
        pg = await ctx.new_page()
        await pg.goto(f"{SITE}?bot={int(time.time())}", wait_until="networkidle", timeout=120000)
        await pg.wait_for_function("typeof buildA4==='function' && typeof chkRev==='function' && typeof check==='function'", timeout=60000)
        await pg.evaluate("window.DR_NODX=true")
        await pg.evaluate("Promise.all([check(),chkRev()])")
        await pg.wait_for_timeout(1500)
        info = await pg.evaluate("""() => {
          const T=D.tasks||[],n=T.length,done=T.filter(t=>t.status==='Hoàn thành'),act=T.filter(t=>t.status==='Đang triển khai');
          const today=new Date();today.setHours(0,0,0,0);const pdx=s=>{const m=String(s||'').match(/(\\d{1,2})\\/(\\d{1,2})\\/(\\d{4})/);return m?new Date(+m[3],+m[2]-1,+m[1]):null};
          const open=T.filter(t=>t.status!=='Hoàn thành'),late=open.filter(t=>{const d=pdx(t.deadline);return d&&d<today});
          const risks=T.filter(t=>(t.issue||'').trim()&&!/^\\[/.test(t.issue.trim()));
          const avg=act.length?Math.round(act.reduce((a,t)=>a+(t.progress||0),0)/act.length):0;
          const rows=(REV.T||[]).filter(r=>/^\\d{2}\\/\\d{4}$/.test(String(r[0])));const last=rows[rows.length-1]||[];const NN=v=>typeof v==='number'?v:(+String(v||'').replace(/[^0-9-]/g,'')||0);const yr=String(last[0]||'').slice(3);const yrows=rows.filter(r=>String(r[0]).slice(3)===yr);const lk=[0,1,8,9].reduce((o,k)=>{o[k]=yrows.reduce((a,r)=>a+(NN(r[k])),0);return o},[]);
          return {n,done:done.length,act:act.length,avg,late:late.length,risk:risks.length,
            wk:(()=>{const p2=x=>String(x).padStart(2,'0'),ks=x=>''+x.getFullYear()+p2(x.getMonth()+1)+p2(x.getDate()),fs=x=>p2(x.getDate())+'/'+p2(x.getMonth()+1)+'/'+x.getFullYear();
              const end=new Date();end.setHours(0,0,0,0);end.setDate(end.getDate()-2);const st=new Date(end);st.setDate(end.getDate()-6);
              const k=d=>d.slice(6)+d.slice(3,5)+d.slice(0,2),lo=ks(st),hi=ks(end);
              const a={sl:0,dt:0,dv:0,from:fs(st),to:fs(end),n:0,have:[]};const d0=drData();if(!d0)return a;const keep=drDay;
              const ds=d0.days.filter(d=>k(d)>=lo&&k(d)<=hi);a.n=ds.length;a.have=ds;
              ds.forEach(d=>{drDay=d;const t=drData().tot;a.sl+=t.sl;a.dt+=t.dt;a.dv+=t.dv});drDay=keep;return a})(),
            tasks:T.map(t=>({name:t.name,progress:t.progress||0,status:t.status,deadline:t.deadline})),
            tb:(()=>{try{return tbSum()}catch(e){return null}})(),
            month:String(last[0]||''),upto:String(last[12]||''),msl:NN(last[1]),mdv:NN(last[8]),mdt:NN(last[9]),ysl:lk[1]||0,ydv:lk[8]||0,ydt:lk[9]||0};
        }""")
        async with pg.expect_download(timeout=90000) as dl:
            await pg.evaluate("document.querySelector('#jmenu [data-g=\"a4\"]').click()")
        d = await dl.value
        await d.save_as(str(OUT))
        await b.close()
        return info


def week_label():
    from datetime import datetime, timedelta, timezone

    now = datetime.now(timezone(timedelta(hours=7)))
    mon = now - timedelta(days=now.weekday())
    fri = mon + timedelta(days=4)
    return now.isocalendar()[1], mon.strftime("%d/%m"), fri.strftime("%d/%m/%Y")


def caption_weekly(info):
    wk, mon, fri = week_label()
    w = info.get("wk") or {}
    lines = [f"📋 <b>BÁO CÁO TUẦN {wk} · ngày {fri}</b>", "<i>Dịch vụ VNPT S-Defender</i>", ""]
    if info.get("n"):
        rate = round(info["done"] / info["n"] * 100)
        lines += ["✅ <b>Tiến độ công việc</b>",
                  f"     ▫️ Hoàn thành: <b>{info['done']}/{info['n']}</b> việc ({rate}%)",
                  f"     ▫️ Đang triển khai: <b>{info['act']}</b> việc · tiến độ TB <b>{info['avg']}%</b>",
                  f"     ▫️ Rủi ro / vướng mắc: <b>{info['risk']}</b> · quá hạn: <b>{info['late']}</b>", ""]
    rng = f"{w.get('from','')[:5]} – {w.get('to','')}"
    lines += [f"📊 <b>Sản lượng, doanh thu tuần</b> <i>({rng})</i>"]
    if w.get("n"):
        lines += [f"     ▫️ Sản lượng: <b>{vnd(w['sl'])}</b> gói",
                  f"     ▫️ DT gói cước: <b>{vnd(w['dt'])} đ</b>",
                  f"     ▫️ DT dịch vụ: <b>{vnd(w['dv'])} đ</b>"]
        if w["n"] < 7:
            lines += [f"     <i>(report mới có số {w['n']}/7 ngày)</i>"]
    else:
        lines += ["     <i>Chưa có số liệu trên report.</i>"]
    if info.get("tb"):
        lines += [""] + tb_block(info["tb"])
    lines += ["", f"🔗 Xem chi tiết: {SITE}"]
    return "\n".join(lines)


def main():
    if not DRY and not TOKEN:
        log("Thiếu token bot: hãy thêm secret TELEGRAM_BOT_TOKEN trong Settings → Secrets and variables → Actions.")
        sys.exit(1)
    if TOKEN:
        me = tg("getMe")
        if not me.get("ok"):
            log("Token bot không hợp lệ:", me.get("description"))
            sys.exit(1)
        title, chat_id = resolve_chat()
    if MODE == "tuan":
        info = asyncio.run(render_weekly())
        wk, mon, fri = week_label()
        info["day"] = f"tuần {wk} ({mon} – {fri})"
        log("Báo cáo tuần:", info["day"], "· số liệu tuần", info.get("wk"))
        cap = caption_weekly(info)
    else:
        info = asyncio.run(render())
        if info is None:
            return
        log("Ngày báo cáo:", info["day"], "· tổng SL", info["tot"]["sl"])
        cap = caption(info)
    if DRY:
        log(cap)
        return
    sent = load("sent.json", {})
    key = ("tuan:" if MODE == "tuan" else "") + str(chat_id)
    if sent.get(key) == info["day"] and not FORCE:
        log(f"Báo cáo {info['day']} đã gửi vào nhóm này rồi nên không gửi lại.")
        return
    for attempt in range(2):
        long_cap = len(re.sub(r"<[^>]+>", "", cap)) > 1000
        pcap = cap.split("\n")[0] if long_cap else cap
        with OUT.open("rb") as f:
            j = tg("sendPhoto", {"chat_id": chat_id, "caption": pcap, "parse_mode": "HTML"}, {"photo": (OUT.name, f, "image/jpeg")})
        new_id = (j.get("parameters") or {}).get("migrate_to_chat_id")
        if not j.get("ok") and new_id:
            chats = load("chats.json", {})
            chats[title] = new_id
            save("chats.json", chats)
            chat_id, key = new_id, str(new_id)
            continue
        break
    if not j.get("ok"):
        log("Gửi ảnh không thành công:", j.get("description"))
        sys.exit(1)
    if long_cap:
        j2 = tg("sendMessage", {"chat_id": chat_id, "text": cap, "parse_mode": "HTML", "disable_web_page_preview": "true"})
        if not j2.get("ok"):
            log("Gửi nội dung báo cáo không thành công:", j2.get("description"))
            sys.exit(1)
    sent[key] = info["day"]
    save("sent.json", sent)
    log("Đã gửi ảnh báo cáo", info["day"])


if __name__ == "__main__":
    main()
