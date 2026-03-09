import socket

target = input("Enter Target IP: ")

print("Scanning Target:", target)
print("-" * 40)

for port in range(1, 1025):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            print(f"Port {port} is OPEN | Service: {service}")

        s.close()

    except KeyboardInterrupt:
        print("Scan stopped")
        break