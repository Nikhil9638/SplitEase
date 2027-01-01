# SplitEase
Split shared trip expenses and see who pays whom.

**Live demo:** https://splitease-scun.onrender.com
(The free server may take about a minute to wake up.)

## The problem
___ (use your 5 lines from desgin.md)

## Features
- Sign up, log in, log out
- Private groups: only members can open them
- Bills split equally, correct to the last paisa
- Shows who should pay whom
- REST API with JWT login

## Screenshots
![Group page](docs/group.png)

## Built with
Python, Django, Django REST Framework, PostgreSQL, Render

## Run it on your computer
```
git clone https://github.com/Nikhil9638/SplitEase.git
cd SplitEase
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Create a `.env` file with `SECRET_KEY='any-long-text'` and `DEBUG=True`, then:
```
python manage.py migrate
python manage.py runserver
```

## Tests
`python manage.py test` and `python -m pytest test_logic.py`

## API
| Method | Address | What it does |
|---|---|---|
| POST | /api/token/ | Log in |
| GET | /api/groups/ | My groups |
| GET, POST | /api/groups/{id}/expenses/ | See or add bills |
| GET | /api/groups/{id}/balances/ | Who owes whom |

## My decisions
- Money is `Decimal`, not `float`, because ___
- Balances are calculated, not saved, because ___
- A stranger gets 404, not 403, because ___

## How I used AI
___