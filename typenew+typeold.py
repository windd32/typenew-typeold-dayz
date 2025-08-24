import xml.etree.ElementTree as ET

# Загружаем файлы
tree_new = ET.parse('types.xml')
root_new = tree_new.getroot()

tree_old = ET.parse('typesold.xml')
root_old = tree_old.getroot()

# Создаем множество строк для быстрого сравнения
existing_types = {ET.tostring(child, encoding='unicode') for child in root_new}

# Добавляем только отсутствующие элементы из старого файла
for child in root_old:
    child_str = ET.tostring(child, encoding='unicode')
    if child_str not in existing_types:
        root_new.append(child)

# Сохраняем новый файл
tree_new.write('typenew.xml', encoding='utf-8', xml_declaration=True)

# Выводим на экран
ET.dump(root_new)
