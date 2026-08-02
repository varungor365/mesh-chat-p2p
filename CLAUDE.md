# mesh-chat-p2p - AI Agent Guidelines

## Agent Context
If a user asks you to add new features to this chat:
1. Understand that WebRTC connections require a signaling phase (Offers/Answers). If modifying connection logic, respect the asynchronous nature of `aiortc`.
2. Do not introduce a centralized server for chat messages. Keep it purely P2P over data channels.
