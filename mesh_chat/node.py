import asyncio
import json
from aiortc import RTCPeerConnection, RTCSessionDescription, RTCDataChannel
from aiortc.contrib.signaling import object_from_string, object_to_string

class MeshNode:
    def __init__(self, username: str):
        self.username = username
        self.peers = {} # type: dict[str, RTCPeerConnection]
        self.channels = {} # type: dict[str, RTCDataChannel]
        self._on_message_callback = None
        
    def on_message(self, callback):
        self._on_message_callback = callback
        
    def _setup_channel(self, channel: RTCDataChannel, peer_id: str):
        self.channels[peer_id] = channel
        
        @channel.on("message")
        def on_message(message):
            try:
                data = json.loads(message)
                if self._on_message_callback:
                    self._on_message_callback(data["sender"], data["text"])
            except:
                pass
                
        @channel.on("close")
        def on_close():
            if peer_id in self.channels:
                del self.channels[peer_id]
                
    async def create_offer(self, peer_id: str) -> str:
        pc = RTCPeerConnection()
        self.peers[peer_id] = pc
        
        channel = pc.createDataChannel("chat")
        self._setup_channel(channel, peer_id)
        
        offer = await pc.createOffer()
        await pc.setLocalDescription(offer)
        
        return object_to_string(pc.localDescription)
        
    async def handle_offer(self, peer_id: str, offer_str: str) -> str:
        pc = RTCPeerConnection()
        self.peers[peer_id] = pc
        
        @pc.on("datachannel")
        def on_datachannel(channel):
            self._setup_channel(channel, peer_id)
            
        offer = object_from_string(offer_str)
        await pc.setRemoteDescription(offer)
        
        answer = await pc.createAnswer()
        await pc.setLocalDescription(answer)
        
        return object_to_string(pc.localDescription)
        
    async def handle_answer(self, peer_id: str, answer_str: str):
        if peer_id in self.peers:
            answer = object_from_string(answer_str)
            await self.peers[peer_id].setRemoteDescription(answer)
            
    def broadcast(self, text: str):
        msg = json.dumps({"sender": self.username, "text": text})
        for channel in self.channels.values():
            if channel.readyState == "open":
                channel.send(msg)
                
    async def close(self):
        for pc in self.peers.values():
            await pc.close()
        self.peers.clear()
        self.channels.clear()
