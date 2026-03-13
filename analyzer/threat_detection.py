def detect_suspicious(packet_data):

    suspicious_packets = []

    for packet in packet_data:

        if packet["protocol"] == 1:
            suspicious_packets.append(packet)

    return suspicious_packets