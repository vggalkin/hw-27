#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jinja2 import Environment, FileSystemLoader
import os


def create_users_list():
    users = [
        {
            'name': 'Иван Петров',
            'email': 'ivan.petrov@example.com'
        },
        {
            'name': 'Мария Иванова',
            'email': 'maria.ivanova@example.com'
        },
        {
            'name': 'Алексей Смирнов',
            'email': 'alexey.smirnov@example.com'
        },
        {
            'name': 'Елена Козлова',
            'email': 'elena.kozlova@example.com'
        },
        {
            'name': 'Дмитрий Волков',
            'email': 'dmitry.volkov@example.com'
        }
    ]
    return users


def render_template():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    env = Environment(loader=FileSystemLoader(current_dir))
    template = env.get_template('template.html')
    users = create_users_list()
    rendered_html = template.render(users=users)
    return rendered_html


def save_to_file(html_content, filename='output.html'):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"✅ Результат сохранен в файл: {filename}")
    except Exception as e:
        print(f"❌ Ошибка при сохранении файла: {e}")


def main():
    try:
        print("🔄 Рендеринг шаблона...")
        result_html = render_template()

        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТ РЕНДЕРИНГА:")
        print("=" * 50)
        print(result_html)
        print("=" * 50)

        save_to_file(result_html)

        users = create_users_list()
        print(f"\n📊 Статистика:")
        print(f"   - Всего пользователей: {len(users)}")
        print(f"   - Шаблон успешно отрендерен")

    except Exception as e:
        print(f"❌ Ошибка: {e}")


if __name__ == "__main__":
    main()
