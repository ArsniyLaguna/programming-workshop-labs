from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Кредитный риск", layout="centered")
folder = Path(__file__).parent
st.caption("КРЕДИТНЫЙ РИСК   /   МОДУЛЬ C")
home, forecast = st.tabs(["О системе", "Прогноз"])

with home:
    st.title("Оценка кредитного риска")
    st.write("Система оценивает риск просрочки по каждому кредиту из CSV-файла.")
    st.subheader("Данные")
    st.write("На один кредит приходится 27 признаков. Среди них сумма, ставка, "
             "срок, доход заёмщика и сведения о кредитной истории.")
    a, b, c = st.columns(3)
    a.metric("Кредитов в обучении", "1 604 732")
    b.metric("Кредитов в тесте", "534 911")
    c.metric("ROC-AUC на тесте", "0,7458")
    st.subheader("Как работает случайный лес")
    st.write("Каждое из 30 деревьев оценивает риск по признакам кредита. "
             "Если средняя оценка выше 0,5, модель присваивает класс 1 "
             "(повышенный риск), иначе — класс 0 (низкий риск).")
    st.caption("Учебный прогноз. Фактическую просрочку он не подтверждает.")


@st.cache_resource
def load_model():
    return joblib.load(folder / "best_model.joblib")


with forecast:
    st.title("Прогноз по кредитам")
    st.write("Загрузите CSV с 27 числовыми признаками из модуля B. "
             "Заголовки и порядок столбцов можно посмотреть в примере.")
    st.download_button("Скачать пример CSV", (folder / "example.csv").read_bytes(),
                       "example.csv", "text/csv")
    file = st.file_uploader("Данные клиентов", type="csv")
    if file:
        try:
            data = pd.read_csv(file)
            model = load_model()
            missing = set(model.feature_names_in_) - set(data.columns)
            if missing:
                st.error("Отсутствуют столбцы — " + ", ".join(sorted(missing)))
                st.stop()
            if data.empty or "prediction" in data.columns:
                st.error("Нужны строки с данными без готового столбца prediction.")
                st.stop()
            X = data[model.feature_names_in_].astype(float)
            if not np.isfinite(X).all().all():
                st.error("Заполните пропуски и удалите бесконечные значения.")
                st.stop()
            data["prediction"] = model.predict(X)
            st.success(f"Обработано кредитов — {len(data)}. "
                       f"Повышенный риск — {data['prediction'].sum()}.")
            st.download_button("Скачать заключение", data.to_csv(index=False),
                               "result.csv", "text/csv", type="primary")
            st.caption("prediction · 0 — низкий риск, 1 — повышенный риск")
            st.dataframe(data[["funded_amnt", "interest_rate", "loan_term_months",
                               "annual_income", "prediction"]].head(20), hide_index=True)
        except (ValueError, pd.errors.ParserError):
            st.error("Проверьте кодировку UTF-8, запятые и числовые значения.")
