import pyglet

image = pyglet.image.load("assets/nerd.png")
pyglet.font.add_file("fonts/PressStart2P-Regular.ttf")

fenetre = pyglet.window.Window(
    width=1000,
    height=700,
    caption="Pharmacie Tycoon"
)

sprite = pyglet.sprite.Sprite(image, x=400, y=250)

@fenetre.event
def on_key_press(symbol, modifiers):

    if symbol == pyglet.window.key.RIGHT:
        sprite.x += 100

    elif symbol == pyglet.window.key.LEFT:
        sprite.x -= 100

    elif symbol == pyglet.window.key.UP:
        sprite.y += 100

    elif symbol == pyglet.window.key.DOWN:
        sprite.y -= 100

    elif symbol == pyglet.window.key.ESCAPE:
        pyglet.app.exit()

texte = pyglet.text.Label(
    "PHARMACIE TYCOON",
    font_name="Press Start 2P",
    font_size=16,
    x=500,
    y=600,
    anchor_x="center"
)

@fenetre.event
def on_draw():
    fenetre.clear()
    sprite.draw()
    texte.draw()
        
pyglet.app.run()