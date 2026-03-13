from scapy.layers.inet import IP

def extract_packet_info(packets):

    packet_data = []

    for packet in packets:

        if IP in packet:
            packet_data.append({
                "source_ip": packet[IP].src,
                "destination_ip": packet[IP].dst,
                "protocol": packet[IP].protocol
            })

    return packet_data