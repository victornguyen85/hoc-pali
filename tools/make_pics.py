"""Sinh dữ liệu cho data/pics.json: hình minh họa cho từ vựng.

Hình lấy từ Microsoft Fluent Emoji (giấy phép MIT); ghép hoặc vẽ thêm khi thiếu. Chạy từ thư mục gốc của repo:
  npm pack @iconify-json/fluent-emoji   # rồi giải nén
  python3 tools/make_pics.py <thư mục gói>/icons.json /tmp/pics-svg.json
  node tools/pics_to_webp.js /tmp/pics-svg.json data/pics.json   # đổi sang WebP cho nhẹ (cần playwright)

Kết quả: {"img": {mã hình: "data:image/webp…"}, "w": {từ Pāli: [mã hình, nhóm nghĩa, dùng để đố 1/0]}}
Hai từ cùng nhóm nghĩa (vd. vānara, kapi) không bao giờ xuất hiện chung một câu đố.
"""
import json
import re
import sys

ICONS = json.load(open(sys.argv[1], encoding="utf-8"))["icons"]
_n = 0


def ic(name, x=0, y=0, s=64, flip=False, rot=0):
    """Một hình emoji đặt tại (x, y), cạnh s, trong khung 64×64; id được đổi tên để không trùng."""
    global _n
    _n += 1
    body = ICONS[name]["body"]
    pre = f"i{_n}"
    for i in set(re.findall(r'id="([^"]+)"', body)):
        body = re.sub(rf'(id="|url\(#|href="#){re.escape(i)}(["\)])', rf"\g<1>{pre}{i}\2", body)
    k = s / 32
    t = f"translate({x + s if flip else x} {y}) scale({-k if flip else k} {k})" + (f" rotate({rot} 16 16)" if rot else "")
    return f'<g transform="{t}">{body}</g>'


def ring(cx, cy, r):
    """Vòng đỏ chỉ vào bộ phận cần nhớ."""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e02424" stroke-width="3"/>'


def arrow(x1, y1, x2, y2, c="#e02424"):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2 + 7 * math.cos(a + d), y2 + 7 * math.sin(a + d)) for d in (2.5, -2.5)]
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2}L{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}Z" fill="{c}" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>')


def monk(x=0, y=0, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M8 62c0-17 9-26 24-26s24 9 24 26z" fill="#e8871e"/>'
            '<path d="M40 37c9 3 16 11 16 25H44c2-10 1-18-4-25z" fill="#f6c58f"/><path d="M22 38c8 4 16 12 20 24h-7C31 52 25 44 17 40z" fill="#b85f0d"/>'
            '<path d="M26 28h12v9c-3 4-9 4-12 0z" fill="#eab27a"/><circle cx="17.500" cy="20" r="3" fill="#eab27a"/><circle cx="46.500" cy="20" r="3" fill="#eab27a"/>'
            '<ellipse cx="32" cy="19" rx="14" ry="16" fill="#f6c58f"/><path d="M19 13C21 5 26 3 32 3s11 2 13 10c-7-5-19-5-26 0z" fill="#8d7a6b" opacity=".45"/>'
            '<path d="M24 20q2.500 2 5 0M35 20q2.500 2 5 0" stroke="#4a3426" stroke-width="1.600" fill="none" stroke-linecap="round"/>'
            '<path d="M28 27q4 3 8 0" stroke="#a3502f" stroke-width="1.600" fill="none" stroke-linecap="round"/></g>')


def box(bx, by, front=""):
    ball = f'<circle cx="{bx}" cy="{by}" r="8" fill="#e02424"/><circle cx="{bx - 2.5}" cy="{by - 3}" r="2.200" fill="#fff" opacity=".7"/>'
    return ('<path d="M16 24h32v28H16z" fill="#f0d9b5" stroke="#8a5a2b" stroke-width="3"/>' + ball + front)


def leaf(x, y, r, k=1.0, c="#43a047"):
    return f'<path transform="translate({x} {y}) rotate({r}) scale({k})" d="M0 0C4-7 12-8 18 0 12 8 4 7 0 0z" fill="{c}" stroke="#2e7d32" stroke-width="1"/>'


