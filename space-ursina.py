from ursina import *
import numpy as np

def update():
    dt_total = min(time.dt, 0.05)
    substeps = 200
    dt = dt_total / substeps

    for _ in range(substeps):
        gravidade(mercury, dt)
        gravidade(venus, dt)
        gravidade(earth, dt)
        gravidade(mars, dt)
        gravidade(jupiter, dt)
        gravidade(saturn, dt)
        gravidade(uranus, dt)
        gravidade(neptune, dt)
        gravidade(pluto, dt)
        gravidade_lua(moon, earth, dt, moon_massa_mae)
G = 1
sun_mass = 100

def gravidade(planet, dt):
    dx = sun.x - planet.x
    dz = sun.z - planet.z
    r = np.sqrt(dx**2 + dz**2)

    ax = G * sun_mass * dx / r**3
    az = G * sun_mass * dz / r**3

    planet.vx += ax * dt
    planet.vz += az * dt

    planet.x += planet.vx * dt
    planet.z += planet.vz * dt

def gravidade_lua(luna, planeta_mae, dt, moon_massa_mae):
    dx = planeta_mae.x - luna.x
    dz = planeta_mae.z - luna.z
    r = np.sqrt(dx**2 + dz**2 + 0.01)

    ax = G * moon_massa_mae * dx / r**3
    az = G * moon_massa_mae * dz / r**3

    luna.vx += ax * dt
    luna.vz += az * dt

    luna.x += luna.vx * dt
    luna.z += luna.vz * dt

def make_ring(inner_radius, outer_radius, segments=64):
    verts = []
    tris = []
    uvs = []
    for i in range(segments):
        a0 = 2*np.pi*i/segments
        a1 = 2*np.pi*(i+1)/segments

        verts.append((np.cos(a0)*inner_radius, 0, np.sin(a0)*inner_radius))
        verts.append((np.cos(a0)*outer_radius, 0, np.sin(a0)*outer_radius))
        verts.append((np.cos(a1)*outer_radius, 0, np.sin(a1)*outer_radius))
        verts.append((np.cos(a1)*inner_radius, 0, np.sin(a1)*inner_radius))

        v0 = i/segments
        v1 = (i+1)/segments
        uvs.append((0, v0))  
        uvs.append((1, v0))   
        uvs.append((1, v1))
        uvs.append((0, v1))

        base = i*4
        tris += [base, base+1, base+2, base, base+2, base+3]

    return Mesh(vertices=verts, triangles=tris, uvs=uvs, mode='triangle')

app = Ursina()
EditorCamera()
Sky(texture='2k_stars_milky_way.jpg')

sun = Entity(model='sphere', texture='2k_sun.jpg', scale=1.5)
sun_light = PointLight(parent=sun, y=0, shadows=True)
sun_glow = Entity(parent=sun, model="sphere", unlit=True, alpha=.25, scale=1.05, color=color.yellow, double_sided=True)
mercury = Entity(model="sphere", texture='2k_mercury.jpg', scale=.2, x=1.4)
venus = Entity(model="sphere", texture='2k_venus_surface.jpg', scale=.3, rotation=177.4)
earth =  Entity(model="sphere", texture='2k_earth_daymap.jpg', scale=.4, rotation=23.4)
moon = Entity(model="sphere", texture='2k_moon.jpg', scale=.09, rotation=6.7)
mars =  Entity(model="sphere", texture='2k_mars.jpg', scale=.3, rotation=25.2)
jupiter = Entity(model="sphere", texture='2k_jupiter.jpg', scale=.6, rotation=3.1)
saturn = Entity(model="sphere", texture='2k_saturn.jpg', scale=.5, rotation=27)
saturn_ring = Entity(parent=saturn, model=make_ring(0.7, 1.1), texture='2k_saturn_ring_alpha.png', double_sided=True, unlit=True, rotation=27)
uranus =  Entity(model="sphere", texture='2k_uranus.jpg', scale=.5, rotation=98)
uranus_glow = Entity(parent=uranus, model='sphere', color=color.white, unlit=True, alpha=.25, scale=.7, double_sided=True)
uranus_ring = Entity(parent=uranus, model=make_ring(0.8, 1), color=color.white, double_sided=True, unlit=True, rotation=97)
neptune = Entity(model="sphere", texture='2k_neptune.jpg', scale=.5, rotation=28.3)
pluto = Entity(model="sphere", texture='2k_pluto.jpg', scale=.2, rotation=122.5)

t=-np.pi

def orbita_inicial(planeta, raio, sentido=1):
    planeta.x = raio
    planeta.z = 0
    v = np.sqrt(G * sun_mass / raio)
    planeta.vx = 0
    planeta.vz = v * sentido

orbita_inicial(mercury, 1.4)
orbita_inicial(venus, 2.2, sentido=-1)
orbita_inicial(earth, 3.5)
orbita_inicial(mars, 4.5)
orbita_inicial(jupiter, 9)
orbita_inicial(saturn, 15)
orbita_inicial(uranus, 25, sentido=-1)
orbita_inicial(neptune, 38)
orbita_inicial(pluto, 55)

moon_radius = .7
moon_massa_mae = 55

moon.x = earth.x + moon_radius
moon.z = earth.z
moon.vx = earth.vx
moon.vz = earth.vz + np.sqrt(G * moon_massa_mae / moon_radius)
app.run()