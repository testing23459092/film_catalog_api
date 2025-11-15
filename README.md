# Film Catalog API

FastAPI приложение за филмова база данни със следните функции:
- CRUD за User, Movie, Actor, Review
- Филтриране на филми по genre и release_year
- Релации: актьори–филми, ревюта–филми, ревюта–потребители

## Инсталация
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

## if you get an error about execution being disabled when starting Python virtual environment you should run this 

Set-ExecutionPolicy RemoteSigned -Scope Process


## Стартиране

uvicorn app.main:app --reload


Документация:  
http://127.0.0.1:8000/docs