ELE = ic("elephant", 2, -26, 109)  # phóng to phần đầu voi
WHEEL = ic("wheel-of-dharma", 18, 2, 28)
FLOWERS = "".join(ic(n, x, y, 17) for n, x, y in [
    ("cherry-blossom", 23, 2), ("blossom", 38, 7), ("hibiscus", 45, 21), ("cherry-blossom", 40, 36), ("blossom", 24, 44),
    ("hibiscus", 8, 37), ("blossom", 2, 22), ("hibiscus", 8, 7)])
ROAD = '<path d="M0 26h64v38H0z" fill="#8bc34a"/><path d="M0 0h64v26H0z" fill="#b3e5fc"/><path d="M29 26h6c3 8-9 11-3 19 4 6 16 9 20 19H12c4-10 14-13 12-20-2-6 6-11 5-18z" fill="#6d6d6d"/><path d="M32 30q0 5-3 8M28 44q1 5 3 8M32 56v6" stroke="#fff" stroke-width="2" fill="none"/>'

# hình ghép / vẽ thêm
OWN = {
    "buddha": '<circle cx="32" cy="18" r="18" fill="#ffe08a" opacity=".7"/>' + WHEEL + ic("lotus", 8, 24, 48),
    "monk": monk(), "sangha": monk(0, 2, .56) + monk(28, 2, .56) + monk(12, 24, .62),
    "preach": monk(0, 14, .78) + ic("speech-balloon", 34, 0, 30), "disciple": monk(0, 0, .72) + monk(32, 28, .52),
    "hermit": ic("mountain", 0, -6, 60) + ic("man-in-lotus-position", 16, 24, 40),
    "vihara": ic("hut", 2, 12, 52) + ic("wheel-of-dharma", 40, 0, 24),
    "mother": ic("woman", 0, 2, 48) + ic("baby", 32, 30, 34), "father": ic("man", 0, 2, 48) + ic("boy", 32, 30, 34),
    "wife": ic("man", -2, 14, 38) + ic("woman", 26, 14, 38) + ring(45, 33, 17),
    "husband": ic("man", -2, 14, 38) + ic("woman", 26, 14, 38) + ring(17, 33, 17),
    "brother": ic("boy", 0, 4, 44) + ic("boy", 34, 32, 30) + arrow(50, 6, 40, 14),
    "grandson": ic("old-man", 0, 0, 44) + ic("boy", 28, 28, 34) + ring(45, 45, 17),
    "family": ic("man", 0, 4, 34) + ic("woman", 30, 4, 34) + ic("girl", 4, 34, 28) + ic("boy", 32, 34, 28),
    "merchant": ic("man-wearing-turban", 0, 0, 46) + ic("shopping-bags", 32, 30, 32),
    "rich": ic("man-in-tuxedo", 0, 0, 46) + ic("money-bag", 32, 30, 32),
    "householder": ic("house", 0, 0, 44) + ic("man", 28, 28, 36),
    "guest": ic("door", 0, 4, 44) + ic("person-walking", 24, 14, 38) + ic("luggage", 46, 42, 20),
    "poet": ic("scroll", 0, 0, 48) + ic("writing-hand", 26, 26, 38),
    "leader": ic("man", 0, 12, 44) + ic("triangular-flag", 32, 0, 32),
    "minister": ic("man-in-tuxedo", 0, 0, 46) + ic("scroll", 34, 32, 30),
    "wise": ic("man-beard", 0, 14, 46) + ic("light-bulb", 36, 0, 28),
    "famous": ic("man", 4, 16, 46) + ic("glowing-star", 36, 0, 28), "winner": ic("man", 0, 0, 46) + ic("1st-place-medal", 32, 28, 34),
    "listener": ic("man", 0, 6, 46) + ic("ear", 36, 0, 28), "speaker": ic("man", 0, 16, 46) + ic("speech-balloon", 34, 0, 30),
    "seer": ic("man", 0, 14, 46) + ic("eye", 34, 0, 30), "thief": ic("ninja", 0, 0, 48) + ic("money-bag", 34, 32, 30),
    "umbrella": ic("umbrella", 10, -4, 52) + ic("man", 4, 28, 36), "garlandman": ic("man", 8, 0, 48) + "".join(ic("blossom", x, y, 13) for x, y in [(8, 36), (14, 45), (25, 50), (37, 45), (43, 36)]),
    "servant": ic("man", 0, 0, 46) + ic("broom", 32, 26, 36), "owner": ic("man", 0, 0, 46) + ic("key", 34, 32, 30),
    "farmcart": ic("ox", 26, 14, 40, flip=True) + ic("wheel", 0, 28, 28),
    "chariot": ic("horse", 26, 8, 40, flip=True) + '<path d="M2 26h24l4 16H6z" fill="#c0392b" stroke="#7b241c" stroke-width="2"/><path d="M28 36l16-4" stroke="#7b4a1e" stroke-width="3"/>' + ic("wheel", 5, 34, 24),
    "charioteer": ic("horse", 26, 10, 40, flip=True) + ic("man", 2, 2, 26) + '<path d="M2 28h24l4 14H6z" fill="#c0392b" stroke="#7b241c" stroke-width="2"/><path d="M22 28l24-6" stroke="#5d4037" stroke-width="2"/>' + ic("wheel", 5, 35, 24),
    "mare": ic("horse", 0, 0, 48) + ic("horse", 34, 34, 28) + ic("ribbon", 0, 0, 18),
    "arrive": ic("house", 28, 6, 38) + ic("person-walking-facing-right", 0, 24, 38),
    "leave": ic("door", 0, 2, 44) + ic("person-running-facing-right", 26, 18, 42),
    "carryoff": ic("person-walking-facing-right", 0, 8, 48) + ic("package", 32, 4, 26) + arrow(38, 52, 58, 52),
    "bring": ic("person-walking", 16, 8, 48) + ic("package", 4, 4, 26) + arrow(26, 52, 6, 52),
    "live": ic("house-with-garden", 0, 0, 56) + ic("person-standing", 32, 28, 34),
    "play": ic("boy", 0, 0, 42) + ic("soccer-ball", 34, 34, 28) + ic("kite", 36, 0, 26),
    "sell": ic("man-farmer", 0, 0, 42) + ic("mango", 2, 40, 22) + ic("money-with-wings", 32, 26, 32),
    "give": ic("wrapped-gift", 18, 0, 34) + ic("palm-up-hand", 2, 24, 42), "receive": ic("wrapped-gift", 18, 0, 30) + ic("palms-up-together", 10, 22, 44) + arrow(56, 4, 56, 24),
    "grab": ic("pinching-hand", 0, 10, 50) + ic("red-apple", 0, 0, 30), "study": ic("student", 0, 0, 46) + ic("open-book", 26, 30, 36),
    "eat": ic("face-savoring-food", 0, 0, 46) + ic("red-apple", 32, 30, 32), "work": ic("construction-worker", 0, 0, 46) + ic("hammer-and-wrench", 34, 32, 30),
    "bite": ic("foot", 24, 0, 40) + ic("snake", 0, 26, 38), "hit": ic("collision", 24, 4, 40) + ic("oncoming-fist", 0, 18, 42),
    "offer": ic("bouquet", 26, 0, 38) + ic("folded-hands", 0, 22, 42), "pluck": ic("tulip", 26, 0, 40) + ic("pinching-hand", 2, 22, 40),
    "drop": ic("palm-down-hand", 4, -6, 44) + ic("red-apple", 18, 36, 26) + '<path d="M22 28v8M31 26v8M40 28v8" stroke="#78909c" stroke-width="2.500" stroke-linecap="round"/>',
    "chop": ic("wood", 0, 22, 44) + ic("axe", 24, 0, 40), "fly": ic("cloud", 0, 30, 30) + ic("cloud", 36, 0, 26) + ic("eagle", 8, 8, 48),
    "put": ic("card-file-box", 6, 26, 38) + ic("backhand-index-pointing-down", 14, -4, 34), "touch": ic("cat", 0, 18, 46) + ic("palm-down-hand", 28, 0, 34),
    "drive": ic("racing-car", 0, 8, 56), "hungry": ic("drooling-face", 0, 0, 44) + ic("fork-and-knife-with-plate", 28, 28, 36),
    "thirsty": ic("hot-face", 0, 0, 46) + ic("tumbler-glass", 32, 28, 34),
    "awake": ic("lotus", 8, 30, 48) + ic("man-in-lotus-position", 12, 0, 40),
    "pebbles": "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}"/><ellipse cx="{x - a * .25:.1f}" cy="{y - b * .4:.1f}" rx="{a * .4:.1f}" ry="{b * .22:.1f}" fill="#fff" opacity=".45"/>'
                       for x, y, a, b, c in [(18, 46, 13, 9, "#90a4ae"), (44, 48, 14, 9, "#a1887f"), (32, 34, 12, 8, "#b0bec5"), (12, 30, 8, 6, "#bcaaa4"), (52, 32, 9, 6, "#78909c"), (30, 56, 9, 5, "#cfd8dc")]),
    "heap": "".join(ic("tangerine", x, y, 20) for x, y in [(22, 4), (12, 20), (32, 20), (2, 37), (22, 37), (42, 37)]),
    "treasure": ic("gem-stone", 18, 0, 30) + ic("money-bag", 0, 24, 38) + ic("coin", 34, 32, 28),
    "road": ROAD, "street": '<path d="M0 40h64v24H0z" fill="#6d6d6d"/><path d="M4 52h10M20 52h10M36 52h10M52 52h10" stroke="#fff" stroke-width="2.500"/>' + ic("house", 0, 8, 34) + ic("convenience-store", 31, 6, 34),
    "village": ic("houses", 0, 10, 48) + ic("palm-tree", 36, 0, 30) + ic("deciduous-tree", 40, 36, 24),
    "cave": '<path d="M2 58C6 30 18 8 34 8s24 22 28 50z" fill="#8d6e63"/><path d="M8 58C12 40 18 22 28 14" stroke="#a98274" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M18 58c0-18 5-28 14-28s14 10 14 28z" fill="#1f1510"/><path d="M0 57h64v5H0z" fill="#7cb342"/>',
    "palanquin": '<path d="M1 40h62" stroke="#6d4320" stroke-width="4" stroke-linecap="round"/><path d="M14 22h36v30H14z" fill="#e8b04a" stroke="#8a5a2b" stroke-width="2"/><path d="M22 28h20v18H22z" fill="#5d1f1f"/><path d="M22 28c0 9 6 9 6 18h-6zM42 28c0 9-6 9-6 18h6z" fill="#d84343"/><path d="M8 23C16 20 24 14 32 5c8 9 16 15 24 18z" fill="#c0392b" stroke="#7b241c" stroke-width="2" stroke-linejoin="round"/><circle cx="32" cy="5" r="3" fill="#ffca28"/><path d="M18 52v5M46 52v5" stroke="#6d4320" stroke-width="4" stroke-linecap="round"/>',
    "branch": '<g transform="translate(2 5) scale(.88)">' + '<path d="M2 52C18 48 34 38 60 12M26 43c4-10 4-16 2-26M40 32c8 2 12 4 16 10" stroke="#795548" stroke-width="4.500" fill="none" stroke-linecap="round"/>' + leaf(28, 18, -120) + leaf(28, 24, -20, .8) + leaf(58, 14, -70, .8) + leaf(48, 24, -110, .9) + leaf(55, 41, 60, .9) + leaf(46, 35, 70, .8) + leaf(14, 49, -100, .9) + leaf(16, 48, 30, .8) + "</g>",
    "vine": '<path d="M32 2v60" stroke="#a1887f" stroke-width="7" stroke-linecap="round"/><path d="M20 62c0-10 24-8 24-18S20 36 20 26s24-8 22-22" stroke="#388e3c" stroke-width="3.500" fill="none" stroke-linecap="round"/>' + leaf(43, 46, 0, .9) + leaf(21, 36, 180, .9) + leaf(20, 26, 200, .9) + leaf(41, 14, 10, .9) + leaf(38, 52, 40, .8) + leaf(26, 20, 215, .7),
    "bodhi": '<path d="M32 60C31 52 32 44 31 34" stroke="#2e7d32" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M32 46C20 50 6 40 8 26 9 14 22 8 32 16c10-8 23-2 24 10 2 14-12 24-24 20z" transform="rotate(180 32 29)" fill="#66bb6a"/><path d="M32 12C30 8 32 4 34 0c0 5 1 8 0 12z" fill="#66bb6a"/><path d="M32 42V8M32 36L18 28M32 36l14-8M32 26l-12-8M32 26l12-8" stroke="#2e7d32" stroke-width="1.800" fill="none"/>',
    "bamboo": "".join(f'<path d="M{x} 62V{t}" stroke="{c}" stroke-width="8"/>' + "".join(f'<path d="M{x - 5} {y}h10" stroke="#2e7d32" stroke-width="2"/>' for y in range(t + 10, 62, 13)) for x, t, c in [(18, 6, "#7cb342"), (34, 0, "#8bc34a"), (49, 12, "#689f38")]) + leaf(38, 18, -30) + leaf(22, 24, -20, .8) + leaf(14, 16, 200, .8) + leaf(52, 28, -40, .7),
    "sugarcane": "".join(f'<path d="M{x} 62L{x + 2} {t}" stroke="{c}" stroke-width="7"/>' + "".join(f'<path d="M{x - 3} {y}h8" stroke="#f3e5ab" stroke-width="2"/>' for y in range(t + 8, 62, 9)) for x, t, c in [(20, 22, "#8e4585"), (32, 18, "#9c5494"), (44, 24, "#7b3b73")]) + '<path d="M22 24C18 12 10 8 2 10M22 24C24 12 20 6 16 2M34 20C32 10 34 4 38 0M34 20C42 8 50 4 58 6M46 26c4-8 10-10 17-8" stroke="#66bb6a" stroke-width="4" fill="none" stroke-linecap="round"/>',
    "stick": '<path d="M12 58L46 14c5-7-3-13-8-7" stroke="#6d4320" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M14 54L44 15" stroke="#a9713a" stroke-width="2" fill="none" stroke-linecap="round"/>',
    "robe": '<path d="M8 10c14 5 34 5 48 0l2 44c-16 6-36 6-52 0z" fill="#e8871e" stroke="#a9560b" stroke-width="2" stroke-linejoin="round"/><path d="M20 13v44M32 14v44M44 13v44M7 28q25 6 50 0M7 42q25 6 50 0" stroke="#a9560b" stroke-width="1.800" fill="none"/>',
    "neck": '<path d="M6 64c0-12 8-16 20-18h12c12 2 20 6 20 18z" fill="#42a5f5"/><path d="M24 30h16v18c-4 6-12 6-16 0z" fill="#eab27a"/><ellipse cx="32" cy="18" rx="14" ry="17" fill="#f6c58f"/><path d="M17 18C15 4 24 0 32 0s17 4 15 18c-3-7-7-9-15-9s-12 2-15 9z" fill="#5d4037"/><path d="M27 20v2M37 20v2" stroke="#4a3426" stroke-width="2.500" stroke-linecap="round"/><path d="M28 27q4 3 8 0" stroke="#a3502f" stroke-width="1.600" fill="none" stroke-linecap="round"/>' + ring(32, 41, 11),
    "belly": '<path d="M14 0h36c-4 12 4 18 4 32 0 16-6 22-8 32H18c-2-10-8-16-8-32 0-14 8-20 4-32z" fill="#f6c58f"/><path d="M18 8q8 6 13 0M46 8q-8 6-13 0" stroke="#dba06a" stroke-width="2" fill="none"/><path d="M12 48h40l-4 16H16z" fill="#42a5f5"/><circle cx="32" cy="34" r="2.500" fill="#a86a3c"/>' + ring(32, 33, 15),
    "shin": ic("leg") + ring(26, 38, 12),
    "ground": '<path d="M0 26c10-6 22 4 32-1s22-4 32 1v38H0z" fill="#795548"/><path d="M0 26c10-6 22 4 32-1s22-4 32 1v8c-8 5-12-2-20 2s-14-3-22 1-14 2-22-2z" fill="#7cb342"/><circle cx="14" cy="48" r="3" fill="#a1887f"/><circle cx="38" cy="54" r="4" fill="#a1887f"/><circle cx="52" cy="44" r="2.500" fill="#a1887f"/>' + ic("seedling", 20, 2, 24),
    "sand": '<path d="M2 58C14 56 20 22 34 22s18 34 28 36z" fill="#f0d08a"/><path d="M34 22c14 0 18 34 28 36H40c2-14-2-28-6-36z" fill="#dcb566"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.200" fill="#b98e45"/>' for x, y in [(20, 48), (27, 38), (32, 50), (24, 55), (34, 32), (44, 50), (13, 55), (50, 55), (38, 42)]) + ic("bucket", 40, 0, 22),
    "lanka": '<circle cx="32" cy="32" r="31" fill="#64b5f6"/><path d="M27 6c4-1 5 4 9 9 5 7 12 14 11 25-1 10-8 17-16 17s-13-7-13-17c0-6 3-9 3-15 0-8 1-17 6-19z" fill="#66bb6a" stroke="#2e7d32" stroke-width="2"/>' + ic("round-pushpin", 16, 16, 28),
    "shade": '<path d="M0 50h64v14H0z" fill="#aed581"/><ellipse cx="30" cy="56" rx="28" ry="6" fill="#33691e" opacity=".6"/>' + ic("deciduous-tree", 4, 0, 54) + ic("sun", 46, 0, 18),
    "hall": ic("classical-building"), "army": ic("guard", 0, 0, 36) + ic("guard", 28, 0, 36) + ic("guard", 14, 24, 40),
    "trunk": ELE, "tusk": ELE, "garland": FLOWERS,
    "inside": box(32, 40), "outside": '<g transform="translate(-13 0)">' + box(56, 44) + "</g>", "above": '<g transform="translate(0 4)">' + box(32, 12) + "</g>",
    "below": '<g transform="translate(0 -14)">' + box(32, 64) + "</g>",
    "mind": ic("thought-balloon") + ic("red-heart", 20, 14, 24), "many": ic("busts-in-silhouette", 0, 0, 40) + ic("busts-in-silhouette", 24, 24, 40),
    "with": ic("man", 0, 10, 36) + ic("woman", 28, 10, 36), "me": ic("man", 0, 2, 52) + ic("backhand-index-pointing-left", 34, 34, 30),
    }
