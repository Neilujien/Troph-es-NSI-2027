import pyglet

image = pyglet.image.load("assets/nerd.png")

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

@fenetre.event
def on_draw():
    fenetre.clear()
    sprite.draw()
        
pyglet.app.run()