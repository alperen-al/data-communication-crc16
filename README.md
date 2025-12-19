# Socket Programming – Error Detection with CRC16

## Project Description
This project demonstrates data transmission with error detection using socket programming in Python.

The system consists of three components:
- Client 1 (Sender)
- Server (Intermediate node with error injection)
- Client 2 (Receiver and error controller)

CRC16 is used as the error detection method.

---

## System Architecture

### Client 1 – Sender
- Takes text input from the user
- Generates CRC16 control information
- Sends data in the following packet format:

DATA|METHOD|CONTROL

Example:
HELLO|CRC16|87AF

---

### Server – Error Injector
- Receives data from Client 1
- Randomly corrupts one character in the data
- Forwards the corrupted packet to Client 2

---

### Client 2 – Receiver
- Receives the packet from the server
- Recalculates CRC16
- Compares received and computed control information
- Prints whether the data is correct or corrupted

---

## How to Run

Run the files in the following order:

1. server.py
2. client1.py
3. client2.py

Enter text in client1 when prompted.

---

## Sample Output

Received Data: alpereX  
Method: CRC16  
Sent Check Bits: 9980  
Computed Check Bits: CF15  
Status: DATA CORRUPTED

---

## Technologies Used
- Python 3
- Socket Programming
- CRC16 Error Detection
