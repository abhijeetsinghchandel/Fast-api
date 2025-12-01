from fastapi import FastAPI 

app=FastAPI()


@app.get('/home/')
def home():
    return{'hello':'welcome to fast api'}

@app.post('/home/')
def home(name:str,age:int,city:str):
    return{"User Name":name,"User Age":age,"City":city}

@app.put('/student_update/')
def student_update(roll_no:int):
    return{'detail':"update sucessfully"}

@app.patch('/student_update/')
def student_update(roll_no:int):
    return{'detail':"student par.. update sucessfully"}  

@app.delete('/student_delete')
def student_update(roll_no:int):
  return {'detail':"student data deleted sucessfully"}