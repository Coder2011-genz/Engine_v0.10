import glm

SCALE = 10 ** 5
GRAVITY = glm.vec3(0, -9.81 / SCALE, 0)


class Rigidbody:
    def __init__(self, obj, mass=1.0, drag=0.1, use_gravity=True, stop_on_ground=False):
        self.object = obj
        self.mass = max(mass, 0.0001)
        self.inv_mass = 1.0 / self.mass
        self.drag = glm.clamp(drag, 0.0, 1.0)

        self.position = glm.vec3(obj.position)
        self.velocity = glm.vec3(0)
        self.acceleration = glm.vec3(0)
        self.force_accumulator = glm.vec3(0)

        self.use_gravity = use_gravity
        self.stop_on_ground = stop_on_ground
        self.grounded = False

    def apply_force(self, force: glm.vec3):
        self.force_accumulator += force

    def add_impulse(self, impulse: glm.vec3):
        self.velocity += impulse * self.inv_mass

    def update(self, dt: float):
        if dt <= 0.0:
            return

        if self.use_gravity:
            self.apply_force(GRAVITY * self.mass)

        self.acceleration = self.force_accumulator * self.inv_mass

        self.velocity += self.acceleration * dt

        self.velocity *= 1.0 - self.drag

        self.position += self.velocity * dt

        self.object.position = glm.vec3(self.position)

        self.force_accumulator = glm.vec3(0.0)
