
#####################################################
# from flask import Flask
# # import platform
# import sys
# app = Flask(__name__)

# @app.route('/')
# def home():
#     return f"Python version: {sys.version}"

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=80)

##################################################

from flask import Flask
import sys

app = Flask(__name__)

@app.route("/")
def python_version():
    return f"Python version: {sys.version}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug = False)
