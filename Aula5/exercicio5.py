pesoKg = float(input("Digite o peso em kg: "))
engordar15Percent = pesoKg * 0.15
emagrece20Percent = pesoKg * 0.20

print(f"Se engordar 15% do peso, o novo peso será: {pesoKg + engordar15Percent:.2f} kg")
print(f"Se emagrecer 20% do peso, o novo peso será: {pesoKg - emagrece20Percent:.2f} kg")
