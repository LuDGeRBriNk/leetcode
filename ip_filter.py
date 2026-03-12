def get_top_ips(log_file, n):
    INDEX = 0  # Assuming the ip is the first element in the log line.
    ip_counts = {}
    with open(log_file, 'r') as f:
        for line in f:
            ip = line.split()[INDEX]
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

    # Sort the IPs by count and return the top n.
    top_ips = sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)[:n]
    return [ip for ip, count in top_ips]