OWN["trunk"] += "@TRUNK"
OWN["tusk"] += "@TUSK"
OWN["bigtusk"] = OWN["tusk"]

# mã hình [/nhóm nghĩa] [*: chỉ minh họa, không dùng để đố] = các từ
MAP = """
folded-hands/pray = namo
folded-hands/pray* = sādhu
buddha* = buddha bhagavato sambuddhassa arahato bhagavantu tathāgata sugata sabbaññū
wheel-of-dharma* = dhamma dhammā sāsanaṃ buddhasāsanaṃ
sangha/monk = saṅgha
monk/monk = bhikkhu samaṇa muni
disciple/monk = sāvaka
hermit/monk = isi tāpasa
preach/speak = deseti kathā
family = ñātayo ñātīnaṃ bandhu bandhumantu
smiling-face-with-smiling-eyes/happy = sukhitā sukhaṃ sukhī
crying-face = dukkhaṃ
hourglass-not-done* = ciraṃ
mind* = citta manasā
speaking-head/speak = bhāsati vadati
speech-balloon/speak = vācā katheti
speaker/speak = vattu
wheel = cakkaṃ
farmcart* = vahato
footprints/foot = padaṃ
foot/foot = pāda
shade = chāyā
busts-in-silhouette/people* = manussa
person-standing/stand* = kāya
cloud/sky = ākāsa
full-moon/moon = canda
crescent-moon/moon = sasī
man/man = purisa nara
man/man* = so
woman/woman = vanitā
woman/woman* = sā
man-farmer = kassaka
baby-angel/deva = deva
woman-fairy/deva = devatā
monkey/monkey = vānara kapi
diya-lamp/fire = dīpa
lion = sīha
bento-box/food = āhāra
horse/horse = assa
mare/horse = vaḷavā
ox = goṇa
raised-hand/hand = hattha pāṇi
flexed-biceps/hand = bāhu
raised-fist/hand = muṭṭhi
deciduous-tree/tree = rukkha taru
rock/stone = pāsāṇa silā
pebbles/stone = sakkharā
village/house = gāma
light-bulb/light = āloka pabhā
globe-showing-asia-australia/world = loka
sun/sun = suriya ravi bhānumantu
road/road = magga
street/road = visikhā
boy/child = putta kumāra susu
bird/bird = sakuṇa pakkhī
person-with-crown/king = bhūpāla bhūpati pabhū
vihara/house = vihāra
goat = aja
merchant/rich = vāṇija
handshake/friend = mitta
deer = miga
paw-prints* = pasu
person-walking/walk = gacchati carati gantu
arrive/walk = āgacchati
person-in-bed/sleep = sayati
sleeping-face/sleep = niddā
eyes/see = passati oloketi
seer/see = cakkhumantu
carryoff/carry = harati neti
bring/carry = āharati āneti
live/house = vasati vasituṃ
grinning-squinting-face/happy = hasati
man-in-lotus-position/sit = nisīdati
man-in-lotus-position/sit* = satimantu
person-running/run = dhāvati
person-climbing = āruhati
person-standing/stand = tiṭṭhati
fork-and-knife-with-plate/food = bhuñjati
eat/food = khādati
dagger/kill = hanati māreti
palms-up-together/give = yācati
play = kīḷati dibbati
cooking/food = pacati
shopping-cart/trade = kiṇāti
sell/trade = vikkiṇāti
poet = kavi
leader* = adhipati netu
householder/house = gahapati
husband/couple = pati bhattu
wife/couple = bhariyā
guest = atithi
bodhi/tree = bodhi
sheaf-of-rice/food = vīhi
fire/fire = aggi
candle/fire = jāleti
gem-stone/gem = maṇi
treasure/gem = nidhi
face-with-thermometer/ill = vyādhi
face-with-head-bandage/ill = kuṭṭhī
person-bowing/pray = vandati namassati
give/give = dadāti dātu vadaññū dāna
receive/give = labhati
grab = gaṇhāti
study = uggaṇhāti
angry-face-with-horns/enemy* = ari sattu
smiling-face-with-horns/enemy* = pāpakārī pāpa pāpamitta
leopard = dīpi
snake = ahi bhogī
water-wave/sea = udadhi sindhu
mountain/mountain = giri
snow-capped-mountain/mountain = himavantu
stick = yaṭṭhi
crossed-swords/kill = asi
belly = kucchi
heap = rāsi
leave/walk = nikkhamati
sunrise-over-mountains/sun = udeti pāto
bite = ḍasati
hit = paharati
dog = sunakha
house/house = geha
closed-book = potthaka
brain/wise* = paññā
wise/wise* = paṇḍita vidū viññū viññātu buddhimantu paññavantu atthaññū
rabbit* = sīghaṃ
inside = anto
outside = bahi
above = upari
below = adho
elephant/elephant* = mahanta
mouse/mouse* = khuddaka
blue-circle/color = nīla
red-circle/color = ratta
black-circle/color = kāḷa
white-circle/color = seta
shield/shield = pāleti gopeti rakkhati
thief = coreti
thinking-face = cinteti
offer = pūjeti pūjā
put* = ṭhapeti pakkhipati
drop = pāteti
prohibited* = mā na natthi
chop/axe = chindati
axe/axe = pharasu
stop-sign = rundhati
awake* = bujjhati
ear/ear = suṇoti suṇāti
listener/ear = sotu sotar
straight-ruler/measure = miṇāti
balance-scale/measure = tulā
trophy/win = jināti jayati
winner/win = jetu
pluck = ocināti
fly/bird = uḍḍeti
yarn = vunoti
cup-with-straw/drink = pivati
charioteer/cart = pājeti sārathī
chariot/cart = ratha
automobile/cart = yāna
old-man/old = dīghajīvī
man-lifting-weights = balī balavantu
garlandman/garland = mahī
garland/garland = mālā
many* = gaṇī parisā sabhā
umbrella = chattī
owner* = sāmī
rich/rich = seṭṭhī dhanavantu
pie* = bhāgī
minister = mantī amacca
elephant/elephant = hatthī karī
bigtusk/elephant = dāṭhī
trunk/elephant = soṇḍā
tusk/elephant = dāṭhā
peacock = sikhī
with* = saha saddhiṃ
cooked-rice/food = odana bhatta
sunset/sun = sāyaṇha sāyaṃ
index-pointing-at-the-viewer* = tvaṃ
me* = ahaṃ
pouting-face = kodha
man-teacher/teach = garu satthu vinetu
rat = ākhu
bridge-at-night = setu
triangular-flag = ketu
spoon = kaṭacchu
bamboo/tree = veḷu
sugarcane/tree = ucchu
brother/child = bhātu
father/man = pitu
grandson/child = nattu
work = karoti kattu katuṃ
smiling-face-with-halo* = guṇavantu sīlavantu puññavantu sappurisa kusalakamma
famous* = yasavantu
prince* = kulavantu
mango* = phalavantu
infinity* = sadā
touch = āmasati
microphone/sing = gāyati gāyituṃ
musical-notes/sing = gīta
lotus/flower = paduma
servant = sevaka
robe = cīvara
girl/child = dārikā
princess/woman = kaññā
passenger-ship = nāvā
neck = gīvā
compass = disā
tongue = jivhā
shin/foot = jaṅghā
army = senā
nose = nāsā
cave = guhā
palanquin = dolā
branch/tree = sākhā
mother/woman = ammā
hungry/food = khudā
hall/house = sālā
package = mañjūsā
lizard = godhā
sand/ground = vālukā
sake/drink = surā
lanka/world = laṅkā
vine/tree = latā
ground/ground = vasudhā
thirsty/drink = pipāsā
"""


