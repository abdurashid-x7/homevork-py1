# // ## Hisobni mehmonlarga bo‘lish

# // ### 📝 Shart

# // Umumiy narx va mehmonlar soni beriladi.

# // Har bir kishi qancha to‘lashi kerakligini chiqaring.

# // ### 📥 Input

# // ```
# // Umumiy narxi: 100
# // Mehmon soni: 10
# // ```

# // ### 📤 Output

# // ```
# // Har biri kishi 10 so'mdan t
# // ```


narx = int(input("Umumiy narxni kiriting "))
gost = int(input("Mehmonlar sonini kirting "))

print(f"{narx / gost}")