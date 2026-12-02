# KHÔNG BUÔNG - Terminal Lyric Animation Engine (Clean Exit + Fixed Header Edition)
# Yêu cầu: Cài đặt thư viện pygame (pip install pygame) và đặt file nhạc (music.mp3 / background_music.mp3) cùng thư mục.

import os
import sys
import time
import math
import shutil

# Kích hoạt hỗ trợ mã màu ANSI 24-bit trên Windows CMD/Terminal
if os.name == 'nt':
    os.system("")

try:
    import pygame
    PYGAME_OK = True
except ImportError:
    PYGAME_OK = False

# ==========================================
# CẤU HÌNH BÀI HÁT & TIMING
# ==========================================
SONG_TITLE = "KHÔNG BUÔNG"
LEFT_MARGIN = "  "  # Lề trái cố định

LYRIC_DATA = [
    # (Thời gian bắt đầu (giây), Tốc độ gõ, Chế độ hiệu ứng, Lời bài hát)
    (0.0,  0.045, "neon_pink",   "Anh cố để chi vậy? Rồi cũng ra như này"),
    (4.0,  0.045, "heartbeat",   "Cứ vun mối tình, mặc tấm thân hao gầy"),
    (7.0,  0.045, "gold_amber",  "Liệu có phút giây nào người xót anh không vậy?"),
    (10.0, 0.045, "sky_pastel",  "Mọi thứ chỉ để anh gánh lấy..."),
    (12.0, 0.020, "break",       ""),
    
    (14.0, 0.045, "wave",        "Chẳng phút giây nào anh hết yêu em"),
    (17.0, 0.050, "neon_pink",   "Mỗi lần ướt mi hoen là do anh nhớ em thêm"),
    (21.0, 0.055, "sunfire",     "Tại sao lại nói yêu anh mà lại để mi anh ướt nhèm???"),
    (25.5, 0.020, "break",       ""),
    
    (28.5, 0.055, "sky_pastel",  "Em cũng có nỗi niềm của riêng mình"),
    (32.0, 0.055, "heartbeat",   "Em xin lỗi đã bỏ anh một mình"),
    (36.0, 0.040, "wave",        "Sau bao tháng năm ta cùng chung đường"),
    (39.0, 0.045, "gold_amber",  "Giờ hai đứa hai nơi..."),
    (42.0, 0.020, "break",       ""),
    
    (43.0, 0.045, "neon_pink",   "Đoạn cảm xúc tưởng như là lâu dài"),
    (46.0, 0.045, "sky_pastel",  "Nhưng lại kết thúc bất ngờ vì hiểu lầm"),
    (49.0, 0.045, "sunfire",     "Em trách sao lúc đó mình không vì nhau mà cố..."),
    (53.0, 0.020, "break",       ""),
    
    (56.0, 0.045, "heartbeat",   "Em vẫn còn nhớ những lần mình đã hứa hẹn"),
    (59.0, 0.045, "wave",        "Cùng nhau mãi mãi chẳng rời xa"),
    (62.0, 0.050, "gold_amber",  "Và môi hôn vẫn để lại đó bao ngọt ngào xưa..."),
    (65.0, 0.020, "break",       ""),
    
    (69.0, 0.045, "neon_pink",   "Giờ thì đã quá trễ rồi vì phút bốc đồng"),
    (72.0, 0.045, "sky_pastel",  "Mà đôi ta chẳng thể nào cạnh bên"),
    (76.0, 0.045, "sunfire",     "Hỏi: 'Em còn yêu không?', em trả lời là: 'Không còn'"),
    (79.0, 0.070, "gold_amber",  "Nhưng đó chỉ là dối lòng...")
]

# ==========================================
# TIỆN ÍCH GIAO DIỆN & MÀU SẮC SÁNG
# ==========================================
def rgb(r, g, b):
    return f"\033[38;2;{max(0, min(255, int(r)))};{max(0, min(255, int(g)))};{max(0, min(255, int(b)))}m"

def bg_rgb(r, g, b):
    return f"\033[48;2;{max(0, min(255, int(r)))};{max(0, min(255, int(g)))};{max(0, min(255, int(b)))}m"

RESET = "\033[0m"
BOLD = "\033[1m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"

def clear_screen():
    sys.stdout.write("\033[2J\033[3J\033[H")
    sys.stdout.flush()

def get_header_lines(has_music=False):
    box_w = 56
    inner_w = box_w - 2
    border_color = rgb(120, 225, 255)
    title_color = rgb(255, 255, 255) + BOLD
    sub_color = rgb(255, 210, 140)
    status = "♫ ĐANG PHÁT NHẠC NỀN" if has_music else "♪ CHẾ ĐỘ HIỂN THỊ LYRIC"
    
    return [
        LEFT_MARGIN + border_color + "╔" + "═" * inner_w + "╗" + RESET,
        LEFT_MARGIN + border_color + "║" + title_color + SONG_TITLE.center(inner_w) + border_color + "║" + RESET,
        LEFT_MARGIN + border_color + "║" + sub_color + status.center(inner_w) + border_color + "║" + RESET,
        LEFT_MARGIN + border_color + "╚" + "═" * inner_w + "╝" + RESET
    ]

