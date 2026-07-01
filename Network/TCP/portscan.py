#!/usr/bin/env python
from scapy.all import IP, TCP, sr1

# 1. Указываем несколько целей с помощью структуры типа список по заданию
target_ips = ["192.168.211.172", "127.0.0.1", "scanme.nmap.org"]
# 2. Указываем необходимые порты
port_range = [22, 80, 443, 8080]

print("=== ЗАПУСК МНОГОЦЕЛЕВОГО SYN-СКАНЕРА SCAPY ===\n")

# 3. Используем конструкцию for с итерацией IP-адреса целей
for target_ip in target_ips:
    print(f" Начинаем сканирование хоста: {target_ip}")
    print("-" * 40)
    
    # Внутренний цикл для перебора портов
    for port in port_range:
        # Создаем TCP пакет с флагом SYN для сканирования порта
        ip_packet = IP(dst=target_ip)
        tcp_packet = TCP(dport=port, flags="S")
        
        # Отправляем пакет и получаем ответ
        response = sr1(ip_packet / tcp_packet, timeout=0.5, verbose=0)
        
        # Обрабатываем полученный ответ
        if response:
            # 18 в десятичной системе — это флаги SYN-ACK (биты 0x02 + 0x10)
            if response.haslayer(TCP) and response[TCP].flags == 18:
                print(f"  [+] Port {port}: open (SYN-ACK)")
            elif response.haslayer(TCP) and response[TCP].flags == 20: # RST-ACK
                print(f"  [-] Port {port}: closed")
    print("-" * 40 + "\n")from scapy.all import IP, TCP, sr, sr1

target_ip = "192.168.211.172"  # Замените на целевой IP адрес
port_range = [22,80,443,8080]  # Указать необходимые порты

for port in port_range:
    # Создаем TCP пакет с флагом SYN для сканирования порта
    ip_packet = IP(dst=target_ip)
    tcp_packet = TCP(dport=port, flags="S")
    
    # Отправляем пакет и получаем ответ
    response = sr1(ip_packet / tcp_packet, timeout=0.5, verbose=0)
    
    # Обрабатываем полученный ответ
    if response:
        if response.haslayer(TCP) and response[TCP].flags == 18:  # TCP SYN-ACK
            print(f"{port} open")
