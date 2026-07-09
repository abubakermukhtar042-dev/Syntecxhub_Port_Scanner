# 🔍 Python Multithreaded TCP Port Scanner

A fast, reliable, and lightweight TCP connect port scanner built with Python. This tool leverages the `socket` library for network connections and `concurrent.futures` for multithreading, drastically reducing scan times across large port ranges.

**This project was developed as a practical task during my Cybersecurity Virtual Internships (SYNTECXHUB) to demonstrate hands-on network reconnaissance and Python scripting skills.**

## ✨ Features
* **Multithreading:** Utilizes a ThreadPoolExecutor to scan up to 100 ports concurrently, making it significantly faster than sequential scanners.
* **Robust Exception Handling:** Accurately categorizes and handles open ports, closed ports (`ConnectionRefusedError`), and filtered/dropped packets (`socket.timeout`).
* **Automated Logging:** Keeps the terminal output clean by only displaying open ports, while silently writing a comprehensive record of all results (Open, Closed, Filtered) to a `scan_results.log` file.
* **Dynamic Inputs:** Prompts the user to define the target IP/Hostname and custom port ranges on the fly.

## 🛠️ Prerequisites
* Python 3.x
* No external libraries required (uses only built-in Python modules).

## 🚀 Usage

1. Clone the repository to your local machine:
   ```bash
   git clone [https://github.com/abubakermukhtar042-dev/Syntecxhub_Port_Scanner.git](https://github.com/abubakermukhtar042-dev/Syntecxhub_Port_Scanner.git)
