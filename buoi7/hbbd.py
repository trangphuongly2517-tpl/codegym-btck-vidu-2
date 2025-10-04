# happy_birthday.py
# Chúc mừng sinh nhật chạy trong VS Code Terminal (không cần cài thư viện ngoài)

import os, time, random, shutil

# ===== Tùy chỉnh nhanh =====
TEN = "Di"   # đổi thành tên người cần chúc
TUOI = 22                 # tuổi (tuỳ chọn, để None nếu không muốn hiển thị)
THOI_GIAN_PHaoHOA = 6     # giây bắn pháo hoa
# ===========================

CSI = "\033["  # ANSI escape
RESET = CSI + "0m"

COLORS = ["31", "32", "33", "34", "35", "36", "91", "92", "93", "94", "95", "96"]

def clr():
    os.system("cls" if os.name == "nt" else "clear")

def color(text, code):
    return f"{CSI}{code}m{text}{RESET}"

def rainbow(text):
    out = []
    for i, ch in enumerate(text):
        if ch.strip() == "":
            out.append(ch)
        else:
            out.append(color(ch, COLORS[i % len(COLORS)]))
    return "".join(out)

def cake(name, age):
    # Bánh kem ASCII
    top = "  " + "🕯 " * 7
    cake_body = [
        "       ┏━━━━━━━━━━━━━━━┓",
        "       ┃  🎂  🎂  🎂   ┃",
        f"       ┃  {name:^11.11}  ┃",
        f"       ┃   {('Tuổi ' + str(age)) if age else 'H-P-B!':^11}  ┃",
        "       ┗━━━━━━━━━━━━━━━┛"
    ]
    return "\n".join([top] + cake_body)

def banner(name):
    # ASCII art cho chữ "Di"
    text_lines = []
    text_lines.append("  ██████╗ ██╗ ")
    text_lines.append("  ██╔══██╗██║ ")
    text_lines.append("  ██║  ██║██║ ")
    text_lines.append("  ██║  ██║██║ ")
    text_lines.append("  ██████╔╝██║ ")
    text_lines.append("  ╚═════╝ ╚═╝ ")
    text_lines.append("")
    text_lines.append(f"   Chúc mừng sinh nhật, {name}!")
    # tô màu rainbow từng dòng
    return "\n".join(rainbow(line) for line in text_lines)

def fireworks(duration=5):
    cols, rows = shutil.get_terminal_size((80, 24))
    cols = max(40, cols)
    rows = max(20, rows)
    start = time.time()
    sprites = ["*", "✦", "✶", "✸", "✺", "•", "✨", "❇", "★", "☆", "🎈", "🎉"]
    trails = ["|", "/", "-", "\\"]
    while time.time() - start < duration:
        clr()
        # tiêu đề nhỏ
        print(color("BÙM! PHÁO HOA SINH NHẬT 🎉", "93"))
        # vẽ một số “tia” ngẫu nhiên
        frame = [[" " for _ in range(cols)] for _ in range(rows)]
        for _ in range(120):
            x = random.randint(2, cols - 3)
            y = random.randint(3, rows - 2)
            ch = random.choice(sprites if random.random() > 0.25 else trails)
            frame[y][x] = ch
        # viền nhẹ
        for x in range(cols):
            frame[2][x] = "-"
            frame[rows - 2][x] = "-"
        for y in range(2, rows - 1):
            frame[y][1] = "|"
            frame[y][cols - 2] = "|"
        # đổ màu từng dòng
        for r in range(rows):
            line = "".join(frame[r])
            print(color(line, random.choice(COLORS)))
        time.sleep(0.08)

def main():
    clr()
    print(banner(TEN))
    print()
    print(cake(TEN, TUOI))
    print()
    print(color("Chúc bạn luôn vui vẻ, khỏe mạnh, hạnh phúc và thành công! 💖", "92"))
    print(color("Nhấn Enter để bắn pháo hoa...", "94"))
    try:
        input()
    except EOFError:
        pass
    fireworks(THOI_GIAN_PHaoHOA)
    clr()
    print(banner(TEN))
    print()
    print(cake(TEN, TUOI))
    print()
    print(color("🎁 Wish: Mọi điều như ý trong tuổi mới!", "96"))
    print(color("— From VS Code with love 💙", "94"))

if __name__ == "__main__":
    main()
