from fastapi import FastAPI
 
app = FastAPI()

@app.post("/add")
def addtion(num1: float, num2: float):
    return (num1 + num2)

@app.post("/sub")
def subtract(num1: float, num2: float):
    return (num1 - num2)

@app.post("/mult")
def multiply(num1: float, num2: float):
    return (num1 * num2)

@app.post("/div")
def divison(num1: float, num2: float):
    return (num1 / num2)

print("Hello, World!")

