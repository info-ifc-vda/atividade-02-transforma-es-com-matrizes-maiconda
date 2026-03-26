import glfw
from OpenGL.GL import *
import math

# Vértices do triângulo
vertices = [
    [-0.15, -0.15, 1],
    [ 0.15, -0.15, 1],
    [ 0.00,  0.15, 1],
]


# multiplicação matriz 3×3
def mat_vec(M, v):
    result = []
    for row in M:
        val = sum(row[j] * v[j] for j in range(3))
        result.append(val)
    return result

def aplicar_transformacao(verts, M):
    return [mat_vec(M, v) for v in verts]

# matrizes de transformação

def matriz_escala(sx, sy):
    return [
        [sx,  0,  0],
        [ 0, sy,  0],
        [ 0,  0,  1],
    ]

def matriz_rotacao(angulo_graus):
    a = math.radians(angulo_graus)
    c, s = math.cos(a), math.sin(a)
    return [
        [ c, -s,  0],
        [ s,  c,  0],
        [ 0,  0,  1],
    ]

def matriz_translacao(tx, ty):
    return [
        [1, 0, tx],
        [0, 1, ty],
        [0, 0,  1],
    ]


def init():
    glClearColor(0.1, 0.1, 0.1, 1)


def render_triangulo(verts, cor):
    glColor3f(*cor)
    glBegin(GL_TRIANGLES)
    for v in verts:
        glVertex2f(v[0], v[1])
    glEnd()

    # contorno
    glColor3f(1, 1, 1)
    glBegin(GL_LINE_LOOP)
    for v in verts:
        glVertex2f(v[0], v[1])
    glEnd()


def main():
    glfw.init()
    window = glfw.create_window(900, 700, "Matrizes de Transformação 2D", None, None)
    glfw.make_context_current(window)
    init()

    T_orig = aplicar_transformacao(vertices, matriz_translacao(-0.6, 0.55))

    # escala - superior direito
    M_escala = matriz_escala(1.8, 1.8)
    T_escala = aplicar_transformacao(vertices, M_escala)
    T_escala = aplicar_transformacao(T_escala, matriz_translacao(0.55, 0.55))

    # rotacao - inferior esquerdo
    M_rot = matriz_rotacao(45)
    T_rot = aplicar_transformacao(vertices, M_rot)
    T_rot = aplicar_transformacao(T_rot, matriz_translacao(-0.6, -0.35))


    while not glfw.window_should_close(window):
        glfw.poll_events()
        glClear(GL_COLOR_BUFFER_BIT)

        # Original
        render_triangulo(T_orig, (0.85, 0.85, 0.85))

        # Escala
        render_triangulo(T_escala, (1.0, 0.85, 0.15))

        # Rotação
        render_triangulo(T_rot, (0.2, 0.85, 0.4))

        glfw.swap_buffers(window)

    glfw.terminate()


if __name__ == "__main__":
    main()