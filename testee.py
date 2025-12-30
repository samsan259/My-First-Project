import numpy as np
import matplotlib.pyplot as plt

# 데이터 생성
z = np.linspace(0, 10, 100)
t = 0  # 시간 고정
k = 2 * np.pi / 5  # 파수
E_0 = 1  # 진폭

# 전기장 공식: E = E0 * cos(wt - kz)
Ex = E_0 * np.cos(-k * z)

# 그래프 그리기
plt.figure(figsize=(10, 4))
plt.plot(z, Ex, label='Electric Field (Ex)', color='blue', linewidth=2)
plt.title("Uniform Plane Wave Propagation (t=0)")
plt.xlabel("Propagation distance (z)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.legend()
plt.show()
