import pytest
import asyncio
from mesh_chat.node import MeshNode

@pytest.mark.asyncio
async def test_webrtc_handshake():
    # Setup two nodes
    node1 = MeshNode("Alice")
    node2 = MeshNode("Bob")
    
    try:
        # Node 1 creates offer
        offer = await node1.create_offer("peer_bob")
        assert offer is not None
        assert type(offer) == str
        
        # Node 2 handles offer and creates answer
        answer = await node2.handle_offer("peer_alice", offer)
        assert answer is not None
        assert type(answer) == str
        
        # Node 1 handles answer
        await node1.handle_answer("peer_bob", answer)
        
        # In a real test, we would wait for the datachannel to open and exchange messages,
        # but aiortc requires an active event loop and network stack which can be flaky in CI without
        # proper mocking or STUN/TURN setups. This tests the signaling logic.
        assert "peer_bob" in node1.peers
        assert "peer_alice" in node2.peers
        
    finally:
        await node1.close()
        await node2.close()
