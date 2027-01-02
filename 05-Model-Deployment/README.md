# Lab 05: Build, host and share your model

You will train a model, put it behind an API, give it a web page, and share the link with your friends.

```text
Your friend's phone → Web page (Streamlit) → API (Render) → Your model → Answer
```

**Remember:** we train the model **once**, save it, and use it **many times**.

## The files

| File | What it does |
|---|---|
| `Titanic-Model-Training.ipynb` | **Start here.** Trains the model and saves it |
| `titanic.csv` | The data |
| `model.joblib` | The saved model |
| `api.py` | The API: gets a passenger, returns the prediction |
| `app.py` | The web page |
| `requirements.txt` | The libraries the hosting sites install |
| `example.env` | An example of the setting the web page needs online |

---

## Part 1: Build it on your laptop

Open a terminal in the `AI-ML-Labs` folder and get the newest files:

```bash
git pull
uv sync
```

### Step 1: Train the model

```bash
uv run jupyter lab
```

Open `05-Model-Deployment/Titanic-Model-Training.ipynb` and run every cell with **Shift + Enter**.

✅ **Done when** you see `Saved model.joblib`. Stop Jupyter with **Ctrl + C**.

### Step 2: Start the API

```bash
cd 05-Model-Deployment
uv run uvicorn api:app --reload
```

Open <http://127.0.0.1:8000/docs>, click **POST /predict → Try it out**, paste this and click **Execute**:

```json
{"Pclass": 3, "Sex": 0, "Age": 22}
```

`Sex`: 0 = male, 1 = female.

✅ **Done when** you see `"survived": false` and `"chance": 0.11`. **Leave this terminal open.**

### Step 3: Start the web page

Open a **second terminal** in the `AI-ML-Labs` folder:

```bash
cd 05-Model-Deployment
uv run streamlit run app.py
```

✅ **Done when** the page opens at <http://localhost:8501> and **Predict** shows a result.

### Step 4: Make it yours

In `app.py`, put your name in the title, then save the file and refresh the page:

```python
st.title("Sita's Titanic App")
```

---

## Part 2: Put it online

You need free accounts on [GitHub](https://github.com), [Render](https://render.com) and [Streamlit](https://share.streamlit.io).
Sign in to Render and Streamlit **with your GitHub account**.

### Step 5: Put your app on GitHub

1. On GitHub, click **+ → New repository**.
2. Name it `titanic-app`, choose **Public**, and click **Create repository**.
3. Click **uploading an existing file**.
4. Drag in these **4 files** from your `05-Model-Deployment` folder:
   - `api.py`
   - `app.py`
   - `model.joblib`
   - `requirements.txt`
5. Click **Commit changes**.

✅ **Done when** you see the 4 files in your repository, not inside another folder.

### Step 6: Host the API on Render

Click **New → Web Service**, choose your `titanic-app` repository, and fill in:

| Setting | Value |
|---|---|
| Language | `Python 3` |
| Branch | `main` |
| Root Directory | leave empty |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn api:app --host 0.0.0.0 --port $PORT` |
| Instance type | **Free** |
| Environment variable | `PYTHON_VERSION` = `3.12.3` |

Create the service and wait until it says **Live**. This takes a few minutes.

✅ **Done when** your Render link with `/docs` at the end opens and `/predict` works.

### Step 7: Host the web page on Streamlit

1. Click **Create app** and choose to deploy from GitHub.
2. Repository: your `titanic-app`. Branch: `main`. File path: `app.py`.
3. Open **Advanced settings** and choose Python **3.12**.
4. In **Secrets**, paste the line from `example.env` with **your own** Render link:

```toml
API_URL = "https://your-app-name.onrender.com/predict"
```

5. Click **Save**, then **Deploy**.

✅ **Done when** your Streamlit link works on your phone.

### Step 8: Share it

Post in the group:

1. Your name
2. Your Streamlit link
3. Your own survival chance in 3rd class

Then open two friends' apps and check that they work.

---

## If something goes wrong

| Problem | Fix |
|---|---|
| `Connection refused` on your laptop | The API is not running. Do step 2 again and leave that terminal open |
| `No such file: model.joblib` or `Could not import module "api"` | You are in the wrong folder. Run `cd 05-Model-Deployment` first |
| `Address already in use` | The API is already running in another terminal. Close that one |
| The first prediction online takes about a minute | Normal. Render's free plan sleeps after 15 minutes without visitors |
| The online page shows a connection error | Check `API_URL` in Streamlit: **Settings → Secrets** |
| `KeyError: 'survived'` or `JSONDecodeError` online | Check that `API_URL` ends with `/predict` |
| Render can't find `requirements.txt` | The 4 files must not be inside another folder in your repository |
| A site asks for a payment card | Stop and ask your teacher |

**Never put passwords or secret keys on GitHub.** Put them in the hosting site's settings, like we did with `API_URL`.

## Challenge

Add `Fare` (the ticket price) to your app. You need to change three things: the notebook, `api.py` and `app.py`.
Then upload the changed files to GitHub, and your online app updates by itself.
