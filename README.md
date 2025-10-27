# Домашнее задание к лекции 1. «Import. Module. Package»

1. Разработана **структура** программы «Бухгалтерия»:
- main.py;  
- application/salary.py;  
- application/db/people.py.

Main.py — основной модуль для запуска программы.  
В модуле salary.py функция calculate_salary.  
В модуле people.py функция get_employees.  

2. Функции импортированы в модуль main.py и вызваны в конструкции.
```
if __name__ == '__main__':
```
**В сами функции добавлен простой вывод**. 

3. Познакомился с модулем [datetime](https://pythonworld.ru/moduli/modul-datetime.html). 
При вызове функций модуля main.py выводится текущая дата.

4. На [pypi](https://pypi.org/) найден пакет Flask и в файле requirements.txt указана его актуальная версия. 
 
