import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyArrowPatch

def animate_projectile_with_velocity(mass, contactTime, force, angle_deg):
    g = 9.8
    velocity = force * contactTime / mass

    rad = math.radians(angle_deg)
    vx = velocity * math.cos(rad)
    vy = velocity * math.sin(rad)

    # Flight time and frames
    total_time = 2 * vy / g
    num_frames = 500
    t = np.linspace(0, total_time, num_frames)

    # Positions
    x = vx * t
    y = vy * t - 0.5 * g * t**2

    # Velocities
    vy_t = vy - g * t
    vx_t = np.full_like(t, vx)

    # Figure setup
    fig, ax = plt.subplots()
    ax.set_xlim(0, max(x)*1.1)
    ax.set_ylim(0, max(y)*1.2)
    ax.set_xlabel("Distance (m)")
    ax.set_ylabel("Height (m)")
    ax.set_title("2D Projectile Motion with Velocity Vector")
    ax.grid(True)

    # Objects to animate
    point, = ax.plot([], [], 'ro', markersize=8)
    trail, = ax.plot([], [], 'b-', linewidth=1)
    time_text = ax.text(0.05, 0.95, '', transform=ax.transAxes, fontsize=12,
                        verticalalignment='top', bbox=dict(facecolor='white', alpha=0.5))

    # Create arrow once
    scale = 0.1
    velocity_arrow = FancyArrowPatch((0,0),(0,0), color='green', arrowstyle='-|>', mutation_scale=15)
    ax.add_patch(velocity_arrow)

    # Initialization
    def init():
        point.set_data([], [])
        trail.set_data([], [])
        time_text.set_text('')
        velocity_arrow.set_positions((0,0),(0,0))
        return point, trail, velocity_arrow, time_text

    # Update
    def update(frame):
        point.set_data([x[frame]], [y[frame]])
        trail.set_data(x[:frame+1], y[:frame+1])
        time_text.set_text(f"Time: {t[frame]:.2f} s")

        # Update arrow position and direction
        start = (x[frame], y[frame])
        end = (x[frame] + vx_t[frame]*scale, y[frame] + vy_t[frame]*scale)
        velocity_arrow.set_positions(start, end)

        return point, trail, velocity_arrow, time_text

    interval_ms = (total_time / num_frames) * 1000
    ani = FuncAnimation(fig, update, frames=num_frames, init_func=init, blit=True, interval=interval_ms)
    plt.show()

# Example usage
animate_projectile_with_velocity(1, 0.1, 100, 45)