def main():
    svg, words = {}, {}
    for line in MAP.strip().splitlines():
        head, ws = line.split(" = ")
        quiz = 0 if head.endswith("*") else 1
        pic, _, group = head.rstrip("*").partition("/")
        if pic not in svg:
            body = OWN.get(pic) or ic(pic)
            body = body.replace("@TRUNK", ring(*TRUNK)).replace("@TUSK", ring(*TUSK))
            svg[pic] = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 64 64">{body}</svg>'
        for w in ws.split():
            assert w not in words, "trùng: " + w
            words[w] = [pic, group or pic, quiz]
    import pathlib
    vocab = {w["pali"]: w["vi"] for p in sorted(pathlib.Path("data").glob("hk*.json")) for w in json.load(open(p, encoding="utf-8"))["vocab"]}
    print("không có trong từ vựng:", [w for w in words if w not in vocab])
    print("chưa có hình:", "; ".join(f"{p}={v}" for p, v in vocab.items() if p not in words))
    json.dump(dict(source="Microsoft Fluent Emoji (MIT) và hình vẽ thêm", svg=svg, w=words), open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(len(words), "từ /", len(vocab), ";", len(svg), "hình")


TRUNK = (17, 51, 10)
TUSK = (21, 37, 9)
if __name__ == "__main__":
    main()
