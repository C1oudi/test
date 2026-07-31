import random

def generate_mac():
    return ':'.join(f'{random.randint(0, 255):02X}' for _ in range(6))

def generate_ip(pc_number):
    return f"192.168.1.{pc_number + 10}"

class PC:
    def __init__(self, name, ip, mac):
        self.name = name
        self.ip - ip
        self.mac = mac
        self.arp_table = {}
        self.packets_received = []

    def arp_request(self, target_ip):
        if target_ip in self.arp_table:
            return self.arp_table[target_ip]
        else:
            return None

    def arp_reply(self, target_ip, target_mac):
        self.arp_table[target_ip] = target_mac


    def receive_packet(self, packet, from_device):
        self.packets_received.append({
            'from': from_device,
            'packet': packet
        })

    def __str__(self):
        return f"{self.name} (IP: {self.ip}, MAC: {self.mac})"


class Switch:
    def __init__(self, name):
        self.name = name
        self.mac_table = {}
        self.ports = []
        self.port_to_device = {}

    def add_port(self, device):
        port_number = len(self.ports)
        self.ports.append(device)
        self.port_to_device[port_number] = device
        return port_number

    def learn_mac(self, mac, port):
        self.mac_table[mac] = port

    def forward_frame(self, frame, from_device):
        dst_mac = frame['dst_mac']
        src_mac = frame['src_mac']
        src_port = None
        for port, device in self.port_to_device.items():
            if device == from_device:
                src_port = port
                break
        self.learn_mac(src_mac, src_port)

        if dst_mac in self.mac_table:
            dest_port = self.mac_table[dst_mac]
            dest_device = self.port_to_device.get(dest_port)
            if dest_device:
                return dest_device
            else:
                return None
        else:
            return None

    def __str__(self):
        return f"{self.name} (портов: {len(self.ports)})"