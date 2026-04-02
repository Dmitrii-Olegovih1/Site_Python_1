from flask import Flask, render_template, abort

app = Flask(__name__)

# Контекстный процессор для передачи общих данных в шаблоны
@app.context_processor
def inject_global():
    return {
        'site_title': 'Python Справочник'
    }

# Главная страница
@app.route('/')
def index():
    return render_template('index.html',
        title='Python: полный справочник по языку программирования',
        description='Изучайте Python с нуля: синтаксис, типы данных, функции, модули. Примеры кода и лучшие практики.',
        keywords='python, питон, справочник python, учебник python, python для начинающих'
    )

# Синтаксис
@app.route('/syntax')
def syntax():
    return render_template('syntax.html',
        title='Python синтаксис: переменные, условия, циклы | Справочник',
        description='Основы синтаксиса Python: комментарии, переменные, условные операторы if-elif-else, циклы for и while, обработка ошибок.',
        keywords='python синтаксис, условия python, циклы python, try except python'
    )

# Типы данных
@app.route('/datatypes')
def datatypes():
    return render_template('datatypes.html',
        title='Типы данных Python: числа, строки, списки, словари | Справочник',
        description='Все типы данных Python: int, float, str, list, tuple, dict, set. Примеры операций и методы.',
        keywords='типы данных python, списки python, словари python, строки python'
    )

# Функции
@app.route('/functions')
def functions():
    return render_template('functions.html',
        title='Функции в Python: def, аргументы, lambda | Справочник',
        description='Создание функций в Python, аргументы (позиционные, именованные, *args, **kwargs), возврат значений, lambda-выражения.',
        keywords='функции python, def python, аргументы python, lambda python'
    )

# Модули
@app.route('/modules')
def modules():
    return render_template('modules.html',
        title='Модули и библиотеки Python: import, math, random, os | Справочник',
        description='Работа с модулями в Python: импорт, стандартные библиотеки (math, random, datetime, os, sys). Примеры использования.',
        keywords='модули python, import python, стандартные библиотеки python, math python, random python'
    )

# robots.txt для SEO
@app.route('/robots.txt')
def robots():
    return "User-agent: *\nDisallow:\nSitemap: http://127.0.0.1:5000/sitemap.xml", 200, {'Content-Type': 'text/plain'}

# Sitemap.xml
@app.route('/sitemap.xml')
def sitemap():
    xml = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url><loc>http://127.0.0.1:5000/</loc><priority>1.0</priority></url>
    <url><loc>http://127.0.0.1:5000/syntax</loc><priority>0.8</priority></url>
    <url><loc>http://127.0.0.1:5000/datatypes</loc><priority>0.8</priority></url>
    <url><loc>http://127.0.0.1:5000/functions</loc><priority>0.8</priority></url>
    <url><loc>http://127.0.0.1:5000/modules</loc><priority>0.8</priority></url>
</urlset>'''
    return app.response_class(xml, mimetype='application/xml')

# Обработчик 404
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html',
        title='Страница не найдена | Python Справочник',
        description='Запрашиваемая страница не существует. Вернитесь на главную.'
    ), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)