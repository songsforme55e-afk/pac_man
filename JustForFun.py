import arcade
from pyglet import window
Window = arcade.Window(800, 600, "Arcade")
arcade.start_render()
arcade.draw_circle_filled(130, 300, 100, arcade.color.RED)
arcade.draw_ellipse_filled(679, 300, 200, 100, arcade.color.AERO_BLUE)
arcade.draw_text("Shahar", 250, 500, arcade.color.GREEN, 100)
arcade.finish_render()
arcade.run()