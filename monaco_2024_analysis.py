import os
import tif1
import matplotlib.pyplot as plt
os.makedirs("figures", exist_ok=True)
session = tif1.get_session(2024, "Monaco Grand Prix", "Qualifying")
ver_tel = session.get_driver("VER").get_fastest_lap_tel()
lec_tel = session.get_driver("LEC").get_fastest_lap_tel()
print(ver_tel.columns.tolist())
print(ver_tel[["Distance", "Speed", "Throttle"]].head())
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(ver_tel["Distance"], ver_tel["Speed"], label="VER")
ax.plot(lec_tel["Distance"], lec_tel["Speed"], label="LEC")
ax.set_xlabel("Distance (m)")
ax.set_ylabel("Speed (km/h)")
ax.set_title("Monaco 2024 qualifying: fastest laps")
ax.legend()
plt.savefig("figures/monaco_speed.png", dpi=150)
plt.show()