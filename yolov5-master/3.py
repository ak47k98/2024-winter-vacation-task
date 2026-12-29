import math

p0 = []
p1 = []
p2 = []
y = []

p0 = 1.0272e5
y0 = 1.402
n = 5

for i in range(5):
    print("请输入第%d轮数据：" %(i+1))
    p1_i = float(input("请输入P1:"))
    p2_i = float(input("请输入P2:"))

    p1.append(p0+(p1_i/2000)*1e5)
    p2.append(p0+(p2_i/2000)*1e5)

    y_i = math.log(p1[i]/p0, 10) / math.log(p1[i]/p2[i], 10)
    y.append(y_i)


y_aver = sum(y) / n

y_sum = sum((yi - y_aver) ** 2 for yi in y)

U_y = math.sqrt(y_sum/(n*(n-1)))

E_y = U_y / y_aver
E_a = abs((y_aver - y0) / y0)

print("p1为：")
for p1i in p1:{
    print(p1i)
}


print("p2为：")
for p2i in p2:{
    print(p2i)
}


print("y为：")
for yi in y:
    print(yi," ")

print("y_averge值为：",y_aver)

print("U_y值为：",U_y)

print("E_y值为：",E_y)
print("E_a值为：",E_a)