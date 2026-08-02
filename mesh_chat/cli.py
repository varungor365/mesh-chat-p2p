import argparse
import asyncio
import sys
from rich.console import Console
from rich.prompt import Prompt
from mesh_chat.node import MeshNode

console = Console()

async def interactive_chat(node: MeshNode):
    # This is a very simplified terminal chat loop
    # In a real app, you'd use a better async input reader (like prompt_toolkit)
    loop = asyncio.get_event_loop()
    
    while True:
        try:
            line = await loop.run_in_executor(None, input)
            if line.strip() == "/quit":
                break
            elif line.strip():
                node.broadcast(line)
                # print our own message locally
                console.print(f"[bold green]Me:[/bold green] {line}")
        except EOFError:
            break

async def main_async():
    parser = argparse.ArgumentParser(description="🌐 Mesh Chat P2P")
    parser.add_argument("username", help="Your username")
    parser.add_argument("--create", action="store_true", help="Create an offer")
    parser.add_argument("--join", action="store_true", help="Join via an offer string")
    parser.add_argument("--answer", action="store_true", help="Receive an answer string")
    
    args = parser.parse_args()
    
    node = MeshNode(args.username)
    
    def on_message(sender, text):
        # Overwrite the prompt line, print message, and wait for next input
        sys.stdout.write("\r\033[K")
        console.print(f"[bold cyan]{sender}:[/bold cyan] {text}")
        
    node.on_message(on_message)
    
    try:
        if args.create:
            console.print("[yellow]Creating offer...[/yellow]")
            offer = await node.create_offer("peer1")
            console.print(f"[bold green]Offer string (send this to your friend):[/bold green]\n{offer}\n")
            
            console.print("[yellow]Waiting for answer... (Paste the answer string below)[/yellow]")
            answer_str = input("> ")
            await node.handle_answer("peer1", answer_str.strip())
            console.print("[bold green]Connected![/bold green] Start typing to chat. Type '/quit' to exit.")
            await interactive_chat(node)
            
        elif args.join:
            console.print("[yellow]Paste the offer string from your friend:[/yellow]")
            offer_str = input("> ")
            
            console.print("[yellow]Generating answer...[/yellow]")
            answer = await node.handle_offer("peer1", offer_str.strip())
            
            console.print(f"[bold green]Answer string (send this back to your friend):[/bold green]\n{answer}\n")
            console.print("[bold green]Connected![/bold green] Start typing to chat. Type '/quit' to exit.")
            await interactive_chat(node)
        else:
            console.print("[bold red]Please specify --create or --join[/bold red]")
            
    finally:
        await node.close()

def main():
    try:
        asyncio.run(main_async())
    except KeyboardInterrupt:
        pass
        
if __name__ == "__main__":
    main()
