<div align="center">

# 🌐 mesh-chat-p2p

**A decentralized, terminal-based P2P chat application using WebRTC and Python.**

[![PyPI version](https://badge.fury.io/py/mesh-chat-p2p.svg)](https://badge.fury.io/py/mesh-chat-p2p)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

<br/>

</div>

---

## ✨ Why this exists

Sometimes you need to send a secure message to someone without going through a central server (Discord, Slack, etc.). 

**mesh-chat-p2p** creates a direct, peer-to-peer encrypted connection between two terminals over the internet using WebRTC (`aiortc`). There are no servers involved in the chat logic; the initial handshake is done out-of-band (by copy/pasting an offer string over whatever channel you prefer).

### Features
- 🔒 **End-to-End Encrypted:** WebRTC data channels are encrypted by default via DTLS.
- 📡 **Serverless (P2P):** Messages flow directly between IPs.
- 💻 **Terminal Native:** Clean UI powered by `rich`.

---

## 🚀 Quickstart

### Install
```bash
pip install mesh-chat-p2p
```

### Usage

**Person A (Creates the Chat):**
```bash
meshchat Alice --create
```
*Person A will see an "Offer String". They send this string to Person B.*

**Person B (Joins the Chat):**
```bash
meshchat Bob --join
```
*Person B pastes the Offer String. They will then generate an "Answer String" to send back to Person A.*

*Once Person A pastes the Answer String, the WebRTC tunnel connects directly between the two computers.*

---

## 🤖 AI Agent Context

See [CLAUDE.md](CLAUDE.md) for contribution guidelines.

---

## 📄 License

MIT © Varun Ruhella. See [LICENSE](LICENSE) for details.
