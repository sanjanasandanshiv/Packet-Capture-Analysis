import pandas as pd

def generate_report(packet_data):

    df = pd.DataFrame(packet_data)

    print("\nTop Source IPs")
    print(df["source_ip"].value_counts().head())

    print("\nTop Destination IPs")
    print(df["destination_ip"].value_counts().head())