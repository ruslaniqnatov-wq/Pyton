

import random

playlist = [
    "Styles of Beyond - Nine Thou",
    "Disturbed - Decadence",
    "Static-X - Skinnyman",
    "Celldweller - One Good Reason",
    "Avenged Sevenfold - Blinded in Chains",
    "Bullet for My Valentine - Hand of Blood",
    "The Prodigy - You'll Be Under My Wheels",
    "The Perceptionists - Let's Move",
    "Mastodon - Blood and Thunder",
    "Lupe Fiasco - Tilted"
]

random.shuffle(playlist)

print("Порядок сегодня:", playlist)

while len(playlist) > 0:
    song = playlist.pop(0)
    print("Играет:", song, "| осталось песен:", len(playlist))

print("Плейлист закончился")
