# ## A, B, C qiymatlarini almashtirish

# ### 📝 Shart

# A, B va C sonlari berilgan.

# A → B, B → C, C → A ko‘rinishida almashtiring.

# ### 📥 Input

# ```
# A = 3
# B = 4
# C = 5
# ```

# ### 📤 Output

# ```
# A = 5
# B = 3
# C = 4
# ```


a = input()
b = input()
c = input()

temp = a
a = b 
b = c 
c = temp
print(f"A = {a}\nB = {b}\nC = {c}")