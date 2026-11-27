from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


def load_news():

    all_news = []

    data_folder = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "data"
    )

    if not os.path.exists(data_folder):
        return pd.DataFrame()

    for file in os.listdir(data_folder):

        if file.endswith(".csv"):

            file_path = os.path.join(data_folder, file)

            try:
                df = pd.read_csv(file_path)
                all_news.append(df)

            except Exception as e:
                print("Error reading", file, ":", e)

    if all_news:
        return pd.concat(
            all_news,
            ignore_index=True
        )

    return pd.DataFrame()


@app.route("/news")
def get_news():

    news = load_news()

    keyword = request.args.get(
        "keyword", ""
    ).strip()

    if keyword and not news.empty:

        news = news[
            news["headline"]
            .fillna("")
            .str.contains(
                keyword,
                case=False,
                na=False
            )
        ]

    news = news.fillna("")

    news_list = news.to_dict(
        orient="records"
    )

    return render_template(
        "index.html",
        news=news_list,
        keyword=keyword
    )


if __name__ == "__main__":
    app.run(debug=True)