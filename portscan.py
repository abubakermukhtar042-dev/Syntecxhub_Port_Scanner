import socket
import concurrent.futures
import logging
import time

# ---------------------------------------------------------
# 1. LOGGING SETUP
# ---------------------------------------------------------
# We configure the logging module to save all results (Open, 
# Closed, and Timeouts) into a text file so we have a record 
# of the scan, while keeping the terminal output clean.
logging.basicConfig(
    filename="scan_results.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# ---------------------------------------------------------
# 2. THE SCANNER FUNCTION (Sockets & Exceptions)
# ---------------------------------------------------------
def scan_port(ip, port):
    """Attempts to connect to a specific port on the target IP."""
    try:
        # Create a socket object
        # AF_INET = IPv4 address format
        # SOCK_STREAM = TCP connection
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            
            # Set a timeout (1 second). If a port is filtered by a 
            # firewall, it won't respond. This prevents the script 
            # from hanging forever waiting for a reply.
            sock.settimeout(1.0) 
            
            # Attempt the 3-way TCP handshake
            sock.connect((ip, port))
            
            # If the line above succeeds without throwing an error, the port is open!
            print(f"[+] Port {port} is OPEN")
            logging.info(f"Port {port} is OPEN")
            
    # Exception Handling: Categorizing the failures
    except socket.timeout:
        # The connection took too long (often means a firewall dropped the packet)
        logging.info(f"Port {port} is TIMED OUT (Filtered)")
        
    except ConnectionRefusedError:
        # The server actively rejected the connection (port is closed)
        logging.info(f"Port {port} is CLOSED")
        
    except Exception as e:
        # Catch any other unexpected network errors
        logging.error(f"Port {port} ERROR: {e}")

# ---------------------------------------------------------
# 3. MAIN EXECUTION & CONCURRENCY
# ---------------------------------------------------------
def main():
    print("--- Python TCP Port Scanner ---")
    
    # User Options: Ask for the target and port range
    target = input("Enter target IP or hostname (e.g., 192.168.1.1): ")
    
    try:
        # Resolve hostname to an IP address just in case a domain name is entered
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("[-] Error: Could not resolve hostname. Please check the address.")
        return

    print(f"Target IP resolved to: {target_ip}")
    
    # Get port range from the user
    start_port = int(input("Enter starting port (e.g., 1): "))
    end_port = int(input("Enter ending port (e.g., 1024): "))
    
    print(f"\nScanning {target_ip} from port {start_port} to {end_port}...")
    print("Open ports will appear here. ALL results are saving to 'scan_results.log'.\n")
    
    start_time = time.time()

    # Concurrency (Threads): 
    # ThreadPoolExecutor automatically manages a pool of worker threads.
    # max_workers=100 means we can scan up to 100 ports simultaneously.
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        for port in range(start_port, end_port + 1):
            # Submit each port to the thread pool to be scanned
            executor.submit(scan_port, target_ip, port)

    end_time = time.time()
    print(f"\nScan completed in {end_time - start_time:.2f} seconds.")

if __name__ == "__main__":
    main()
