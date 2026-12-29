import math

# 初始化变量
pos_l = [0] * 10       # 左位置
pos_r = [0] * 10       # 右位置
D = [0] * 10           # 直径差值
Sqar = [0] * 5         # 直径平方差
R = [0] * 5            # 曲率半径
wavelength = 589.3e-6  # 波长 λ = 589.3nm 转换为 mm

# 输入数据
for i in range(10):
    pos_l[i] = float(input("请输入第%d级的左位置(mm)：" % (20 - i)))
    pos_r[i] = float(input("请输入第%d级的右位置(mm)：" % (20 - i)))
    D[i] = pos_r[i] - pos_l[i]   # 计算直径

# 计算直径平方差和曲率半径
for i in range(5):
    m = 20 - i       # 第m级数
    n = 15 - i       # 第n级数
    Sqar[i] = D[i]**2 - D[i+5]**2   # 直径平方差
    R[i] = Sqar[i] / (4 * (m - n) * wavelength)  # 曲率半径

# 输出直径平方差和曲率半径
print("\n直径平方差为：")
for i in range(5):
    print("第%d组: %.5f mm²" % (i + 1, Sqar[i]))

print("\n透镜曲率半径为：")
for i in range(5):
    print("第%d组: %.5f mm" % (i + 1, R[i]))

# 计算平均曲率半径
R_avg = sum(R) / 5
print("\n平均曲率半径为：%.5f mm" % R_avg)

# 计算A类不确定度
U_A = math.sqrt(sum((Ri - R_avg)**2 for Ri in R) / (5 * 4))  # 5个数据，n-1=4
print("A类不确定度 U_A: %.5f mm" % U_A)

# 计算B类不确定度 (ΔD = 0.005 mm)
Delta_D = 0.005
U_B = math.sqrt(sum(4 * (D[i] + D[i+5]) * Delta_D / (4 * (20 - i - 15 + i) * wavelength) for i in range(5)) / 5)
print("B类不确定度 U_B: %.5f mm" % U_B)

# 合成不确定度
U_R = math.sqrt(U_A**2 + U_B**2)
print("合成不确定度 U_R: %.5f mm" % U_R)

# 相对不确定度
E_R = (U_R / R_avg) * 100
print("相对不确定度 E_R: %.2f%%" % E_R)

# 最终结果
print("\n最终曲率半径结果为：")
print("R = %.5f ± %.5f mm" % (R_avg, U_R))