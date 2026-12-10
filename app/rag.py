from pathlib import Path
from .config import POLICY_DIR
def retrieve_policy(query:str, top_k:int=3):
    # Lightweight keyword retrieval starter. Replace with embeddings/vector DB for production RAG.
    q=set(query.lower().split()); scored=[]
    for p in POLICY_DIR.glob('*.md'):
        body=p.read_text(encoding='utf-8'); score=sum(1 for w in q if len(w)>3 and w in body.lower())
        scored.append((score,p.name,body))
    return [{'source':name,'content':body[:1200]} for score,name,body in sorted(scored,reverse=True)[:top_k] if score>0]
