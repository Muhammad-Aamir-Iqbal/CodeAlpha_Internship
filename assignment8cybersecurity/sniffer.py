from scapy.all import sniff, IP, TCP, UDP, Raw


def packet_callback(packet):
    if packet.haslayer(IP):
        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        protocol = packet[IP].proto

        print("\n------------------- Packet Details -------------------")
        print("Source IP:      ", source_ip)
        print("Destination IP: ", destination_ip)
        print("Protocol Number:", protocol)

        if packet.haslayer(TCP):
            print("Protocol Type:   TCP")
        elif packet.haslayer(UDP):
            print("Protocol Type:   UDP")
        else:
            print("Protocol Type:   Other")

        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print("Payload:", payload)

        print("------------------------------------------------------")


print("Starting Network Sniffer... Press Ctrl+C to stop\n")
print("Note: Run with administrator/root privileges\n")

sniff(prn=packet_callback, store=0)