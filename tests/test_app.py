import sys, types, tempfile, unittest, os, io
from pathlib import Path
from unittest.mock import patch
import numpy as np
stub=types.ModuleType('sentence_transformers')
class FakeModel:
 def __init__(self,*args):pass
 def encode(self,strings,**kw): return np.array([[1.0,0.0] for _ in strings])
stub.SentenceTransformer=FakeModel
sys.modules['sentence_transformers']=stub
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import app as mod
class Tests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();mod.DB=Path(self.temp.name)/'test.db';mod.init();self.c=mod.app.test_client();self.h={'X-Local-App':'1'}
 def tearDown(self):self.temp.cleanup()
 def test_security(self):
  self.assertEqual(self.c.post('/api/chats',base_url='http://localhost:5000').status_code,403)
  self.assertEqual(self.c.get('/',base_url='http://evil.test:5000').status_code,403)
  self.assertEqual(self.c.post('/api/chats',base_url='http://localhost:5000',headers={**self.h,'Origin':'http://evil.test'}).status_code,403)
 def test_upload_reindex_delete(self):
  r=self.c.post('/api/documents',base_url='http://localhost:5000',headers=self.h,data={'file':(io.BytesIO(b'nama,nim\nAni,123\n'),'data.csv')});self.assertEqual(r.status_code,200);id=r.json['id']
  self.assertIn('nama: Ani',mod.search('Ani',[id])[0][1]['content'])
  self.assertEqual(self.c.post('/api/documents/'+id+'/reindex',base_url='http://localhost:5000',headers=self.h).status_code,200)
  self.assertEqual(self.c.delete('/api/documents',base_url='http://localhost:5000',headers=self.h).status_code,200)
  self.assertFalse(mod.search('Ani',[id]))
 def test_chat_mock(self):
  r=self.c.post('/api/chats',base_url='http://localhost:5000',headers=self.h);id=r.json['id']
  response=types.SimpleNamespace(ok=True,json=lambda:{'choices':[{'message':{'content':'Halo!'}}]})
  with patch.dict(os.environ,{'OPENROUTER_API_KEY':'test'}),patch.object(mod.requests,'post',return_value=response):
   r=self.c.post('/api/chats/'+id+'/messages',base_url='http://localhost:5000',headers=self.h,json={'question':'Hai','documents':[]})
  self.assertEqual(r.json['answer'],'Halo!');self.assertEqual(len(self.c.get('/api/chats/'+id+'/messages',base_url='http://localhost:5000').json),2)
 def test_render(self):
  r=self.c.post('/api/render',base_url='http://localhost:5000',headers=self.h,json={'text':'**halo**<script>alert(1)</script>'});self.assertIn('<strong>halo</strong>',r.json['html']);self.assertNotIn('<script>',r.json['html'])
if __name__=='__main__':unittest.main()
