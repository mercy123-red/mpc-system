# MPC System

MPC System is a secure multi-party computation system based on Kyber key exchange, AES encryption, Feldman verifiable secret sharing, and finite-field computation. The project provides cryptographic modules, a client-server architecture, and a PyQt-based graphical interaction workflow.

## Features

- Kyber-based post-quantum key exchange
- AES encryption and decryption
- Shamir secret sharing
- Feldman verifiable secret sharing
- Secure addition and multiplication over finite fields
- PyQt-based graphical user interface
- Client-server communication workflow
- Chat-based parameter negotiation
- Importable Python modules for third-party programs
- Executable client and server support

## Project Structure

```text
mpc-system
├── AES_CBC.py
├── kyber.py
├── gen_shares.py
├── multiply.py
├── client.py
├── server
├── Login.py
├── Main.py
├── Admin.py
├── Sign_Up.py
├── examples
├── tests
├── tools
├── docs
├── IMG
├── README.md
├── LICENSE
└── requirements.txt
```

## Installation

```bash
git clone https://github.com/mercy123-red/mpc-system.git
cd mpc-system
python -m pip install -r requirements.txt
```

## Usage

Start the server:

```bash
python server/server.py
```

If the server entry is placed in the project root, run:

```bash
python server.py
```

Start the graphical client:

```bash
python Login.py
```

The graphical client supports user registration, login, parameter negotiation, Kyber key exchange, AES encrypted communication, secret sharing, Feldman verification, secure addition, and secure multiplication.

## Third-party Import Example

The core cryptographic modules can be imported by external Python programs.

```bash
python examples/demo_import.py
```

## Tests

```bash
pytest tests/test_basic_functions.py
```

## Security Check

```bash
bandit -r . -x build,dist,__pycache__,.idea,.venv,venv
python tools/security_keyword_scan.py
```

## Line Count

```bash
python tools/count_lines.py
```

## License

This project is released under the MIT License. Third-party dependencies follow their original licenses.
