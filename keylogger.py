import os
from evdev import InputDevice, categorize, ecodes, list_devices

# مسار ملف الحفظ: جنب السكربت نفسه
base_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(base_dir, "data.txt")

# خريطة تحويل اسم المفتاح -> الحرف اللي يتكتب
KEY_MAP = {
    "KEY_SPACE": " ",
    "KEY_ENTER": "\n",
    "KEY_TAB": "\t",
}


def find_keyboard():
    """يدور على أول جهاز إدخال بيدعم مفاتيح الحروف (يعني كيبورد)."""
    for path in list_devices():
        dev = InputDevice(path)
        caps = dev.capabilities().get(ecodes.EV_KEY, [])
        if ecodes.KEY_A in caps:
            return dev
    return None


def main():
    dev = find_keyboard()
    if dev is None:
        print("مفيش كيبورد اتلاقى. جرب تشغل السكربت بصلاحيات root (sudo).")
        return

    print(f"بيسجل من الجهاز: {dev.name} ({dev.path})")
    print(f"هيتحفظ في: {output_path}")
    print("دوس Esc عشان توقف التسجيل.")
    print("-" * 40)

    session_buffer = []  # بيجمع اللي اتسجل في الجلسة دي بس، عشان الخلاصة في الآخر

    with open(output_path, "a", encoding="utf-8") as file:
        file.write("salah\n")
        file.flush()

        for event in dev.read_loop():
            if event.type != ecodes.EV_KEY:
                continue

            key_event = categorize(event)

            # نسجل بس وقت الضغط (key down)، مش وقت الرفع
            if key_event.keystate != key_event.key_down:
                continue

            key_name = key_event.keycode
            if isinstance(key_name, list):  # بعض المفاتيح بترجع أكتر من اسم
                key_name = key_name[0]

            if key_name == "KEY_ESC":
                break

            char = None
            if key_name in KEY_MAP:
                char = KEY_MAP[key_name]
            elif key_name.startswith("KEY_") and len(key_name) == 5:
                # يعني KEY_A, KEY_B .. KEY_Z
                char = key_name[-1].lower()
            elif key_name.startswith("KEY_") and key_name[4:].isdigit():
                # KEY_1, KEY_2 ...
                char = key_name[4:]

            if char is not None:
                file.write(char)
                file.flush()
                session_buffer.append(char)
                # خلاصة مختصرة live: بنعرض آخر سطر اتكتب لحد دلوقتي بدل ما نطبع كل حرف لوحده
                live_line = "".join(session_buffer).split("\n")[-1]
                print(f"\r[تسجيل حي] {live_line}", end="", flush=True)

    typed = "".join(session_buffer)
    lines_typed = typed.count("\n") + (1 if typed and not typed.endswith("\n") else 0)
    print()  # سطر جديد بعد الخط الحي
    print("-" * 40)
    print("خلاصة الجلسة:")
    print(f"  عدد الحروف المسجلة: {len(typed)}")
    print(f"  عدد الأسطر: {lines_typed}")
    preview = typed if len(typed) <= 80 else typed[:77] + "..."
    print(f"  المحتوى: {preview!r}")
    print(f"  اتحفظ في: {output_path}")


if __name__ == "__main__":
    main()
