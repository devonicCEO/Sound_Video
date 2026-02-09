import sys
from rich.console import Console
from time import sleep

console = Console()

def devonic():
    lines = [
        ("Bir işi bilen yapar", "green", 0.3),
        ("Az bilen akıl verir", "green", 0.3),
        ("Bilmeyen eleştirir", "green", 0.5),
        ("Yapamayanda çamur atar", "green", 0.5),
        ("Bence siz siz olun kimseye kulak vermeyin", "green", 0.5),
        ("Doğru bildiğiniz yoldan şaşmayın", "green", 0.6),
        ("Bu sizi başarıya götürecekdir", "blue", 0.3),
        ("İzledigin için teşekkürler❤️", "yellow", 0.1),
        ("", "green", 0.1),
    ]
    
    for text, style, delay in lines:
        for char in text:
            console.print(char, end="", style=style)
            sys.stdout.flush()
            sleep(0.05)
        console.print()
        sleep(delay)

if __name__ == "__main__":
    devonic()


