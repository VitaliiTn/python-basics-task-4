# Підказки для студентів - Loops (Цикли)

## 🎯 Загальні поради

### 1. Вибір типу циклу
- **`for`**: Коли знаєте кількість ітерацій або працюєте з колекціями
- **`while`**: Коли умова ітерації залежить від результату обчислень

### 2. Уникнення нескінченних циклів
⚠️ **ВАЖЛИВО**: В циклі `while` завжди змінюйте умову всередині циклу!

## 💡 Детальні підказки для кожної функції

### 1. `sum_of_numbers` - Сума чисел
**Концепція**: Базовий цикл `for` для обходу списку

```python
def sum_of_numbers(numbers):
    total = 0  # Ініціалізуємо суму
    for num in numbers:  # Проходимо по кожному числу
        total += num  # Додаємо число до суми
    return total
```

**Поетапна реалізація:**
1. Створіть змінну `total = 0`
2. Використайте `for num in numbers:`
3. В циклі: `total += num`
4. Поверніть `total`

---

### 2. `factorial` - Факторіал через while
**Концепція**: Цикл `while` з лічильником

```python
def factorial(n):
    if n < 0:  # Обробка від'ємних чисел
        return 1
    
    result = 1  # Факторіал починається з 1
    i = 1      # Лічильник
    
    while i <= n:  # Поки лічільник не досягне n
        result *= i  # Множимо result на поточний i
        i += 1      # ВАЖЛИВО: збільшуємо лічильник!
    
    return result
```

**Поетапна реалізація:**
1. Обробіть граничний випадок: `if n < 0: return 1`
2. Ініціалізуйте: `result = 1`, `i = 1`
3. Цикл: `while i <= n:`
4. В циклі: `result *= i` та `i += 1`

---

### 3. `find_first_negative` - Пошук з enumerate
**Концепція**: Використання `enumerate()` для отримання індексу

```python
def find_first_negative(numbers):
    for index, num in enumerate(numbers):  # Отримуємо індекс і значення
        if num < 0:  # Якщо знайшли від'ємне число
            return index  # Повертаємо індекс (автоматичний вихід)
    return -1  # Якщо не знайшли, повертаємо -1
```

**Ключові моменти:**
- `enumerate(numbers)` дає пари `(індекс, значення)`
- `return` автоматично виходить з функції
- Якщо цикл закінчився без `return`, повертаємо `-1`

## 🔧 Корисні функції Python

### `enumerate()` - Індекс + значення
```python
numbers = [10, 20, 30]
for index, value in enumerate(numbers):
    print(f"Index {index}: {value}")
# Виведe: Index 0: 10, Index 1: 20, Index 2: 30
```

### Операції з числами
```python
# Цілочисельне ділення
123 // 10  # 12 (відкидує останню цифру)

# Абсолютне значення  
abs(-5)    # 5

# Перевірка від'ємного числа
if num < 0:
    # обробка від'ємного числа
```

## 🧪 Тестування коду

### Локальне тестування функцій:
```bash
python -c "from main import sum_of_numbers; print(sum_of_numbers([1,2,3]))"
python -c "from main import factorial; print(factorial(5))"
python -c "from main import find_first_negative; print(find_first_negative([1, -2, 3]))"
```

### Запуск конкретних тестів:
```bash
python -m pytest test_main.py::test_sum_of_numbers -v
python -m pytest test_main.py::test_factorial -v
python -m pytest test_main.py::test_find_first_negative -v
```

### Запуск всіх тестів:
```bash
python -m pytest test_main.py -v
```

## ❌ Типові помилки та як їх уникнути

### 1. Нескінченний цикл while
```python
# ❌ ПОГАНО - нескінченний цикл
i = 0
while i < 10:
    print(i)
    # Забули збільшити i!

# ✅ ДОБРЕ
i = 0
while i < 10:
    print(i)
    i += 1  # Не забуваємо змінювати умову!
```

### 2. Неправильне використання range()
```python
# ❌ ПОГАНО - range(10) дає 0-9, не включає 10
for i in range(10):  # 0, 1, 2, ..., 9

# ✅ ДОБРЕ - для чисел 1-10
for i in range(1, 11):  # 1, 2, 3, ..., 10
```

### 3. Плутанина з індексами
```python
# Пам'ятайте: індекси в Python починаються з 0!
numbers = [10, 20, 30]  # індекси: 0, 1, 2
first = numbers[0]  # 10
last = numbers[len(numbers)-1]  # 30
```

### 4. Неправильне форматування рядків
```python
# ❌ ПОГАНО
result = str(n) + " x " + str(i) + " = " + str(product)

# ✅ ДОБРЕ
result = f"{n} x {i} = {product}"
```

## 🏆 Поради для успішного виконання

1. **Починайте з простого**: Реалізуйте спочатку `sum_of_numbers`
2. **Потім факторіал**: `factorial` навчить вас циклу `while`
3. **Завершіть пошуком**: `find_first_negative` покаже роботу з `enumerate()`
4. **Тестуйте часто**: Після кожної функції запускайте тести
5. **Читайте помилки**: pytest показує детальні повідомлення про помилки
6. **Використовуйте print()**: Для відлагодження додавайте `print()` в код
7. **Перевіряйте граничні випадки**: Порожні списки, нульові значення

## 🔍 Відлагодження (Debugging)

### Додайте print() для перевірки:
```python
def sum_of_numbers(numbers):
    total = 0
    print(f"Input: {numbers}")  # Перевіряємо вхідні дані
    
    for num in numbers:
        print(f"Adding {num}, total now: {total}")  # Слідкуємо за процесом
        total += num
    
    print(f"Final result: {total}")  # Перевіряємо результат
    return total
```

---

**Успішного програмування! Пам'ятайте: практика - ключ до розуміння циклів! 🚀**