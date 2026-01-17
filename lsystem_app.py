import tkinter as tk
import turtle
def generate_lsystem(axiom, rules, iterations):
    current = axiom

    for _ in range(iterations):
        next_string = ""

        for symbol in current:
            if symbol in rules:
                next_string += rules[symbol]
            else:
                next_string += symbol

        current = next_string

    return current
def draw_lsystem(t, instructions, angle, step):
    stack = []
    depth = 0

    for command in instructions:
        if command == "F":
            t.forward(step)

        elif command == "+":
            t.right(angle)

        elif command == "-":
            t.left(angle)

        elif command == "[":
            position = t.position()
            heading = t.heading()
            stack.append((position, heading, depth))
            depth += 1

            # Gradient color (darker to lighter)
            green = max(0, 255 - depth * 15)
            t.pencolor(0, green, 0)

        elif command == "]":
            position, heading, depth = stack.pop()
            t.penup()
            t.goto(position)
            t.setheading(heading)
            t.pendown()

            green = max(0, 255 - depth * 15)
            t.pencolor(0, green, 0)


root = tk.Tk()
root.title("L-System Fractal Architect")
root.geometry("1000x600")
canvas = tk.Canvas(root, width=700, height=600)
canvas.pack(side=tk.LEFT)

screen = turtle.TurtleScreen(canvas)
screen.tracer(0, 0)

screen.bgcolor("white")

t = turtle.RawTurtle(screen)
t.speed(0)
t.hideturtle()
screen.colormode(255)
t.pencolor(0, 150, 0)

controls = tk.Frame(root)
controls.pack(side=tk.RIGHT, padx=10)

tk.Label(controls, text="Axiom").pack()
axiom_entry = tk.Entry(controls)
axiom_entry.pack()

tk.Label(controls, text="Rules (F=F+F-F)").pack()
rules_entry = tk.Entry(controls)
rules_entry.pack()

tk.Label(controls, text="Angle").pack()
angle_entry = tk.Entry(controls)
angle_entry.pack()

tk.Label(controls, text="Iterations").pack()
iter_entry = tk.Entry(controls)
iter_entry.pack()
def generate():
    t.clear()
    t.penup()
    t.goto(0, -250)
    t.setheading(90)
    t.pendown()

    axiom = axiom_entry.get()
    angle = float(angle_entry.get())
    iterations = int(iter_entry.get())

    rules_input = rules_entry.get()
    rules = {}

    for rule in rules_input.split(","):
        key, value = rule.split("=")
        rules[key.strip()] = value.strip()

    result = generate_lsystem(axiom, rules, iterations)

    turtle.tracer(0, 0)
    draw_lsystem(t, result, angle, step=5)
    turtle.update()
tk.Button(controls, text="Generate", command=generate).pack(pady=10)
screen.update()

root.mainloop()

