"""Xoá một tin nhắn bot đã gửi nhầm (bot chỉ xoá được tin của chính nó, trong 48 giờ).

Cách tìm tin: gửi 1 tin thử (im lặng) vào nhóm thử để biết số thứ tự tin hiện tại của bot,
rồi dò ngược các tin trước đó trong nhóm cần xoá. Mỗi tin được kiểm tra bằng cách chuyển tiếp
sang nhóm thử (xoá ngay bản chuyển tiếp); chỉ xoá khi đúng là tin của bot và có chứa đoạn chữ MATCH.
"""
import os
import sys

import send_report as sr

TARGET = os.environ.get("CHAT_TITLE", "").strip()
PROBE = os.environ.get("PROBE_TITLE", "test bot ngu").strip()
MATCH = os.environ.get("MATCH", "").strip()
SPAN = int(os.environ.get("SPAN", "60"))


def main():
    if not MATCH:
        sr.log("Thiếu đoạn chữ nhận diện tin cần xoá (MATCH).")
        sys.exit(1)
    me = sr.tg("getMe")
    if not me.get("ok"):
        sr.log("Token bot không hợp lệ:", me.get("description"))
        sys.exit(1)
    bot_id = me["result"]["id"]
    sr.CHAT_TITLE = TARGET
    _, target = sr.resolve_chat()
    sr.CHAT_TITLE = PROBE
    _, probe = sr.resolve_chat()
    p = sr.tg("sendMessage", {"chat_id": probe, "text": "·", "disable_notification": "true"})
    if not p.get("ok"):
        sr.log("Không gửi được tin thử:", p.get("description"))
        sys.exit(1)
    top = p["result"]["message_id"]
    sr.tg("deleteMessage", {"chat_id": probe, "message_id": top})
    deleted = 0
    for mid in range(top - 1, max(0, top - SPAN), -1):
        f = sr.tg("forwardMessage", {"chat_id": probe, "from_chat_id": target, "message_id": mid, "disable_notification": "true"})
        if not f.get("ok"):
            continue
        m = f["result"]
        sr.tg("deleteMessage", {"chat_id": probe, "message_id": m["message_id"]})
        src = (m.get("forward_origin") or {}).get("sender_user") or m.get("forward_from") or {}
        text = (m.get("caption") or "") + (m.get("text") or "")
        if src.get("id") == bot_id and MATCH in text:
            d = sr.tg("deleteMessage", {"chat_id": target, "message_id": mid})
            sr.log(f"Tin #{mid}:", "đã xoá" if d.get("ok") else f"không xoá được ({d.get('description')})")
            deleted += bool(d.get("ok"))
            break
    if not deleted:
        sr.log("Không tìm thấy tin cần xoá.")
        sys.exit(1)


if __name__ == "__main__":
    main()
