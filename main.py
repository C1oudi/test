import os
import time
from devices import PC, Switch, generate_mac, generate_ip

class NetworkSimulator:
    def __init__(self):
        self.pcs = []
        self.switch = None
        self.connections = {}
        self.log = []
        self.packet_id = 0

    def create_network(self):
        self.print_header("СОЗДАНИЕ СЕТИ")
        while True:
            try:
                count = int(input("Введите количество ПК: "))
                if count < 2:
                    print("Нужно минимум 2 ПК для отправки пакетов.")
                    continue
                break
            except ValueError:
                print("Введите число.")

        print("\nГенерация ПК...")
        for i in range(1, count + 1):
            name = f"PC{i}"
            ip = generate_ip(i)
            mac = generate_mac()
            pc = PC(name, ip, mac)
            self.pcs.append(pc)
            print(f" {pc}")
        
        self.switch = Switch("SW1")
        print(f"\nСоздан коммутатор {self.switch}")
        
        print("\nПодключение ПК к коммутатору:")
        for pc in self.pcs:
            port = self.switch.add_port(pc)
            self.connections[pc] = port
            print(f"  {pc.name} -> {self.switch.name} (порт {port})")
        
        self.add_log("Сеть создана!", "green")
        self.print_network_info()    