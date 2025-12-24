# Secure Peer-to-Peer Messaging Application

## Course Information
- Course: Sistem Terdistribusi
- Project Type: Final Project
- Topic: Encrypted Peer-to-Peer Messaging
- Language: Python
- Architecture: Decentralized Peer-to-Peer
- Encryption: Symmetric Encryption (Fernet)

## Overview
This project implements a secure peer-to-peer (P2P) messaging application where each node acts simultaneously as a client and a server. The system enables direct communication between peers without relying on any centralized server, database, or machine learning components.

To ensure message confidentiality, all transmitted messages are encrypted before being sent over the network and decrypted upon reception. Network traffic analysis using Wireshark confirms that plaintext messages are not visible during transmission.

## Key Features
- Fully decentralized peer-to-peer architecture
- Bidirectional communication between peers
- Symmetric encryption for secure messaging
- Graphical User Interface (GUI)
- Multithreaded message handling
- No centralized server, database, or ML usage

## Project Structure

## Architecture Description
Each peer runs:
- A server thread to listen for incoming encrypted messages
- A client module to initiate outgoing connections
- An encryption module that transparently encrypts and decrypts messages
- A GUI layer for user interaction

This design ensures decentralization, fault tolerance, and compliance with distributed systems principles.

## Installation
1. Ensure Python 3.8 or higher is installed.
2. Install dependencies:

## How to Run
1. Start the application on two different machines or terminals.
2. Run:
3. Enter peer IP address and port.
4. Start exchanging encrypted messages.

## Security Verification
Wireshark was used to capture network packets during message transmission. The payload inspection confirmed that messages are encrypted and not readable in plaintext.

## Limitations
- Symmetric key is pre-shared and hardcoded.
- No authentication or key exchange mechanism implemented.
- Designed for small-scale peer communication.

## Future Improvements
- Implement secure key exchange
- Add peer authentication
- Improve scalability for multiple peers
- Add fault tolerance and reconnection handling

## Author
Zayyanu Awwal 
L0123147 
Program Studi Informatika  
Universitas Sebelas Maret
