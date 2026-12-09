# ЛР 5. Обучение и интерпретация моделей

Основная работа: [LR5_marvel.ipynb](LR5_marvel.ipynb). Нужны данные из `LR3_marvel/processed/` и `LR4_marvel/processed/` в том же репозитории. Запускать ячейки сверху вниз из папки ЛР 5.

Python 3.12.5, зависимости зафиксированы в `requirements.txt`:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab LR5_marvel.ipynb
```

В работе сравниваются два набора признаков и три модели регрессии. Параметры подбираются Optuna по кросс-валидации на train; масштабирование настроено внутри каждого блока CV. Итоговая модель сравнивается с DummyRegressor и объясняется с помощью SHAP для каждой цели.

Условие: [ЛР 5](https://wiki.pmifi.ru/ru/disciplines/programming-workshop-bachelors-5sem/labs/training).
