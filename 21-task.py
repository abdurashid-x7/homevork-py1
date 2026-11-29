# ## Parallelepiped yuzasi

# ### 📝 Shart

# a, b, c tomonlari berilgan.

# Yuzasini toping.

# ### 📌 Formula

# S=2(ab+bc+ac)

a = int(input("1-tomonni kiriting "))
b = int(input("2-tomonni kiriting "))
c = int(input("3-tomonni kiriting "))

s = 2 *(a * b + b * c + a * c)

print(f"Yuzasi = {s}")