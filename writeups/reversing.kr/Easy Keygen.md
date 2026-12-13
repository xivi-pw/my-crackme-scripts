# Ключ найден и проверен запуском самой программы: для серийника 5B134977135E7D13 имя — K3yg3nm3

# 1. Что это за файл ?

- Нативный PE32, x86 (не .NET), статический CRT, imagebase 0x400000.
- SHA-256: 55a7a873a069da50f98c966dcf2ba1c8b46e65a17e7913c2d6b8ab25e1402853.
- Строки в .rdata: "Input Name: ", "Input Serial: ", "%s%02X", "Correct!", "Wrong".
- Логика — в main по адресу 0x401000; сравнение — strcmp по 0x4010e2–0x401113.

# 2. Псевдокод (реконструкция)

char key[3] = { 0x10, 0x20, 0x30 };      // 0x401038..0x401042
char name[100];
char serial[200] = "";

printf("Input Name: ");
scanf("%s", name);                        // 0x40105e

int k = 0;
for (int i = 0; i < strlen(name); i++) {  // 0x401077..0x4010b4
    int c = name[i] ^ key[k];             // movsx + xor
    sprintf(serial, "%s%02X", serial, c); // 0x40108a: hex-дописывание
    k = (k + 1) % 3;                      // 0x401077: k==3 -> 0
}

printf("Input Serial: ");
scanf("%s", name);                        // ввод пользователя, буфер переиспользован
if (strcmp(name, serial) == 0) printf("Correct!");
else                           printf("Wrong");

# 3. Логика генерации ключа

- Секрет — повторяющийся 3-байтовый XOR-ключ 10 20 30 (циклически i % 3).
- Серийник = для каждого символа имени: serial_byte = name[i] XOR key[i % 3], вывод в верхний hex %02X без разделителей.
- Сравнение — обычное строковое, регистрозависимое.
Обратное преобразование (серийник → имя) даёт:
5B^10=4B K   13^20=33 3   49^30=79 y   77^10=67 g
13^20=33 3   5E^30=6E n   7D^10=6D m   13^20=33 3   ->  K3yg3nm3

# 4. Кейген

Создан файл D:\nvm\keygen.py — генерирует серийник по имени и наоборот:
python D:\nvm\keygen.py                # -> Name K3yg3nm3 для 5B134977135E7D13
python D:\nvm\keygen.py encode <name>  # name -> serial
python D:\nvm\keygen.py decode <hex>   # serial -> name
