#Данo рядок. Видаліть з цього рядка всі символи @.

n = input("Введіть рядок: ")
result=""
for a in n:
    if a !="@":
        result+=a

#result = n.replace("@", "")
print(f"Результат: {result}")
