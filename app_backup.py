import runpy

# This file acts as a mirror to app.py
# It will execute the exact same contents as app.py from top to bottom.
# By using this, you can deploy "app_classmate.py" on Streamlit Cloud
# without needing to copy-paste or sync the code manually!

if __name__ == "__main__":
    runpy.run_path("app.py")
