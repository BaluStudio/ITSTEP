try:
    a=float(input("Уведіть число:"))
    r=round(a)
    print(f'Ось ваше число, але округлене: {r}')
except (ValueError) as error:
    print(f'Округлюються лиш цифри, ну ніяк не букви чи символи! Ви зробили жахливу помилку: {error}.')