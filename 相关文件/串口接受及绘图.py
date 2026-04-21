import serial
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import time

ser = serial.Serial('COM7', 115200, timeout=1)

temps = []
times = []

fig, ax = plt.subplots()
line, = ax.plot([], [], label="Temp(℃)")
ax.set_ylim(0, 100)  # 设置温度范围
ax.set_xlim(0, 60)   # 显示最近60秒的数据
ax.set_xlabel("Time(s)")
ax.set_ylabel("Temp(℃)")
ax.legend()

start_time = time.time()

def update(frame):
    global temps, times
    line_raw = ser.readline().decode('utf-8').strip()

    if line_raw.startswith("Temp:") and line_raw.endswith("C"):
        try:
            # 从字符串中提取数值部分，去掉前缀"Temp:"和后缀"C"
            temp_str = line_raw[5:-1]  # 例如 "Temp:24.5C" -> "24.5"
            temp = float(temp_str)

            t = time.time() - start_time
            temps.append(temp)
            times.append(t)

            # 只保留最近60秒数据
            while times and times[-1] - times[0] > 60:
                times.pop(0)
                temps.pop(0)

            line.set_data(times, temps)
            ax.set_xlim(times[0], times[-1] + 1)
        except ValueError:
            pass
    return line,


ani = animation.FuncAnimation(fig, update, interval=200)
plt.tight_layout()
plt.show()
ser.close()
