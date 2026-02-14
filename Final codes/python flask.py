from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('recc.html')
@app.route('/recommendation', methods=['POST'])
def recomendation():
    number_of_countries = int(request.form['number_of_countries'])
    
    if number_of_countries > 97:
        print(f"Great!! the dataset have data on {number_of_countries} which gives an alomst overall picture ")
    elif number_of_countries < 97:
        print(f"Only {number_of_countries} Countries. This is not a very accurate representation of Co2 emission in the world. I reccomend using a dataset with more countries to help draw proper analysis.")
    else:
        print("Half is always a safe bet for an average representation!!")
    
    return render_template('recc.html',recommendation = recommendation)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)