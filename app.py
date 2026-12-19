import os,json
import requests,streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv
load_dotenv()
st.set_page_config(page_title='Insight Agent',page_icon='📊',layout='wide')
st.title('Insight Agent | Autonomous Analytics')
st.caption('Upload → Profile → Plan → Analyze → Report')
st.sidebar.warning('Do not upload sensitive data. Selected statistics and column names are sent to Gemini.')
base=os.getenv('BACKEND_URL','http://127.0.0.1:8000')
f=st.file_uploader('Dataset',type=['csv','xlsx'])
def call(path,**data):
    r=requests.post(base+path,files={'file':(f.name,f.getvalue())},data=data,headers={'X-App-Token':os.getenv('APP_TOKEN','')},timeout=180);r.raise_for_status();return r.json()
if f:
    import hashlib
    fingerprint=hashlib.sha256(f.getvalue()).hexdigest()
    if st.session_state.get('fingerprint')!=fingerprint:
        st.session_state.pop('profile',None);st.session_state.pop('result',None);st.session_state.fingerprint=fingerprint
    if st.button('Profile dataset'):
        try: st.session_state.profile=call('/profile')
        except requests.RequestException as e: st.error(str(e))
    if 'profile' in st.session_state:
        p=st.session_state.profile
        a,b,c=st.columns(3);a.metric('Rows',p['rows']);b.metric('Columns',p['columns']);c.metric('Duplicates',p['duplicates']);st.dataframe(p['fields'],use_container_width=True)
    with st.form('analysis'):
        q=st.text_area('Ask a question about your data',max_chars=2000);submit=st.form_submit_button('Run analysis',type='primary')
    if submit and q.strip():
        st.session_state.pop('result',None)
        try:
            with st.spinner('Planning and executing analysis…'): st.session_state.result=call('/analyze',question=q)
        except requests.RequestException as e: st.error(str(e))
    if 'result' in st.session_state:
        r=st.session_state.result;st.markdown(r['answer'])
        for item in r['results']:
            with st.expander(item['step']['operation'],expanded=True):
                if 'error' in item: st.warning(item['error']);continue
                d=item['result']
                if 'records' in d and d['records']: st.plotly_chart(px.bar(pd.DataFrame(d['records']),x=d.get('chart_group',d['group']),y='value'))
                elif 'values' in d: st.plotly_chart(px.histogram(x=d['values']));st.json(d['summary'])
                elif 'matrix' in d and d['matrix']: st.plotly_chart(px.imshow(pd.DataFrame(d['matrix']),zmin=-1,zmax=1))
                else: st.json(d)
        st.download_button('Download analysis report',json.dumps(r,indent=2),'analysis.json','application/json')