def setup_fixed_header(has_music=False):
    """Thiết lập vùng cuộn bên dưới khung tiêu đề và giữ khung luôn đứng yên trên cùng."""
    clear_screen()
    header = get_header_lines(has_music)
    # Dòng 1 trống, dòng 2-5 là khung, dòng 6 trống -> vùng cuộn bắt đầu từ dòng 7
    header_end_row = len(header) + 2
    rows = shutil.get_terminal_size((80, 24)).lines
    
    sys.stdout.write("\n")
    for line in header:
        sys.stdout.write(line + "\n")
    sys.stdout.write("\n")
    
    # Giới hạn scroll region từ dòng 7 đến dòng cuối cùng của cửa sổ Terminal
    sys.stdout.write(f"\033[{header_end_row + 1};{rows}r")
    sys.stdout.write(f"\033[{header_end_row + 1};1H")
    sys.stdout.flush()

# ==========================================
# HỆ THỐNG PHÁT NHẠC
# ==========================================
def init_and_play_music():
    if not PYGAME_OK:
        return False
    try:
        pygame.mixer.init()
        danh_sach_nhac = ["background_music.mp3", "background_music.wav", "music.mp3", "music.wav"]
        file_nhac = next((f for f in danh_sach_nhac if os.path.exists(f)), None)
        if file_nhac:
            pygame.mixer.music.load(file_nhac)
            pygame.mixer.music.set_volume(0.6)
            pygame.mixer.music.play()
            return True
    except Exception:
        pass
    return False

# ==========================================
# CÁC HIỆU ỨNG CHỮ TÔNG MÀU SÁNG (CĂN TRÁI)
# ==========================================
def render_line(line, delay, mode, is_highlighted):
    n = len(line)
    bg = bg_rgb(28, 32, 48) if is_highlighted else ""
    prefix = f"{bg}{BOLD} " if is_highlighted else f"{BOLD}"
    suffix = f" {RESET}" if is_highlighted else RESET

    if mode == "wave":
        wave_width = 6
        for pos in range(n + wave_width):
            frame = prefix
            for j, ch in enumerate(line):
                dist = abs(j - pos)
                if dist <= wave_width:
                    ratio = 1 - (dist / wave_width)
                    r = 160 + int(95 * ratio)
                    g = 235 + int(20 * ratio)
                    b = 255
                else:
                    r, g, b = (150, 235, 255) if j < pos else (120, 175, 210)
                frame += f"{rgb(r, g, b)}{ch}"
            sys.stdout.write(f"\r{LEFT_MARGIN}{frame}{suffix}")
            sys.stdout.flush()
            time.sleep(delay * 0.65)
        print()
        return

    sys.stdout.write(LEFT_MARGIN + prefix)
    for i, ch in enumerate(line):
        progress = i / max(n - 1, 1)
        
        if mode == "neon_pink":
            r = 255
            g = 130 + int(115 * progress)
            b = 185 + int(70 * progress)
            step_delay = delay
            
        elif mode == "heartbeat":
            pulse = (math.sin(i * 0.7) + 1) / 2
            r = 255
            g = 150 + int(105 * pulse)
            b = 175 + int(80 * pulse)
            step_delay = delay * (0.75 if pulse > 0.6 else 1.15)
            
        elif mode == "sunfire":
            flicker = (math.sin(i * 1.5) + 1) / 2
            r = 255
            g = 195 + int(60 * flicker)
            b = 90 + int(110 * flicker)
            step_delay = delay
            
        elif mode == "sky_pastel":
            r = 140 + int(60 * progress)
            g = 225 + int(30 * progress)
            b = 255 - int(25 * progress)
            step_delay = delay * 1.05
            
        else:  # gold_amber
            glow = (math.cos(i * 0.5) + 1) / 2
            r = 255
            g = 215 + int(40 * glow)
            b = 145 + int(95 * glow)
            step_delay = delay

        sys.stdout.write(f"{rgb(r, g, b)}{ch}")
        sys.stdout.flush()
        time.sleep(step_delay)
        
    sys.stdout.write(suffix + "\n")
    sys.stdout.flush()

# ==========================================
# LUỒNG CHẠY CHÍNH
# ==========================================
def main():
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.flush()
    
    has_music = init_and_play_music()
    setup_fixed_header(has_music)
    
    start_time = time.time()
    active_line_idx = 0

    try:
        for target_time, speed, mode, text in LYRIC_DATA:
            elapsed = time.time() - start_time
            if elapsed < target_time:
                time.sleep(target_time - elapsed)

            if mode == "break" or not text:
                print()
                continue

            is_highlighted = (active_line_idx % 2 == 1)
            render_line(text, speed, mode, is_highlighted)
            active_line_idx += 1

        total_elapsed = time.time() - start_time
        if total_elapsed < 90:
            time.sleep(90 - total_elapsed)

        footer_text = f"— Hết bài: {SONG_TITLE} —"
        print("\n" + LEFT_MARGIN + rgb(170, 230, 255) + footer_text + RESET)
        time.sleep(2)

    except KeyboardInterrupt:
        pass
    finally:
        if PYGAME_OK:
            pygame.mixer.music.stop()
        rows = shutil.get_terminal_size((80, 24)).lines
        # Reset vùng cuộn toàn màn hình và đưa con trỏ xuống cuối màn hình để prompt không đè lên khung
        sys.stdout.write(f"\033[1;{rows}r\033[{rows};1H" + SHOW_CURSOR + RESET + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()