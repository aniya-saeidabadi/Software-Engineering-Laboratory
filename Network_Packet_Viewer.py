from scapy.all import get_if_list, sniff, IP, IPv6, TCP, UDP, ICMP, ARP


def show_packet(packet):
    """نمایش اطلاعات کلی یک بسته، بدون نمایش محتوای آن"""

    source = "نامشخص"
    destination = "نامشخص"
    protocol = "سایر"
    source_port = "-"
    destination_port = "-"

    # بررسی آدرس‌های IP نسخه ۴
    if IP in packet:
        source = packet[IP].src
        destination = packet[IP].dst

    # بررسی آدرس‌های IP نسخه ۶
    elif IPv6 in packet:
        source = packet[IPv6].src
        destination = packet[IPv6].dst

    # تشخیص پروتکل و پورت‌ها
    if TCP in packet:
        protocol = "TCP"
        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport
    elif UDP in packet:
        protocol = "UDP"
        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport
    elif ICMP in packet:
        protocol = "ICMP"
    elif ARP in packet:
        protocol = "ARP"
        source = packet[ARP].psrc
        destination = packet[ARP].pdst

    print("مبدا:", source)
    print("مقصد:", destination)
    print("پروتکل:", protocol)
    print("پورت مبدا:", source_port)
    print("پورت مقصد:", destination_port)
    print("اندازه بسته:", len(packet), "بایت")
    print("-" * 40)


# دریافت فهرست کارت‌های شبکه موجود
interfaces = get_if_list()

if not interfaces:
    print("هیچ کارت شبکه‌ای پیدا نشد.")
else:
    print("کارت‌های شبکه:")
    for index, interface in enumerate(interfaces, start=1):
        print(index, "-", interface)

    try:
        choice = int(input("شماره کارت شبکه موردنظر را وارد کنید: "))

        if choice < 1 or choice > len(interfaces):
            print("شماره واردشده معتبر نیست.")
        else:
            selected_interface = interfaces[choice - 1]
            print("\nدر حال دریافت ۱۰۰ بسته از کارت شبکه انتخاب‌شده...")
            print("فقط اطلاعات کلی بسته‌ها نمایش داده می‌شود.\n")

            # دریافت تعداد مشخصی بسته از رابط انتخاب‌شده
            packets = sniff(
                iface=selected_interface,
                count=100,
                prn=show_packet,
                store=False
            )

            print("دریافت بسته‌ها تمام شد.")

    except ValueError:
        print("لطفاً یک عدد وارد کنید.")
    except PermissionError:
        print("برای اجرای برنامه، ترمینال را با دسترسی Administrator باز کنید.")
    except Exception as error:
        print("خطا در دریافت بسته‌ها:", error)
