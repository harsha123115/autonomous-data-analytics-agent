import os,secrets,logging
from fastapi import FastAPI,UploadFile,File,Form,Header,Depends,HTTPException
from dotenv import load_dotenv
from analytics import load,profile,MAX_BYTES
load_dotenv()
app=FastAPI(title='Autonomous Data Analytics Agent')
def auth(x_app_token:str=Header(default='')):
    token=os.getenv('APP_TOKEN','')
    if token and not secrets.compare_digest(token,x_app_token): raise HTTPException(401,'Unauthorized')
def read(file):
    try: return load(file.filename or '',file.file.read(MAX_BYTES+1))
    except Exception as e: raise HTTPException(400,'Invalid dataset: '+str(e)[:200]) from e
    finally: file.file.close()
@app.get('/health')
def health(): return {'status':'ok'}
@app.post('/profile',dependencies=[Depends(auth)])
def inspect(file:UploadFile=File(...)): return profile(read(file))
@app.post('/analyze',dependencies=[Depends(auth)])
def analysis(file:UploadFile=File(...),question:str=Form(...,min_length=1,max_length=2000)):
    df=read(file)
    if not question.strip(): raise HTTPException(422,'Question required')
    try:
        from agent import analyze
        return analyze(df,question)
    except Exception as e:
        logging.exception('Analysis failed');raise HTTPException(502,'Analysis failed. Check model configuration and quota.') from e
