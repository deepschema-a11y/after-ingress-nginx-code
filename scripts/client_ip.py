"""client_ip.py - pick the client address, trusting only known proxies."""
import ipaddress

def client_ip(peer, xff, trusted=("10.0.0.0/8",)):
    nets = [ipaddress.ip_network(n) for n in trusted]
    def is_trusted(a):
        return any(ipaddress.ip_address(a) in n for n in nets)
    chain = [h.strip() for h in xff.split(",") if h.strip()] + [peer]
    for addr in reversed(chain):
        if not is_trusted(addr):
            return addr
    return chain[0]

if __name__ == "__main__":
    print(client_ip("10.1.1.1", "6.6.6.6, 203.0.113.9, 10.2.2.2"))
