def start(app, obj): ...


velocity = 0.1


def update(app, obj):
    global velocity
    obj.position.x += velocity
