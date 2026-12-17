from dash import Dash, html, dcc, Input, Output

app = Dash(__name__)

#What shows up on the web[age
app.layout = html.Div([
    html.H1("Umaiza's Calculator"),
    html.P("Type a nubmer below:"),
    dcc.Input(id="user-box", type="number", value=5),
    html.H3(id="result-text")
])

# 2. Connects the input box to the output text
@app.callback(
    Output("result-text", "children"),
    Input("user-box", "value")
)
def double_number(num):
    if num is None:
        return "Type a number!"
    return f"Answer: {num * 2}"

#3. Turns on the local web server
if __name__ == "__main__":
    app.run(debug=True)