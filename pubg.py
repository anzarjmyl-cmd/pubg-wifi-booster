import os
import re
import subprocess
import statistics

def clear():
    os.system("clear")

def ping_test():
    print("\n🎮 تحليل اتصال PUBG")
    print("==========================")

    try:
        result = subprocess.run(
            ["ping", "-c", "10", "-W", "3", "google.com"],
            capture_output=True,
            text=True,
            timeout=40
        )

        output = result.stdout
        times = re.findall(r"time[=<]([\d.]+)\s*ms", output)

        sent = 10
        received = len(times)
        lost = sent - received

        print("\n📊 النتائج:")
        print("المرسلة:", sent)
        print("المستلمة:", received)
        print("المفقودة:", lost)

        if times:
            values = [float(x) for x in times]

            avg = statistics.mean(values)
            minimum = min(values)
            maximum = max(values)

            print(f"\nمتوسط البنج: {avg:.2f} ms")
            print(f"أقل بنج: {minimum:.2f} ms")
            print(f"أعلى بنج: {maximum:.2f} ms")

            if len(values) > 1:
                jitter = statistics.pstdev(values)
                print(f"تذبذب البنج: {jitter:.2f} ms")

            loss = lost / sent * 100
            print(f"فقدان البيانات: {loss:.0f}%")

            print("\n📶 تقييم الاتصال:")

            if avg < 60 and jitter < 15 and loss == 0:
                print("ممتاز 🟢")
            elif avg < 120 and loss == 0:
                print("جيد 🟡")
            else:
                print("يحتاج إلى تحسين 🔴")

        else:
            print("تعذر الحصول على استجابة من الخادم.")

    except Exception as e:
        print("حدث خطأ:", e)

    input("\nاضغط Enter للعودة")

def menu():
    while True:
        clear()

        print("==========================")
        print("   PUBG WIFI BOOSTER")
        print("       VERSION 2")
        print("==========================")
        print("1 - تحليل البنج")
        print("2 - خروج")

        choice = input("\nاختر رقم: ")

        if choice == "1":
            ping_test()

        elif choice == "2":
            break

menu()
