HELPDESK TI - Django
Abra esta pasta no VS Code.

No terminal do VS Code, execute (Windows):
1. py -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. python manage.py makemigrations chamados
5. python manage.py migrate
6. python manage.py createsuperuser (crie o usuário administrador)
7. python manage.py runserver

Abra http://127.0.0.1:8000/
Login administrativo: http://127.0.0.1:8000/admin-django/
Use o administrador criado para acessar o admin Django. Para administrar chamados no site, entre com usuário staff.

Se 'py' não funcionar, tente 'python' nos comandos de criação e execução.
