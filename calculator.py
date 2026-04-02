def calculate_discount(price, discount):
    # Проверка на отрицательные значения и логический предел скидки
    if price < 0 or discount < 0 or discount > 100:
        raise ValueError("Ошибка: Цена и скидка должны быть >= 0, а скидка <= 100%")
    
    # Вычисление итоговой цены
    final_price = price * (1 - discount / 100)
    return round(final_price, 2)

# Примеры использования:
try:
    print(f"Итоговая цена: {calculate_discount(1000, 15)}")  # 850.0
    print(f"Итоговая цена: {calculate_discount(500, 101)}") # Вызовет ошибку
except ValueError as e:
    print(e)