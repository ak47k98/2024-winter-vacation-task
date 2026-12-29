import numpy as np
import math
pi = math.pi

M_1 = float(input("请输入塑料圆柱体质量M1："))
M_2 = float(input("请输入金属细杆质量M2："))
M_3 = float(input("请输入砝码1质量："))
M_4 = float(input("请输入砝码2质量："))

D_1 = float(input("请输入塑料圆柱体尺寸D1："))
L_2 = float(input("请输入金属细杆尺寸L2："))

T_0 = float(input("请输入T0："))
T_1 = float(input("请输入T1："))
T_2 = float(input("请输入T2："))
I_jj = 0.232e-4

I1 =  M_1*D_1**2 / 8        #I1'(理论值)
I2 = M_2*L_2**2 / 12        #I2'(理论值)

k = 4*pi**2*(I1 / (T_1**2 - T_0**2))

I_0 = (k*T_0**2) / (4*pi**2)

I_1 = (k * T_1**2) / (4*pi**2) - I_0    #I1(实际值)
I_2 = (k * T_2**2) / (4*pi**2) - I_jj   #I2（实际值）

delta_1 = abs(I_1 - I1) / I1        #1的误差
delta_2 = abs(I_2 - I2) / I2        #2的误差

print("I0=",I_0)
print("I1'=",I1)
print("I2'=",I2)
print("I1=",I_1)
print("I2=",I_2)

print("M1的百分比误差:",delta_1*100,"%")
print("M2的百分比误差:",delta_2*100,"%")



#处理表二
I_c = 0.405e-4
#M = M_2 + M_3 + M_4
M = 0.24

T_5 = float(input("请输入5cm周期T："))
T_10 = float(input("请输入10cm周期T："))
T_15 = float(input("请输入15cm周期T："))
T_20 = float(input("请输入20cm周期T："))
T_25 = float(input("请输入25cm周期T："))

#各组实验值
I_5 = 0.5 * ((k * T_5**2)/(4 * pi**2) - I_2 - I_jj)
I_10 = 0.5 * ((k * T_10**2)/(4 * pi**2) - I_2 - I_jj)
I_15 = 0.5 * ((k * T_15**2)/(4 * pi**2) - I_2 - I_jj)
I_20 = 0.5 * ((k * T_20**2)/(4 * pi**2) - I_2 - I_jj)
I_25 = 0.5 * ((k * T_25**2)/(4 * pi**2) - I_2 - I_jj)

#各组理论值
I5 = I_c + M * 5e-2**2 
I10 = I_c + M * 10e-2**2 
I15 = I_c + M * 15e-2**2
I20 = I_c + M * 20e-2**2
I25 = I_c + M * 25e-2**2

E5 = abs(I_5-I5)/I5
E10 = abs(I_10-I10)/I10
E15 = abs(I_15-I15)/I15
E20 = abs(I_20-I20)/I20
E25 = abs(I_25-I25)/I25

print("输出各组实验值：")
print(I_5,I_10,I_15,I_20,I_25)
print("输出各组理论值：")
print(I5,I10,I15,I20,I25)
print("输出各组误差：")
print(E5,E10,E15,E20,E25)